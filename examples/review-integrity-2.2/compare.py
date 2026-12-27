# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Replay synthetic review records against two pinned versions. No API keys or model calls."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[2]
OLD = "197a88731321dcc570332d0b75937ba5a85f4226"
NEW = "39e1f5b920ad59114d1a8a0a4f4e176beb925c6e"
CASES = ("valid", "new brief", "new round", "remapped citations",
         "unfinished reason", "stale snapshot", "wrong scale", "missing proof")


def source(ref, name):
    return subprocess.check_output(
        ["git", "show", f"{ref}:skills/jp-proofcraft/{name}"], cwd=REPO)


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    return path


def size(value):
    return len(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def replay(root, ref):
    root.mkdir()
    for name in ("checks.py", "gate.py"):
        (root / name).write_bytes(source(ref, "scripts/" + name))

    def cli(*args, check=False):
        result = subprocess.run([sys.executable, "-B", "gate.py", *args], cwd=root,
                                capture_output=True, text=True)
        data = json.loads(result.stdout)
        if result.returncode and not check:
            raise RuntimeError(data)
        return data

    # Only the report format differs between versions. All judgments are synthetic.
    (root / "answer.txt").write_text("Total: 12\n", encoding="utf-8")
    (root / "inputs.txt").write_text("5 + 7\n", encoding="utf-8")
    evidence = {"answer": {"path": "answer.txt", "kind": "source"},
                "inputs": {"path": "inputs.txt", "kind": "source"}}
    manifest = cli("snapshot", "--root", ".", "--paths", "answer.txt", "inputs.txt")
    save(root / "snapshot.json", manifest)
    save(root / "map.json", evidence)
    # Reuse the published four-role vocabulary to hold assignment size constant.
    template = json.loads(source(NEW, "assets/contract.example.json"))
    roles = template["criteria"]
    contract = dict(schema_version=3, run_id="portable-example", threshold=9,
                    max_rounds=None, visual_mode="text", brief={"locale": "en"},
                    required_checks=["sum"], check_evidence_kinds={"sum": ["source"]},
                    command_checks={}, deliverables=["answer.txt"],
                    criteria=roles, criterion_observations=template["criterion_observations"],
                    required_coverage=[dict(id="sum", deliverable="answer.txt",
                                            description="Inspect the stated result",
                                            evidence_kinds=["source"], review_roles=list(roles))])
    if ref == NEW:
        contract["bind_reviews"] = True
    save(root / "contract.json", contract)
    args = ["--contract", "contract.json", "--snapshot", "snapshot.json", "--round", "1"]
    report = cli("new-report", *args)
    report["evidence"] = evidence
    report["checks"][0].update(status="pass", evidence=["answer", "inputs"])
    report["coverage"][0]["evidence"] = ["answer"]
    scoped = full = 0
    for index, role in enumerate(roles):
        if ref == NEW:
            packet = cli("critic-packet", *args, "--role", role, "--evidence", "map.json")
            scoped += size(packet)
            full += size(dict(packet, observations=contract["criterion_observations"]))
            report["critics"][index] = packet["response"]
        for item in report["critics"][index]["criteria"]:
            item.update(points=2, reason="Fixture observation for " + item["id"],
                        evidence=["answer"])
    results = {}
    for case in CASES:
        c, r = deepcopy(contract), deepcopy(report)
        criterion = r["critics"][0]["criteria"][0]
        if case == "new brief":
            c["brief"]["locale"] = "es"
            save(root / "contract.json", c)
            r["contract_hash"] = cli("contract-hash", "contract.json")["contract_hash"]
        elif case == "new round":
            r["round"] = 2
        elif case == "remapped citations":
            r["evidence"] = {"inputs": evidence["answer"], "answer": evidence["inputs"]}
        elif case == "unfinished reason":
            criterion["reason"] = "Not reviewed yet."
        elif case == "stale snapshot":
            r["critics"][0]["snapshot_id"] = "0" * 64
        elif case == "wrong scale":
            criterion["points"] = 10
        elif case == "missing proof":
            criterion["points"] = None
        save(root / "contract.json", c)
        save(root / "report.json", r)
        results[case] = cli("check", "--root", ".", "--contract", "contract.json",
                            "--report", "report.json", check=True)["decision"]
    if ref == NEW:
        print(f"Four packets, compact UTF-8 JSON: {full} bytes with all rubrics, {scoped} scoped")
    return results


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        old = replay(Path(tmp) / "old", OLD)
        new = replay(Path(tmp) / "new", NEW)
    for case in CASES:
        print(f"{case:22}  {old[case]:8}  {new[case]:8}")
    if (list(old.values()) != ["PASS"] * 5 + ["INVALID", "INVALID", "BLOCKED"]
            or list(new.values()) != ["PASS"] + ["INVALID"] * 6 + ["BLOCKED"]):
        raise SystemExit("Unexpected decisions. Inspect the output before drawing conclusions.")
