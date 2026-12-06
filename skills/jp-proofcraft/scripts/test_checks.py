#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Exercise real command capture: python3 -m unittest discover -s scripts -p test_checks.py -v."""
import copy
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest

import checks


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.parent = Path(self.temp.name)
        self.root = self.parent / "root"
        self.root.mkdir()
        (self.root / "input.txt").write_text("known input\n", encoding="utf-8")
        (self.root / "receipts").mkdir()
        self.spec = {"argv": [sys.executable, "-c", "print('ok')"], "cwd": ".",
                     "inputs": ["input.txt"], "timeout_seconds": 3}

    def capture(self, code=None, out="receipts/attempt.json"):
        if code is not None:
            self.spec["argv"] = [sys.executable, "-c", code]
        return checks.capture(self.root, "run", "behavior", self.spec, out)

    def read_log(self, receipt, stream):
        return (self.root / receipt[stream]["path"]).read_bytes()

    def assert_unlaunched(self):
        self.assertFalse((self.root / "launched").exists())

    def test_success_preserves_large_binary_streams_arguments_and_receipt(self):
        payload = bytes(range(256)) * 1024
        code = ("import sys; from pathlib import Path; "
                "assert Path('input.txt').read_text() == 'known input\\n'; "
                "assert sys.argv[1:] == ['same', '', 'same', '; echo unsafe']; "
                "sys.stdout.buffer.write(bytes(range(256)) * 1024); "
                "sys.stderr.buffer.write(bytes(reversed(range(256))) * 1024)")
        self.spec["argv"] = [sys.executable, "-c", code, "same", "", "same", "; echo unsafe"]
        receipt = self.capture()
        self.assertEqual("passed", receipt["status"])
        self.assertEqual(0, receipt["exit_code"])
        self.assertFalse(receipt["timed_out"])
        self.assertIsNone(receipt["launch_error"])
        self.assertEqual(payload, self.read_log(receipt, "stdout"))
        self.assertEqual(bytes(reversed(range(256))) * 1024, self.read_log(receipt, "stderr"))
        for stream in ("stdout", "stderr"):
            self.assertEqual(hashlib.sha256(self.read_log(receipt, stream)).hexdigest(),
                             receipt[stream]["sha256"])
        self.assertEqual(receipt["inputs_before"], receipt["inputs_after"])
        self.assertEqual(hashlib.sha256(b"known input\n").hexdigest(),
                         receipt["inputs_before"]["input.txt"])
        canonical = json.dumps(self.spec, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False).encode("utf-8")
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), receipt["spec_hash"])
        self.assertEqual(self.spec["argv"], receipt["argv"])
        self.assertGreater(receipt["elapsed_seconds"], 0)
        self.assertEqual(timezone.utc.utcoffset(None),
                         datetime.fromisoformat(receipt["started_at"].replace("Z", "+00:00")).utcoffset())
        self.assertEqual(receipt, json.loads((self.root / "receipts/attempt.json").read_text()))
        self.assertEqual({"receipt_version", "run_id", "check_id", "spec_hash", "argv", "cwd",
                          "timeout_seconds", "started_at", "elapsed_seconds", "exit_code",
                          "timed_out", "launch_error", "status", "inputs_before", "inputs_after",
                          "stdout", "stderr"}, set(receipt))

    def test_failure_and_later_success_keep_both_attempts(self):
        failed = self.capture("import os; os.write(1, b'partial\\x00'); "
                              "os.write(2, b'failed\\xff'); raise SystemExit(7)")
        original = {path.name: path.read_bytes() for path in (self.root / "receipts").iterdir()}
        self.assertEqual("failed", failed["status"])
        self.assertEqual(7, failed["exit_code"])
        self.assertEqual(b"partial\x00", self.read_log(failed, "stdout"))
        self.assertEqual(b"failed\xff", self.read_log(failed, "stderr"))
        passed = self.capture("print('fixed')", "receipts/attempt-2.json")
        self.assertEqual("passed", passed["status"])
        for name, content in original.items():
            self.assertEqual(content, (self.root / "receipts" / name).read_bytes())

    def test_existing_any_output_refuses_without_running_or_overwriting(self):
        self.spec["argv"] = [sys.executable, "-c", "from pathlib import Path; Path('launched').touch()"]
        for suffix in ("", ".stdout", ".stderr"):
            with self.subTest(suffix=suffix):
                path = self.root / ("receipts/occupied.json" + suffix)
                path.write_bytes(b"preserve me")
                with self.assertRaises((ValueError, OSError)):
                    self.capture(out="receipts/occupied.json")
                self.assert_unlaunched()
                self.assertEqual(b"preserve me", path.read_bytes())
                self.assertEqual([path], list((self.root / "receipts").iterdir()))
                path.unlink()

    def test_missing_executable_is_a_durable_launch_error_receipt(self):
        self.spec["argv"] = [str(self.root / "missing-executable")]
        receipt = self.capture()
        self.assertEqual("launch_error", receipt["status"])
        self.assertIsNone(receipt["exit_code"])
        self.assertFalse(receipt["timed_out"])
        self.assertIn("FileNotFoundError", receipt["launch_error"])
        self.assertEqual(b"", self.read_log(receipt, "stdout"))
        self.assertEqual(b"", self.read_log(receipt, "stderr"))
        self.assertEqual(receipt, json.loads((self.root / "receipts/attempt.json").read_text()))

    def test_timeout_preserves_bytes_emitted_before_termination(self):
        self.spec["timeout_seconds"] = 0.2
        began = time.monotonic()
        receipt = self.capture("import os, time; os.write(1, b'started\\n'); "
                               "os.write(2, b'waiting\\n'); time.sleep(10)")
        self.assertLess(time.monotonic() - began, 3)
        self.assertEqual("timed_out", receipt["status"])
        self.assertTrue(receipt["timed_out"])
        self.assertEqual(b"started\n", self.read_log(receipt, "stdout"))
        self.assertEqual(b"waiting\n", self.read_log(receipt, "stderr"))

    @unittest.skipUnless(os.name == "posix", "POSIX process-group semantics")
    def test_timeout_kills_descendant_even_after_parent_exits(self):
        child = ("import os, time; from pathlib import Path; "
                 "os.write(1, b'child-ready\\n'); time.sleep(1.0); "
                 "Path('descendant-survived').touch(); os.write(1, b'late\\n')")
        self.spec["timeout_seconds"] = 0.4
        receipt = self.capture("import subprocess, sys; subprocess.Popen([sys.executable, '-c', "
                               + repr(child) + "]); print('parent-exited', flush=True)")
        self.assertEqual(0, receipt["exit_code"])
        self.assertEqual("timed_out", receipt["status"])
        self.assertIn(b"child-ready\n", self.read_log(receipt, "stdout"))
        self.assertNotIn(b"late\n", self.read_log(receipt, "stdout"))
        before = self.read_log(receipt, "stdout")
        time.sleep(0.8)
        self.assertFalse((self.root / "descendant-survived").exists())
        self.assertEqual(before, self.read_log(receipt, "stdout"))

    def test_input_edits_and_deletions_are_recorded(self):
        changed = self.capture("from pathlib import Path; Path('input.txt').write_text('changed')",
                               "receipts/changed.json")
        self.assertEqual(0, changed["exit_code"])
        self.assertEqual("changed_inputs", changed["status"])
        self.assertNotEqual(changed["inputs_before"], changed["inputs_after"])
        self.assertEqual(hashlib.sha256(b"changed").hexdigest(), changed["inputs_after"]["input.txt"])
        missing = self.capture("from pathlib import Path; Path('input.txt').unlink(); raise SystemExit(2)",
                               "receipts/deleted.json")
        self.assertEqual("changed_inputs", missing["status"])
        self.assertEqual(2, missing["exit_code"])
        self.assertIsNone(missing["inputs_after"]["input.txt"])

    def test_declared_working_directory_is_used(self):
        (self.root / "work").mkdir()
        self.spec["cwd"] = "work"
        receipt = self.capture("from pathlib import Path; "
                               "assert Path('../input.txt').read_text() == 'known input\\n'; "
                               "print(Path.cwd().name)")
        self.assertEqual("passed", receipt["status"])
        self.assertEqual("work", receipt["cwd"])
        self.assertEqual(b"work\n", self.read_log(receipt, "stdout"))

    def test_missing_inputs_cwd_and_parent_fail_before_launch(self):
        self.spec["argv"] = [sys.executable, "-c", "from pathlib import Path; Path('launched').touch()"]
        cases = [("inputs", ["absent.txt"], "receipts/a.json"),
                 ("cwd", "absent", "receipts/a.json"),
                 ("cwd", "input.txt", "receipts/a.json"),
                 ("cwd", ".", "absent/a.json")]
        for field, value, out in cases:
            with self.subTest(field=field, value=value, out=out):
                original = copy.deepcopy(self.spec)
                self.spec[field] = value
                with self.assertRaises((ValueError, OSError)):
                    self.capture(out=out)
                self.assert_unlaunched()
                self.assertEqual([], list((self.root / "receipts").iterdir()))
                self.spec = original

    def test_unsafe_output_paths_fail_before_launch(self):
        self.spec["argv"] = [sys.executable, "-c", "from pathlib import Path; Path('launched').touch()"]
        for path in ("../escape.json", "/absolute.json", "C:/escape.json", "C:escape.json",
                     "folder\\escape.json", "./receipt.json", "folder//receipt.json", "."):
            with self.subTest(path=path), self.assertRaises((ValueError, OSError)):
                self.capture(out=path)
            self.assert_unlaunched()
        self.assertEqual([], list((self.root / "receipts").iterdir()))

    @unittest.skipUnless(hasattr(os, "symlink"), "Symlinks unavailable")
    def test_symlink_input_cwd_and_output_escape_are_rejected(self):
        outside = self.parent / "outside"
        outside.mkdir()
        (outside / "input.txt").write_text("outside")
        try:
            (self.root / "escape").symlink_to(outside, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        self.spec["argv"] = [sys.executable, "-c", "from pathlib import Path; Path('launched').touch()"]
        cases = [("inputs", ["escape/input.txt"], "receipts/a.json"),
                 ("cwd", "escape", "receipts/a.json"),
                 ("cwd", ".", "escape/a.json")]
        for field, value, out in cases:
            with self.subTest(field=field, value=value, out=out):
                original = copy.deepcopy(self.spec)
                self.spec[field] = value
                with self.assertRaises(ValueError):
                    self.capture(out=out)
                self.assert_unlaunched()
                self.assertEqual([], list((self.root / "receipts").iterdir()))
                self.spec = original
        self.assertEqual(["input.txt"], [p.name for p in outside.iterdir()])

    def test_spec_rejects_bad_shapes_types_and_paths(self):
        cases = [{}, {**self.spec, "extra": True}, {**self.spec, "argv": []},
                 {**self.spec, "argv": [""]}, {**self.spec, "argv": ["ok", 2]},
                 {**self.spec, "argv": ["ok", "bad\x00arg"]},
                 {**self.spec, "inputs": []}, {**self.spec, "inputs": ["input.txt", "input.txt"]}]
        for path in ("../input.txt", "/input.txt", "C:input.txt", "a\\b", "a//b", "./input.txt"):
            cases.extend(({**self.spec, "inputs": [path]}, {**self.spec, "cwd": path}))
        for timeout in (True, False, 0, -1, float("nan"), float("inf"), "1", None):
            cases.append({**self.spec, "timeout_seconds": timeout})
        for spec in cases:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                checks.validate_spec(spec)
        checks.validate_spec({**self.spec, "argv": ["program", "", "same", "same"]})


if __name__ == "__main__":
    unittest.main()
