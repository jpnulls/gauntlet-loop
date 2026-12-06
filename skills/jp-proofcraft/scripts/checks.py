#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Capture a local command and its declared inputs without authenticating it.

Commands run without a shell, with inherited environment and ordinary user
permissions. This is not a sandbox: argv can launch programs that affect files,
the network, or other resources outside root. Declare relevant inputs yourself.
Input hashes observe the before/after bytes, not transient edits or undeclared
dependencies. Existing receipt/log paths are never overwritten by this helper.

Timeout covers process launch, execution, and inherited stdout/stderr pipes.
On POSIX it kills the initial process group; detached processes are not a
security boundary. Other platforms kill only the direct child. Output readers
have bounded cleanup after a timeout, so escaped descendants cannot keep the
capture waiting indefinitely. Elapsed time includes preflight and capture up
to final receipt serialization; the receipt and logs are fsynced before return.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import queue
import re
import signal
import subprocess
import threading
import time

SPEC_FIELDS = {"argv", "cwd", "inputs", "timeout_seconds"}


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _relative(value, label, allow_dot=False):
    _require(isinstance(value, str) and bool(value), f"{label} must be a relative path")
    path = PurePosixPath(value)
    _require(not path.is_absolute() and ".." not in path.parts
             and "\\" not in value and "\x00" not in value
             and not re.match(r"^[A-Za-z]:", value)
             and value == path.as_posix() and (allow_dot or value != "."),
             f"Unsafe or noncanonical {label}: {value}")
    return value


def _finite_positive(value):
    if type(value) not in (int, float):
        return False
    try:
        return value > 0 and math.isfinite(value)
    except OverflowError:
        return False


def validate_spec(spec):
    """Validate the exact command specification, without accessing the filesystem."""
    _require(isinstance(spec, dict) and set(spec) == SPEC_FIELDS,
             "Command spec must contain exactly argv, cwd, inputs, timeout_seconds")
    argv = spec["argv"]
    _require(isinstance(argv, list) and bool(argv), "argv must be a nonempty array")
    for arg in argv:
        _require(isinstance(arg, str) and "\x00" not in arg,
                 "Every argv item must be a string without NUL")
    _require(bool(argv[0]), "argv[0] must not be empty")
    _relative(spec["cwd"], "cwd", allow_dot=True)
    inputs = spec["inputs"]
    _require(isinstance(inputs, list) and bool(inputs), "inputs must be a nonempty array")
    for path in inputs:
        _relative(path, "input")
    _require(len(inputs) == len(set(inputs)), "inputs must be unique")
    _require(_finite_positive(spec["timeout_seconds"]),
             "timeout_seconds must be a finite positive number, not a boolean")


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _inside(root, relative, *, strict=True):
    resolved = (root / relative).resolve(strict=strict)
    _require(resolved.is_relative_to(root), f"Path escapes root: {relative}")
    return resolved


def _input_hash(root, relative):
    path = _inside(root, relative)
    _require(path.is_file(), f"Input is not a regular file: {relative}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _after_hashes(root, inputs):
    hashes = {}
    for path in inputs:
        try:
            hashes[path] = _input_hash(root, path)
        except (OSError, ValueError, RuntimeError):
            hashes[path] = None
    return hashes


def _reserve(root, names):
    paths = []
    for name in names:
        path = _inside(root, name, strict=False)
        parent = _inside(root, str(PurePosixPath(name).parent))
        _require(parent.is_dir(), f"Output parent is not a directory: {name}")
        # lexists also rejects a dangling symlink instead of following it.
        _require(not os.path.lexists(root / name), f"Output already exists: {name}")
        paths.append(path)
    opened = []
    try:
        for path in paths:
            stream = path.open("x+b")
            opened.append((path, stream, os.fstat(stream.fileno())))
    except BaseException:
        for path, stream, identity in opened:
            stream.close()
            try:
                current = path.lstat()
                if (current.st_dev, current.st_ino) == (identity.st_dev, identity.st_ino):
                    path.unlink()
            except OSError:
                pass
        raise
    return paths, [stream for _, stream, _ in opened]


def _kill(process):
    try:
        if os.name == "posix":
            os.killpg(process.pid, signal.SIGKILL)
        elif process.poll() is None:
            process.kill()
    except ProcessLookupError:
        pass


def _execute(argv, cwd, timeout, stdout, stderr):
    deadline = time.monotonic() + timeout
    try:
        process = subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   shell=False, start_new_session=(os.name == "posix"))
    except (OSError, ValueError) as error:
        return None, False, f"{type(error).__name__}: {error}"

    pending = queue.Queue(maxsize=32)
    stopping = threading.Event()
    streams = {"stdout": process.stdout, "stderr": process.stderr}
    outputs = {"stdout": stdout, "stderr": stderr}

    def enqueue(item):
        while not stopping.is_set():
            try:
                pending.put(item, timeout=0.05)
                return
            except queue.Full:
                pass

    def read_pipe(name, stream):
        try:
            while not stopping.is_set():
                data = os.read(stream.fileno(), 64 * 1024)
                enqueue((name, data))
                if not data:
                    return
        except (OSError, ValueError) as error:
            if not stopping.is_set():
                enqueue((name, error))

    readers = [threading.Thread(target=read_pipe, args=(name, stream), daemon=True)
               for name, stream in streams.items()]
    timed_out, closed = False, set()
    try:
        for reader in readers:
            reader.start()
        while len(closed) != 2 or process.poll() is None:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                if timed_out:
                    break
                timed_out = True
                _kill(process)
                deadline = time.monotonic() + 1.0
                remaining = 1.0
            try:
                name, data = pending.get(timeout=min(0.05, remaining))
            except queue.Empty:
                continue
            if isinstance(data, BaseException):
                raise data
            if data:
                outputs[name].write(data)
            else:
                closed.add(name)
        if process.poll() is None:
            _kill(process)
            try:
                process.wait(timeout=1.0)
            except subprocess.TimeoutExpired:
                pass
        return process.poll(), timed_out, None
    except BaseException:
        _kill(process)
        try:
            process.wait(timeout=1.0)
        except subprocess.TimeoutExpired:
            pass
        raise
    finally:
        stopping.set()
        for stream in streams.values():
            stream.close()
        for reader in readers:
            if reader.ident is not None:
                reader.join(timeout=0.1)


def _flush_hash(stream):
    stream.flush()
    os.fsync(stream.fileno())
    stream.seek(0)
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
    return digest.hexdigest()


def capture(root: Path, run_id: str, check_id: str, spec: dict, out: str) -> dict:
    """Run one frozen spec and create an exclusive receipt and two byte logs.

    Require output parents and declared inputs/cwd to exist. Preflight failures
    do not run the command. Preserve the receipt/logs for every captured outcome;
    retry with a new out path. Initial input errors are preflight failures, while
    missing/unreadable/escaped inputs after execution are recorded as null.
    """
    began = time.monotonic()
    started_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    validate_spec(spec)
    for label, value in (("run_id", run_id), ("check_id", check_id)):
        _require(isinstance(value, str) and bool(value.strip()) and "\x00" not in value,
                 f"{label} must be a nonempty string without NUL")
    _relative(out, "out")
    # Detach from caller-owned mutable lists before hashing and executing.
    spec = {"argv": list(spec["argv"]), "cwd": spec["cwd"],
            "inputs": list(spec["inputs"]), "timeout_seconds": spec["timeout_seconds"]}
    spec_hash = hashlib.sha256(_canonical(spec)).hexdigest()
    root = Path(root).resolve(strict=True)
    _require(root.is_dir(), "root must be a directory")
    cwd = _inside(root, spec["cwd"])
    _require(cwd.is_dir(), "cwd must be a directory")
    before = {path: _input_hash(root, path) for path in spec["inputs"]}
    names = [out, out + ".stdout", out + ".stderr"]
    paths, handles = _reserve(root, names)
    receipt_file, stdout, stderr = handles
    try:
        exit_code, timed_out, launch_error = _execute(
            spec["argv"], cwd, spec["timeout_seconds"], stdout, stderr)
        stdout_hash, stderr_hash = _flush_hash(stdout), _flush_hash(stderr)
        after = _after_hashes(root, spec["inputs"])
        status = ("launch_error" if launch_error is not None else
                  "timed_out" if timed_out else "changed_inputs" if before != after else
                  "passed" if exit_code == 0 else "failed")
        receipt = {
            "receipt_version": 1, "run_id": run_id, "check_id": check_id,
            "spec_hash": spec_hash, "argv": spec["argv"], "cwd": spec["cwd"],
            "timeout_seconds": spec["timeout_seconds"], "started_at": started_at,
            "elapsed_seconds": time.monotonic() - began, "exit_code": exit_code,
            "timed_out": timed_out, "launch_error": launch_error, "status": status,
            "inputs_before": before, "inputs_after": after,
            "stdout": {"path": names[1], "sha256": stdout_hash},
            "stderr": {"path": names[2], "sha256": stderr_hash},
        }
        receipt_file.write(json.dumps(receipt, indent=2, ensure_ascii=False,
                                      allow_nan=False).encode("utf-8") + b"\n")
        receipt_file.flush()
        os.fsync(receipt_file.fileno())
        if os.name == "posix":
            directory = os.open(paths[0].parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
        return receipt
    finally:
        for stream in handles:
            stream.close()
