#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Exercise command capture through the gate and reject stale passing records."""
import copy
import json
import sys
import unittest

import gate
import test_gate as baseline


class CommandGateTests(unittest.TestCase):
    run_cli = baseline.GateTests.run_cli
    assert_decision = baseline.GateTests.assert_decision
    rehash_contract = baseline.GateTests.rehash_contract

    def setUp(self):
        baseline.GateV2Tests.setUp(self)
        (self.root / "verify_artifact.py").write_text(
            "from pathlib import Path\nassert Path('artifact.txt').read_text().startswith('A useful')\n"
            "print('Behavior checked')\n", encoding="utf-8")
        self.contract.update({
            "schema_version": 3,
            "criterion_observations": {
                role: {cid: "Observe the supplied fixture for this criterion."
                       for cid in self.contract["criteria"][role]} for role in gate.ROLES},
            "command_checks": {"main-action": {
                "argv": [sys.executable, "verify_artifact.py"], "cwd": ".",
                "inputs": ["artifact.txt", "verify_artifact.py"], "timeout_seconds": 2}}})
        self.report["schema_version"] = 3
        self.rehash_contract()

    def capture(self, name="attempt-1.json"):
        code, receipt = self.run_cli([
            "run-check", "--root", str(self.root), "--contract", str(self.root / "contract.json"),
            "--check", "main-action", "--out", name])
        self.report["evidence"]["capture"] = {"path": name, "kind": "test"}
        self.report["checks"][0].update({"command_receipt": "capture", "evidence": ["capture"]})
        self.refresh()
        return code, receipt

    def refresh(self):
        names = ["artifact.txt", "test.log", "view.png", "verify_artifact.py"]
        if "capture" in self.report["evidence"]:
            name = self.report["evidence"]["capture"]["path"]
            names.extend([name, name + ".stdout", name + ".stderr"])
        self.report["snapshot"] = gate.snapshot(self.root, names)
        for critic in self.report["critics"]:
            critic["snapshot_id"] = self.report["snapshot"]["id"]
        self.rehash_contract()

    def edit_receipt(self, edit):
        path = self.root / self.report["evidence"]["capture"]["path"]
        receipt = json.loads(path.read_text())
        edit(receipt)
        path.write_text(json.dumps(receipt), encoding="utf-8")
        self.refresh()

    def test_captured_actual_command_passes(self):
        code, receipt = self.capture()
        self.assertEqual((0, "passed", 0), (code, receipt["status"], receipt["exit_code"]))
        self.assertIn("Behavior checked", (self.root / "attempt-1.json.stdout").read_text())
        self.assertEqual([], self.assert_decision("PASS", 0)["warnings"])

    def test_noncommand_task_can_use_empty_command_map(self):
        self.contract["command_checks"] = {}
        self.rehash_contract()
        self.assert_decision("PASS", 0)

    def test_v3_requires_frozen_meanings_and_explicit_command_map(self):
        original = copy.deepcopy(self.contract)
        for field in ("criterion_observations", "command_checks"):
            self.contract = copy.deepcopy(original)
            del self.contract[field]
            self.rehash_contract()
            self.assert_decision("INVALID", 2)

    def test_v3_rejects_incomplete_or_empty_meaning(self):
        original = copy.deepcopy(self.contract)
        for value in ({}, {"c0": "Only one criterion"}):
            self.contract["criterion_observations"]["design"] = value
            self.rehash_contract()
            self.assert_decision("INVALID", 2)
        self.contract = original
        self.contract["criterion_observations"]["design"]["c0"] = " "
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_capture_is_required_even_when_manual_log_claims_success(self):
        self.assert_decision("BLOCKED")
        generated = gate.new_report(self.contract, self.report["snapshot"], 1)
        self.assertIsNone(generated["checks"][0]["command_receipt"])

    def test_changed_input_cannot_reuse_old_receipt_in_new_snapshot(self):
        self.capture()
        (self.root / "artifact.txt").write_text("A broken candidate\n")
        self.refresh()
        result = self.assert_decision("BLOCKED")
        self.assertTrue(any("stale" in item for item in result["reasons"]))

    def test_changed_test_cannot_reuse_old_receipt(self):
        self.capture()
        (self.root / "verify_artifact.py").write_text("raise RuntimeError('Changed test')\n")
        self.refresh()
        self.assert_decision("BLOCKED")

    def test_resnapshotting_modified_log_does_not_revalidate_receipt(self):
        self.capture()
        (self.root / "attempt-1.json.stdout").write_text("Replaced output\n")
        self.refresh()
        self.assert_decision("BLOCKED")

    def test_command_or_run_changes_invalidate_receipt_binding(self):
        self.capture()
        original = copy.deepcopy(self.contract)
        self.contract["command_checks"]["main-action"]["argv"].append("--new-mode")
        self.rehash_contract()
        self.assert_decision("INVALID", 2)
        self.contract = original
        self.contract["run_id"] = "another-run"
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_missing_input_in_snapshot_blocks(self):
        self.capture()
        self.report["snapshot"]["files"].pop("verify_artifact.py")
        self.report["snapshot"]["id"] = gate.digest({"files": self.report["snapshot"]["files"]})
        for critic in self.report["critics"]:
            critic["snapshot_id"] = self.report["snapshot"]["id"]
        self.assert_decision("BLOCKED")

    def test_failed_command_overrides_manual_pass_status(self):
        (self.root / "artifact.txt").write_text("Broken\n")
        code, receipt = self.capture()
        self.assertEqual((1, "failed"), (code, receipt["status"]))
        self.assert_decision("REVISE")
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        self.assert_decision("ROUND_LIMIT")

    def test_timeout_and_launch_error_never_satisfy_a_check(self):
        original = copy.deepcopy(self.contract["command_checks"]["main-action"])
        cases = [("timed_out", [sys.executable, "-c", "import time; time.sleep(5)"]),
                 ("launch_error", [str(self.root / "absent-program")])]
        for status, argv in cases:
            with self.subTest(status=status):
                spec = dict(original, argv=argv, timeout_seconds=0.05)
                self.contract["command_checks"]["main-action"] = spec
                code, receipt = self.capture(status + ".json")
                self.assertEqual((1, status), (code, receipt["status"]))
                self.assert_decision("REVISE")

    def test_input_mutation_during_execution_blocks_current_candidate(self):
        (self.root / "verify_artifact.py").write_text(
            "from pathlib import Path\nPath('artifact.txt').write_text('changed')\n")
        code, receipt = self.capture()
        self.assertEqual((1, "changed_inputs"), (code, receipt["status"]))
        self.assert_decision("BLOCKED")

    def test_command_spec_must_bind_a_required_executable_check(self):
        original = copy.deepcopy(self.contract)
        self.contract["command_checks"]["undeclared"] = copy.deepcopy(
            self.contract["command_checks"]["main-action"])
        self.rehash_contract()
        self.assert_decision("INVALID", 2)
        self.contract = original
        self.contract["check_evidence_kinds"]["main-action"] = ["source"]
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_repair_requires_new_receipt_and_preserves_failed_attempt(self):
        (self.root / "artifact.txt").write_text("Broken\n")
        self.capture()
        failed_bytes = (self.root / "attempt-1.json").read_bytes()
        (self.root / "artifact.txt").write_text("A useful repaired result\n")
        self.capture("attempt-2.json")
        self.report["round"] = 2
        self.assert_decision("PASS", 0)
        self.assertEqual(failed_bytes, (self.root / "attempt-1.json").read_bytes())

    def test_inconsistent_receipt_fields_are_invalid(self):
        self.capture()
        receipt_path = self.root / "attempt-1.json"
        original = receipt_path.read_text()
        for field, value in (("exit_code", True), ("timed_out", "false"),
                             ("status", "failed"), ("elapsed_seconds", -1),
                             ("started_at", "2026-12-06"), ("receipt_version", True)):
            with self.subTest(field=field):
                receipt_path.write_text(original)
                self.edit_receipt(lambda receipt: receipt.update({field: value}))
                self.assert_decision("INVALID", 2)

    def test_capture_reference_must_be_cited_and_typed(self):
        self.capture()
        self.report["checks"][0]["evidence"] = ["test"]
        self.assert_decision("BLOCKED")
        self.report["checks"][0]["evidence"] = ["capture"]
        self.report["evidence"]["capture"]["kind"] = "inspection"
        self.assert_decision("BLOCKED")

    def test_capture_does_not_allow_legacy_or_undeclared_command(self):
        self.contract["schema_version"] = 2
        code, result = self.run_cli([
            "run-check", "--root", str(self.root), "--contract", str(self.root / "contract.json"),
            "--check", "main-action", "--out", "legacy.json"])
        self.assertEqual((2, "INVALID"), (code, result["decision"]))
        self.assertFalse((self.root / "legacy.json").exists())


if __name__ == "__main__":
    unittest.main()
