#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Verify Gauntlet evidence and acceptance; never run models or project commands.

Snapshot IDs hash canonical {"files": {relative_path: sha256, ...}}. Contract
hashes cover the complete canonical JSON object. Exit: 0 PASS, 1 nonpass,
2 malformed input. Integrity proves declared bytes, not the truth of reviews.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path, PurePosixPath

ROLES = ("design", "content", "language", "visual_qa")
KINDS = {"screenshot", "trace", "test", "source", "inspection"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")


class Invalid(ValueError):
    """The supplied contract or report cannot be interpreted safely."""


def require(condition, message):
    if not condition:
        raise Invalid(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise Invalid(f"Non-finite JSON number: {value}")


def finite_tree(value):
    if isinstance(value, float):
        require(math.isfinite(value), "Non-finite JSON number")
    elif isinstance(value, dict):
        for item in value.values():
            finite_tree(item)
    elif isinstance(value, list):
        for item in value:
            finite_tree(item)


def read_json(path):
    value = json.loads(Path(path).read_text(encoding="utf-8"),
                       object_pairs_hook=unique_object,
                       parse_constant=reject_constant)
    finite_tree(value)
    require(isinstance(value, dict), "JSON root must be an object")
    return value


def nonempty(value, label):
    require(isinstance(value, str) and bool(value.strip()),
            f"{label} must be a nonempty string")
    return value


def strings(value, label, allow_empty=False):
    require(isinstance(value, list), f"{label} must be an array")
    require(allow_empty or bool(value), f"{label} must not be empty")
    for item in value:
        nonempty(item, label)
    require(len(value) == len(set(value)), f"Duplicate entries in {label}")
    return value


def positive_int(value, label):
    require(type(value) is int and value > 0, f"{label} must be a positive integer")


def root_dir(value):
    root = Path(value).resolve(strict=True)
    require(root.is_dir(), "root must be a directory")
    return root


def relative(value):
    nonempty(value, "manifest path")
    path = PurePosixPath(value)
    require(not path.is_absolute() and ".." not in path.parts
            and "\\" not in value and "\x00" not in value
            and not re.match(r"^[A-Za-z]:", value)
            and value == path.as_posix() and value != ".",
            f"Unsafe or noncanonical relative path: {value}")
    return value


def file_digest(root, value):
    path = (root / relative(value)).resolve(strict=True)
    require(path.is_relative_to(root), f"Path escapes root: {value}")
    require(path.is_file(), f"Not a regular file: {value}")
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def snapshot(root, paths):
    strings(paths, "paths")
    files = {relative(path): file_digest(root, path) for path in paths}
    return {"id": digest({"files": files}), "files": files}


def validate_contract(contract):
    require(type(contract.get("schema_version")) is int
            and contract["schema_version"] == 1, "Unsupported contract schema")
    nonempty(contract.get("run_id"), "run_id")
    require(contract.get("visual_mode") in ("rendered", "text"),
            "visual_mode must be rendered or text")
    threshold = contract.get("threshold")
    require(type(threshold) in (int, float) and 0 <= threshold <= 10
            and math.isfinite(threshold), "threshold must be a finite number from 0 to 10")
    require("max_rounds" in contract, "max_rounds must be explicit")
    if contract["max_rounds"] is not None:
        positive_int(contract["max_rounds"], "max_rounds")
    strings(contract.get("required_checks"), "required_checks")
    criteria = contract.get("criteria")
    require(isinstance(criteria, dict) and set(criteria) == set(ROLES),
            "Contract must define exactly four critic roles")
    for role in ROLES:
        require(len(strings(criteria[role], f"{role} criteria")) == 5,
                f"{role} must define exactly five criteria")


def validate_manifest(manifest):
    require(isinstance(manifest, dict) and isinstance(manifest.get("files"), dict)
            and bool(manifest["files"]), "Snapshot must contain a nonempty files object")
    files = manifest["files"]
    for path, sha in files.items():
        relative(path)
        require(isinstance(sha, str) and SHA256.fullmatch(sha), "Invalid file hash")
    require(manifest.get("id") == digest({"files": files}), "Snapshot hash mismatch")
    return files


def new_report(contract, manifest, round_number):
    validate_contract(contract)
    validate_manifest(manifest)
    positive_int(round_number, "round")
    cap = contract["max_rounds"]
    require(cap is None or round_number <= cap, "Report exceeds max_rounds")
    return {"schema_version": 1, "round": round_number, "contract_hash": digest(contract),
            "snapshot": manifest, "evidence": {},
            "critics": [{"role": role, "snapshot_id": manifest["id"], "review": "full",
                         "criteria": [{"id": cid, "points": None, "evidence": [],
                                       "reason": "Not reviewed yet."}
                                      for cid in contract["criteria"][role]], "findings": []}
                        for role in ROLES],
            "checks": [{"id": cid, "status": "unverified", "evidence": []}
                       for cid in contract["required_checks"]]}


def check(root, contract, report):
    validate_contract(contract)
    require(type(report.get("schema_version")) is int
            and report["schema_version"] == 1, "Unsupported report schema")
    round_number = report.get("round")
    positive_int(round_number, "round")
    cap = contract["max_rounds"]
    require(cap is None or round_number <= cap, "Report exceeds max_rounds")
    expected_contract = digest(contract)
    require(report.get("contract_hash") == expected_contract, "Contract hash mismatch")
    manifest = report.get("snapshot")
    files = validate_manifest(manifest)
    blocked, failures = [], []
    for path, expected in files.items():
        try:
            if file_digest(root, path) != expected:
                blocked.append(f"Changed snapshot file: {path}")
        except (OSError, ValueError, RuntimeError) as error:
            blocked.append(f"Unavailable snapshot file: {path}: {error}")
    snapshot_valid = not blocked
    evidence = report.get("evidence")
    require(isinstance(evidence, dict), "evidence must be an object")
    untracked_evidence = set()
    for key, item in evidence.items():
        nonempty(key, "evidence ID")
        require(isinstance(item, dict), "Evidence entry must be an object")
        path = relative(item.get("path"))
        require(item.get("kind") in KINDS, "Invalid evidence kind")
        if path not in files:
            blocked.append(f"Evidence not covered by snapshot: {key}")
            untracked_evidence.add(key)

    def inspect_refs(refs, label):
        if refs is None:
            refs = []
        strings(refs, f"{label} evidence", allow_empty=True)
        if not refs:
            blocked.append(f"Missing evidence: {label}")
        for key in refs:
            if key not in evidence:
                blocked.append(f"Unknown evidence {key}: {label}")
            elif key in untracked_evidence:
                blocked.append(f"Untracked evidence {key}: {label}")
        return {evidence[key]["kind"] for key in refs if key in evidence}

    critics = report.get("critics")
    require(isinstance(critics, list) and len(critics) == 4,
            "Exactly four critic reviews are required")
    scores, reviews, seen = {}, [], set()
    for critic in critics:
        require(isinstance(critic, dict), "Critic review must be an object")
        role = critic.get("role")
        require(isinstance(role, str) and role in ROLES and role not in seen,
                "Invalid or duplicate critic role")
        seen.add(role)
        require(critic.get("snapshot_id") == manifest["id"], "Critic snapshot mismatch")
        review = critic.get("review")
        require(review in ("full", "delta", "cached"), "Invalid review mode")
        reviews.append(review)
        criteria = critic.get("criteria")
        require(isinstance(criteria, list) and len(criteria) == 5,
                f"{role} must return five criteria")
        ids, points, kinds = set(), [], set()
        for criterion in criteria:
            require(isinstance(criterion, dict), "Criterion must be an object")
            cid = criterion.get("id")
            require(isinstance(cid, str) and cid in contract["criteria"][role]
                    and cid not in ids, f"Invalid or duplicate {role} criterion")
            ids.add(cid)
            value = criterion.get("points")
            require(value is None or (type(value) in (int, float)
                    and value in (0, 0.5, 1, 1.5, 2)), "Invalid criterion points")
            nonempty(criterion.get("reason"), "Criterion reason")
            if value is None:
                blocked.append(f"Unverified criterion: {role}.{cid}")
            before = len(blocked)
            kinds.update(inspect_refs(criterion.get("evidence"), f"{role}.{cid}"))
            points.append(value if len(blocked) == before else None)
        scores[role] = None if not snapshot_valid or None in points else sum(points)
        if role in ("design", "visual_qa"):
            acceptable = {"screenshot"} if contract["visual_mode"] == "rendered" else {
                "screenshot", "trace", "inspection", "source"}
            if not kinds.intersection(acceptable):
                blocked.append(f"{role} lacks required {contract['visual_mode']} evidence")
                scores[role] = None
        if scores[role] is not None and scores[role] < contract["threshold"]:
            failures.append(f"{role} below threshold")
        findings = critic.get("findings")
        require(isinstance(findings, list), "findings must be an array")
        for finding in findings:
            require(isinstance(finding, dict), "Finding must be an object")
            severity = finding.get("severity")
            require(severity in ("blocker", "major", "minor"), "Invalid finding severity")
            nonempty(finding.get("location"), "Finding location")
            nonempty(finding.get("problem"), "Finding problem")
            if severity in ("blocker", "major"):
                failures.append(f"{role}: {severity}: {finding['problem']}")
    checks = report.get("checks")
    require(isinstance(checks, list), "checks must be an array")
    checked = set()
    for item in checks:
        require(isinstance(item, dict), "Check must be an object")
        cid = item.get("id")
        require(isinstance(cid, str) and cid in contract["required_checks"]
                and cid not in checked, "Unknown or duplicate check ID")
        checked.add(cid)
        status = item.get("status")
        require(status in ("pass", "fail", "unverified"), "Invalid check status")
        inspect_refs(item.get("evidence"), f"check.{cid}")
        if status == "unverified":
            blocked.append(f"Unverified required check: {cid}")
        elif status == "fail":
            failures.append(f"Failed required check: {cid}")
    blocked.extend(f"Missing required check: {cid}"
                   for cid in contract["required_checks"] if cid not in checked)
    decision = ("BLOCKED" if blocked else "REVISE" if failures else
                "VERIFY" if any(mode != "full" for mode in reviews) else "PASS")
    reasons = blocked + failures
    if decision == "VERIFY":
        reasons.append("All four full reviews of the current snapshot are required")
    underlying_decision = decision
    if failures and cap is not None and round_number >= cap:
        reasons.append(f"Round limit reached; underlying decision: {decision}")
        decision = "ROUND_LIMIT"
    return {"decision": decision, "round": round_number, "scores": scores,
            "underlying_decision": underlying_decision,
            "can_build_next": decision != "PASS" and (cap is None or round_number < cap),
            "threshold": contract["threshold"], "reasons": reasons,
            "snapshot_id": manifest["id"], "contract_hash": expected_contract}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    snap = commands.add_parser("snapshot")
    snap.add_argument("--root", required=True)
    snap.add_argument("--paths", nargs="+", required=True)
    snap.add_argument("--out")
    verify = commands.add_parser("check")
    verify.add_argument("--root", required=True)
    verify.add_argument("--contract", required=True)
    verify.add_argument("--report", required=True)
    contract_hash = commands.add_parser("contract-hash")
    contract_hash.add_argument("file")
    new = commands.add_parser("new-report")
    new.add_argument("--contract", required=True)
    new.add_argument("--snapshot", required=True)
    new.add_argument("--round", required=True, type=int)
    new.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        if args.command == "snapshot":
            result = snapshot(root_dir(args.root), args.paths)
        elif args.command == "new-report":
            result = new_report(read_json(args.contract), read_json(args.snapshot), args.round)
        elif args.command == "contract-hash":
            contract = read_json(args.file)
            validate_contract(contract)
            result = {"contract_hash": digest(contract)}
        else:
            result = check(root_dir(args.root), read_json(args.contract), read_json(args.report))
        if getattr(args, "out", None):
            with Path(args.out).open("x", encoding="utf-8") as stream:
                stream.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        return 0 if args.command != "check" or result["decision"] == "PASS" else 1
    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as error:
        print(json.dumps({"decision": "INVALID", "errors": [str(error)]}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
