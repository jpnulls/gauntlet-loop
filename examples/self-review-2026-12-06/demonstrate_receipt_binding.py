#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Controlled record-format demonstration; synthetic scores are not real review."""
import argparse
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    repo = Path(args.repo).resolve(strict=True)
    sys.path.insert(0, str(repo / "skills/jp-proofcraft/scripts"))
    import gate
    frozen = repo / "examples/self-review-2026-12-06/frozen-controller/gate.py"
    output = Path(args.out)
    # Refuse an existing output before executing the demonstration.
    with output.open("x", encoding="utf-8") as stream, tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "value.txt").write_text("4\n")
        (root / "check_value.py").write_text(
            "from pathlib import Path\nassert Path('value.txt').read_text().strip() == '4'\n")
        contract = {
            "schema_version": 3, "run_id": "receipt-binding-demonstration",
            "visual_mode": "text", "threshold": 9, "max_rounds": None,
            "deliverables": ["value.txt"], "required_checks": ["value_check"],
            "check_evidence_kinds": {"value_check": ["test"]},
            "required_coverage": [{"id": "value", "deliverable": "value.txt",
                "description": "Controlled record-format fixture, not a quality judgment.",
                "evidence_kinds": ["source"], "review_roles": list(gate.ROLES)}],
            "criteria": {r: [f"c{i}" for i in range(5)] for r in gate.ROLES},
            "criterion_observations": {r: {f"c{i}": "Synthetic structural test criterion."
                for i in range(5)} for r in gate.ROLES},
            "command_checks": {"value_check": {"argv": [sys.executable, "check_value.py"],
                "cwd": ".", "inputs": ["value.txt", "check_value.py"], "timeout_seconds": 5}}}
        receipt = gate.command_capture.capture(root, contract["run_id"], "value_check",
                                               contract["command_checks"]["value_check"], "check.json")
        names = ["value.txt", "check_value.py", "check.json", "check.json.stdout", "check.json.stderr"]

        def report_for_current_bytes():
            report = gate.new_report(contract, gate.snapshot(root, names), 1)
            report["evidence"] = {"value": {"path": "value.txt", "kind": "source"},
                                  "captured": {"path": "check.json", "kind": "test"}}
            report["coverage"][0]["evidence"] = ["value"]
            report["checks"][0].update(status="pass", evidence=["captured"], command_receipt="captured")
            for critic in report["critics"]:
                for criterion in critic["criteria"]:
                    criterion.update(points=2, evidence=["value"], reason="Synthetic score for a format-boundary probe; no actual review.")
            return report

        fresh = gate.check(root, contract, report_for_current_bytes())
        (root / "value.txt").write_text("5\n")
        stale_report = report_for_current_bytes()
        current = gate.check(root, contract, stale_report)
        legacy_contract, legacy_report = copy.deepcopy(contract), copy.deepcopy(stale_report)
        legacy_contract["schema_version"] = legacy_report["schema_version"] = 2
        legacy_contract.pop("command_checks")
        legacy_contract.pop("criterion_observations")
        legacy_report["checks"][0].pop("command_receipt")
        legacy_report["contract_hash"] = gate.digest(legacy_contract)
        for name, value in (("contract.json", legacy_contract), ("report.json", legacy_report)):
            (root / name).write_text(json.dumps(value))
        command = [sys.executable, str(frozen), "check", "--root", str(root),
                   "--contract", str(root / "contract.json"), "--report", str(root / "report.json")]
        legacy = subprocess.run(command, capture_output=True, text=True, timeout=10)
        old = json.loads(legacy.stdout)
        observed = {"purpose": __doc__, "limitation": "Schema 2 never promised command-input binding; this is an enforcement extension, not a discovered violation of its documented contract.",
                    "captured_command": receipt, "fresh_schema3": fresh,
                    "edited_input_with_old_receipt_schema3": current,
                    "edited_input_with_old_receipt_schema2": old,
                    "legacy_process": {"command": command, "exit_code": legacy.returncode,
                                       "stdout": legacy.stdout, "stderr": legacy.stderr}}
        json.dump(observed, stream, indent=2); stream.write("\n")
        good = (fresh["decision"], current["decision"], old["decision"], legacy.returncode) == (
            "PASS", "BLOCKED", "PASS", 0)
        print(json.dumps({"matched_expected_boundary": good, "fresh_schema3": fresh["decision"],
                          "stale_schema3": current["decision"], "stale_schema2": old["decision"]}))
        return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
