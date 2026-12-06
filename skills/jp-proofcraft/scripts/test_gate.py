#!/usr/bin/env python3
# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Run with: python3 -m unittest discover -s scripts -p 'test_gate.py' -v."""
import base64
import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path

import gate


class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "artifact.txt").write_text("A useful, complete deliverable.\n")
        (self.root / "test.log").write_text("Main action: PASS\n")
        (self.root / "view.png").write_bytes(base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8"
            "/x8AAwMCAO+j11kAAAAASUVORK5CYII="))
        self.contract = {"schema_version": 1, "run_id": "test-run", "threshold": 9,
                         "visual_mode": "rendered", "max_rounds": None,
                         "required_checks": ["main-action"],
                         "criteria": {role: [f"c{i}" for i in range(5)]
                                      for role in gate.ROLES},
                         "brief": {"objective": "Useful artifact", "publish": False}}
        snap = gate.snapshot(self.root, ["artifact.txt", "test.log", "view.png"])
        self.report = {
            "schema_version": 1, "round": 1, "contract_hash": gate.digest(self.contract),
            "snapshot": snap,
            "evidence": {"render": {"path": "view.png", "kind": "screenshot"},
                         "test": {"path": "test.log", "kind": "test"}},
            "critics": [{"role": role, "snapshot_id": snap["id"], "review": "full",
                         "criteria": [{"id": f"c{i}", "points": 2,
                                       "evidence": ["render"],
                                       "reason": "Observed in the supplied fixture."}
                                      for i in range(5)], "findings": []}
                        for role in gate.ROLES],
            "checks": [{"id": "main-action", "status": "pass", "evidence": ["test"]}]}

    def run_cli(self, command=None, raw_report=None):
        contract_path, report_path = self.root / "contract.json", self.root / "report.json"
        contract_path.write_text(json.dumps(self.contract), encoding="utf-8")
        report_path.write_text(raw_report if raw_report is not None else json.dumps(self.report),
                               encoding="utf-8")
        args = command or ["check", "--root", str(self.root), "--contract",
                           str(contract_path), "--report", str(report_path)]
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = gate.main(args)
        return code, json.loads(output.getvalue())

    def assert_decision(self, expected, exit_code=1):
        code, result = self.run_cli()
        self.assertEqual(exit_code, code, result)
        self.assertEqual(expected, result["decision"], result)
        return result

    def rehash_contract(self):
        self.report["contract_hash"] = gate.digest(self.contract)

    def test_first_full_verified_candidate_passes_without_confirmation(self):
        result = self.assert_decision("PASS", 0)
        self.assertEqual({role: 10 for role in gate.ROLES}, result["scores"])
        self.assertEqual(1, result["round"])
        self.assertEqual("PASS", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])

    def test_unbounded_rounds_continue_past_two_until_threshold_is_met(self):
        self.assertIsNone(self.contract["max_rounds"])
        self.assertEqual(9, self.contract["threshold"])
        self.report["critics"][0]["criteria"][0]["points"] = 0
        for number in (1, 2, 3, 4):
            with self.subTest(round=number):
                generated = gate.new_report(self.contract, self.report["snapshot"], number)
                self.assertEqual(number, generated["round"])
                self.report["round"] = number
                result = self.assert_decision("REVISE")
                self.assertEqual("REVISE", result["underlying_decision"])
                self.assertTrue(result["can_build_next"])
        self.report["round"] = 5
        self.report["critics"][0]["criteria"][0]["points"] = 1
        result = self.assert_decision("PASS", 0)
        self.assertEqual(9, result["scores"]["design"])
        self.assertFalse(result["can_build_next"])

    def test_configured_threshold_applies_to_each_critic_without_averaging(self):
        for threshold in (8.5, 9.5):
            self.contract["threshold"] = threshold
            self.rehash_contract()
            for critic in self.report["critics"]:
                with self.subTest(threshold=threshold, role=critic["role"]):
                    criterion = critic["criteria"][0]
                    criterion["points"] = threshold - 8.5
                    result = self.assert_decision("REVISE")
                    self.assertEqual(threshold, result["threshold"])
                    self.assertEqual(threshold - 0.5, result["scores"][critic["role"]])
                    self.assertGreater(sum(result["scores"].values()) / 4, threshold)
                    self.assertIn(f"{critic['role']} below threshold", result["reasons"])
                    criterion["points"] = threshold - 8
                    result = self.assert_decision("PASS", 0)
                    self.assertEqual(threshold, result["scores"][critic["role"]])
                    criterion["points"] = 2

    def test_explicit_two_round_cap_stops_unpassed_second_round(self):
        self.contract["max_rounds"] = 2
        self.rehash_contract()
        self.report["critics"][0]["criteria"][0]["points"] = 0
        result = self.assert_decision("REVISE")
        self.assertTrue(result["can_build_next"])
        self.report["round"] = 2
        result = self.assert_decision("ROUND_LIMIT")
        self.assertEqual("REVISE", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])
        with self.assertRaises(gate.Invalid):
            gate.new_report(self.contract, self.report["snapshot"], 3)
        self.report["round"] = 3
        self.assert_decision("INVALID", 2)

    def test_exact_threshold_passes_without_rounding(self):
        for critic in self.report["critics"]:
            critic["criteria"][0]["points"] = 1
        self.assert_decision("PASS", 0)
        self.report["critics"][0]["criteria"][1]["points"] = 1.5
        self.assert_decision("REVISE")

    def test_averages_and_claimed_scores_do_not_override_failures(self):
        critic = self.report["critics"][0]
        critic["criteria"][0]["points"] = 0
        critic["score"] = 10
        result = self.assert_decision("REVISE")
        self.assertEqual(8, result["scores"]["design"])

    def test_major_and_blocker_findings_override_scores(self):
        for severity in ("major", "blocker"):
            with self.subTest(severity=severity):
                self.report["critics"][0]["findings"] = [
                    {"severity": severity, "location": "main action",
                     "problem": "The promised action does not work."}]
                self.assert_decision("REVISE")

    def test_minor_finding_does_not_change_acceptance_rule(self):
        self.report["critics"][0]["findings"] = [
            {"severity": "minor", "location": "caption", "problem": "Optional polish."}]
        self.assert_decision("PASS", 0)

    def test_delta_and_cached_reviews_cannot_pass(self):
        for mode in ("delta", "cached"):
            with self.subTest(mode=mode):
                self.report["critics"][0]["review"] = mode
                self.assert_decision("VERIFY")

    def test_last_allowed_round_can_pass(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        self.assert_decision("PASS", 0)
        self.report["critics"][0]["criteria"][0]["points"] = 0
        self.assert_decision("ROUND_LIMIT")

    def test_cap_blocks_new_candidates_but_allows_evidence_completion(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        self.report["critics"][0]["review"] = "cached"
        result = self.assert_decision("VERIFY")
        self.assertFalse(result["can_build_next"])
        self.assertEqual("VERIFY", result["underlying_decision"])
        (self.root / "artifact.txt").unlink()
        result = self.assert_decision("BLOCKED")
        self.assertFalse(result["can_build_next"])
        self.assertEqual("BLOCKED", result["underlying_decision"])

    def test_final_round_missing_evidence_can_complete_same_candidate(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        snapshot_id = self.report["snapshot"]["id"]
        self.report["critics"][0]["criteria"][0]["evidence"] = []
        self.report["checks"][0]["status"] = "unverified"
        result = self.assert_decision("BLOCKED")
        self.assertFalse(result["can_build_next"])
        self.report["critics"][0]["criteria"][0]["evidence"] = ["render"]
        self.report["checks"][0]["status"] = "pass"
        result = self.assert_decision("PASS", 0)
        self.assertEqual(snapshot_id, result["snapshot_id"])
        self.assertFalse(result["can_build_next"])

    def test_final_round_cached_reviews_can_complete_same_candidate(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        snapshot_id = self.report["snapshot"]["id"]
        self.report["critics"][0]["review"] = "cached"
        self.assert_decision("VERIFY")
        self.report["critics"][0]["review"] = "full"
        result = self.assert_decision("PASS", 0)
        self.assertEqual(snapshot_id, result["snapshot_id"])

    def test_known_failure_at_cap_prevents_new_candidate_even_when_blocked(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        self.report["critics"][0]["criteria"][0]["evidence"] = []
        self.report["checks"][0]["status"] = "fail"
        result = self.assert_decision("ROUND_LIMIT")
        self.assertEqual("BLOCKED", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])

    def test_beyond_cap_is_invalid_even_with_perfect_scores(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        self.report["round"] = 2
        self.assert_decision("INVALID", 2)

    def test_unreviewed_last_fix_invalidates_prior_approval(self):
        self.assert_decision("PASS", 0)
        (self.root / "artifact.txt").write_text("An unreviewed change.\n")
        result = self.assert_decision("BLOCKED")
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_missing_snapshot_file_blocks(self):
        (self.root / "test.log").unlink()
        result = self.assert_decision("BLOCKED")
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_changed_brief_cannot_reuse_contract_hash(self):
        self.contract["brief"]["objective"] = "A different objective"
        self.assert_decision("INVALID", 2)

    def test_forged_snapshot_id_and_mismatched_critic_are_invalid(self):
        original = copy.deepcopy(self.report)
        self.report["snapshot"]["id"] = "a" * 64
        self.assert_decision("INVALID", 2)
        self.report = original
        self.report["critics"][0]["snapshot_id"] = "b" * 64
        self.assert_decision("INVALID", 2)

    def test_unknown_points_and_missing_points_block(self):
        for remove in (False, True):
            criterion = self.report["critics"][0]["criteria"][0]
            criterion.pop("points", None)
            if not remove:
                criterion["points"] = None
            result = self.assert_decision("BLOCKED")
            self.assertIsNone(result["scores"]["design"])

    def test_missing_empty_and_unknown_evidence_block(self):
        criterion = self.report["critics"][0]["criteria"][0]
        for refs in (None, [], ["not-in-manifest"]):
            with self.subTest(refs=refs):
                criterion["evidence"] = refs
                result = self.assert_decision("BLOCKED")
                self.assertIsNone(result["scores"]["design"])

    def test_evidence_path_must_be_in_snapshot(self):
        self.report["evidence"]["render"]["path"] = "untracked.png"
        result = self.assert_decision("BLOCKED")
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_untracked_evidence_nulls_only_affected_current_reviews(self):
        self.report["evidence"]["untracked"] = {"path": "untracked.txt", "kind": "source"}
        self.report["critics"][1]["criteria"][0]["evidence"] = ["untracked"]
        result = self.assert_decision("BLOCKED")
        self.assertIsNone(result["scores"]["content"])
        self.assertEqual(10, result["scores"]["design"])
        self.assertEqual(10, result["scores"]["language"])
        self.assertEqual(10, result["scores"]["visual_qa"])

    def test_changed_or_missing_screenshot_nulls_all_scores_at_round_cap(self):
        self.contract["max_rounds"] = 1
        self.rehash_contract()
        (self.root / "view.png").write_bytes(b"Changed after capture")
        result = self.assert_decision("BLOCKED")
        self.assertFalse(result["can_build_next"])
        self.assertTrue(all(score is None for score in result["scores"].values()))
        (self.root / "view.png").unlink()
        result = self.assert_decision("BLOCKED")
        self.assertFalse(result["can_build_next"])
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_rendered_mode_requires_screenshot_for_each_visual_role(self):
        for role in ("design", "visual_qa"):
            original = copy.deepcopy(self.report)
            for critic in self.report["critics"]:
                if critic["role"] == role:
                    for criterion in critic["criteria"]:
                        criterion["evidence"] = ["test"]
            result = self.assert_decision("BLOCKED")
            self.assertTrue(any(role in reason for reason in result["reasons"]))
            self.assertIsNone(result["scores"][role])
            self.report = original

    def test_plain_text_source_is_valid_only_in_text_mode(self):
        self.report["evidence"]["render"] = {"path": "artifact.txt", "kind": "source"}
        self.assert_decision("BLOCKED")
        self.contract["visual_mode"] = "text"
        self.rehash_contract()
        self.assert_decision("PASS", 0)

    def test_inspection_is_valid_for_text_only(self):
        self.report["evidence"]["render"]["kind"] = "inspection"
        self.assert_decision("BLOCKED")
        self.contract["visual_mode"] = "text"
        self.rehash_contract()
        self.assert_decision("PASS", 0)

    def test_missing_failed_and_unverified_required_checks(self):
        self.report["checks"][0]["status"] = "fail"
        self.assert_decision("REVISE")
        self.report["checks"][0]["status"] = "unverified"
        self.assert_decision("BLOCKED")
        self.report["checks"] = []
        self.assert_decision("BLOCKED")

    def test_contract_cannot_remove_all_checks_or_criteria(self):
        original = copy.deepcopy(self.contract)
        for field, value in (("required_checks", []), ("criteria", {})):
            self.contract = copy.deepcopy(original)
            self.contract[field] = value
            self.rehash_contract()
            self.assert_decision("INVALID", 2)

    def test_duplicates_are_rejected(self):
        original = copy.deepcopy(self.report)
        self.report["critics"][1] = copy.deepcopy(self.report["critics"][0])
        self.assert_decision("INVALID", 2)
        self.report = copy.deepcopy(original)
        self.report["critics"][0]["criteria"][1] = copy.deepcopy(
            self.report["critics"][0]["criteria"][0])
        self.assert_decision("INVALID", 2)
        self.report = copy.deepcopy(original)
        self.report["checks"].append(copy.deepcopy(self.report["checks"][0]))
        self.assert_decision("INVALID", 2)

    def test_numeric_booleans_are_rejected(self):
        original = copy.deepcopy(self.report)
        for field in ("round", "schema_version"):
            self.report = copy.deepcopy(original)
            self.report[field] = True
            self.assert_decision("INVALID", 2)
        self.report = original
        self.report["critics"][0]["criteria"][0]["points"] = True
        self.assert_decision("INVALID", 2)

    def test_invalid_thresholds_and_caps_are_rejected(self):
        original = copy.deepcopy(self.contract)
        for field, value in (("threshold", True), ("threshold", -1), ("threshold", 10.5),
                             ("threshold", "9"), ("threshold", 10 ** 400),
                             ("max_rounds", False), ("max_rounds", 0), ("max_rounds", 1.5)):
            with self.subTest(field=field, value=value):
                self.contract = copy.deepcopy(original)
                self.contract[field] = value
                self.rehash_contract()
                self.assert_decision("INVALID", 2)

    def test_nonfinite_and_duplicate_json_keys_are_rejected(self):
        valid = json.dumps(self.report)
        for token in ("NaN", "Infinity", "-Infinity", "1e999"):
            code, result = self.run_cli(raw_report=valid.replace('"round": 1', f'"round": {token}'))
            self.assertEqual((2, "INVALID"), (code, result["decision"]))
        code, result = self.run_cli(raw_report=valid.replace('"round": 1', '"round": 1, "round": 2'))
        self.assertEqual((2, "INVALID"), (code, result["decision"]))

    def test_malformed_types_fail_closed(self):
        original = copy.deepcopy(self.report)
        for field in ("evidence", "critics", "checks", "snapshot"):
            self.report = copy.deepcopy(original)
            self.report[field] = 7
            self.assert_decision("INVALID", 2)
        self.report = original
        self.report["evidence"]["render"]["kind"] = []
        self.assert_decision("INVALID", 2)

    def test_snapshot_rejects_unsafe_missing_directory_and_empty_paths(self):
        for path in ("", ".", "../outside", "/etc/passwd", "a/../artifact.txt",
                     "./artifact.txt", "C:\\Windows\\file", "missing", "folder"):
            with self.subTest(path=path):
                (self.root / "folder").mkdir(exist_ok=True)
                with self.assertRaises((gate.Invalid, OSError)):
                    gate.snapshot(self.root, [path])
        with self.assertRaises(gate.Invalid):
            gate.snapshot(self.root, [])

    def test_snapshot_order_is_irrelevant_and_duplicates_invalid(self):
        a = gate.snapshot(self.root, ["artifact.txt", "test.log"])
        b = gate.snapshot(self.root, ["test.log", "artifact.txt"])
        self.assertEqual(a, b)
        with self.assertRaises(gate.Invalid):
            gate.snapshot(self.root, ["test.log", "test.log"])

    def test_symlink_inside_root_works_but_escape_and_swap_fail(self):
        with tempfile.TemporaryDirectory() as outside:
            outside_file = Path(outside) / "secret.txt"
            outside_file.write_text("Must not read this external file")
            link = self.root / "link.txt"
            link.symlink_to(self.root / "artifact.txt")
            snap = gate.snapshot(self.root, ["link.txt"])
            self.assertEqual(gate.file_digest(self.root, "artifact.txt"), snap["files"]["link.txt"])
            link.unlink()
            link.symlink_to(outside_file)
            with self.assertRaises(gate.Invalid):
                gate.snapshot(self.root, ["link.txt"])
            (self.root / "artifact.txt").unlink()
            (self.root / "artifact.txt").symlink_to(outside_file)
            self.assert_decision("BLOCKED")

    def test_manifest_traversal_is_invalid_even_with_matching_hash(self):
        files = self.report["snapshot"]["files"]
        files["../outside"] = "a" * 64
        self.report["snapshot"]["id"] = gate.digest({"files": files})
        self.assert_decision("INVALID", 2)

    def test_snapshot_cli_writes_exact_output_and_hash_cli_covers_brief(self):
        output_path = self.root / "snapshot.json"
        code, result = self.run_cli(["snapshot", "--root", str(self.root), "--paths",
                                     "artifact.txt", "--out", str(output_path)])
        self.assertEqual(0, code)
        self.assertEqual(result, json.loads(output_path.read_text()))
        code, before = self.run_cli(["contract-hash", str(self.root / "contract.json")])
        self.assertEqual(0, code)
        self.contract["brief"]["objective"] = "Another result"
        code, after = self.run_cli(["contract-hash", str(self.root / "contract.json")])
        self.assertEqual(0, code)
        self.assertNotEqual(before, after)

    def test_new_report_is_complete_but_cannot_pass_without_reviews(self):
        manifest_path = self.root / "snapshot.json"
        manifest_path.write_text(json.dumps(self.report["snapshot"]))
        code, generated = self.run_cli([
            "new-report", "--contract", str(self.root / "contract.json"),
            "--snapshot", str(manifest_path), "--round", "1"])
        self.assertEqual(0, code)
        self.assertEqual(4, len(generated["critics"]))
        self.assertEqual(20, sum(len(c["criteria"]) for c in generated["critics"]))
        self.assertTrue(all(c["points"] is None for critic in generated["critics"]
                            for c in critic["criteria"]))
        self.assertEqual("unverified", generated["checks"][0]["status"])
        self.report = generated
        result = self.assert_decision("BLOCKED")
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_new_report_preserves_existing_output(self):
        manifest_path, output_path = self.root / "snapshot.json", self.root / "round-1.json"
        manifest_path.write_text(json.dumps(self.report["snapshot"]))
        args = ["new-report", "--contract", str(self.root / "contract.json"),
                "--snapshot", str(manifest_path), "--round", "1", "--out", str(output_path)]
        code, generated = self.run_cli(args)
        self.assertEqual(0, code)
        self.assertEqual(generated, json.loads(output_path.read_text()))
        original = output_path.read_bytes()
        code, result = self.run_cli(args)
        self.assertEqual((2, "INVALID"), (code, result["decision"]))
        self.assertEqual(original, output_path.read_bytes())

    def test_new_report_validates_round_contract_and_manifest(self):
        manifest = self.report["snapshot"]
        for number in (0, -1, True):
            with self.assertRaises(gate.Invalid):
                gate.new_report(self.contract, manifest, number)
        self.contract["max_rounds"] = 1
        with self.assertRaises(gate.Invalid):
            gate.new_report(self.contract, manifest, 2)
        bad = copy.deepcopy(manifest)
        bad["id"] = "a" * 64
        with self.assertRaises(gate.Invalid):
            gate.new_report(self.contract, bad, 1)
        self.contract["required_checks"] = []
        with self.assertRaises(gate.Invalid):
            gate.new_report(self.contract, manifest, 1)


class GateV2Tests(unittest.TestCase):
    run_cli = GateTests.run_cli
    assert_decision = GateTests.assert_decision
    rehash_contract = GateTests.rehash_contract

    def setUp(self):
        GateTests.setUp(self)
        self.contract.update({
            "schema_version": 2,
            "deliverables": ["artifact.txt"],
            "required_coverage": [{"id": "primary-view", "deliverable": "artifact.txt",
                                   "description": "The primary output at the agreed viewport",
                                   "evidence_kinds": ["screenshot"],
                                   "review_roles": ["design", "visual_qa"]}],
            "check_evidence_kinds": {"main-action": ["test", "trace"]},
            "time_limit_minutes": None, "cost_limit": None})
        self.report.update({"schema_version": 2,
                            "coverage": [{"id": "primary-view", "evidence": ["render"]}],
                            "elapsed_seconds": None, "cost": None})
        self.rehash_contract()

    def test_complete_v2_candidate_passes_with_capture_limit_warning(self):
        result = self.assert_decision("PASS", 0)
        self.assertEqual(1, len(result["warnings"]))
        self.assertIn("captured command receipts are not enforced", result["warnings"][0])
        self.assertFalse(result["can_build_next"])

    def test_post_verdict_receipt_does_not_create_a_self_hash_cycle(self):
        self.contract["execution_receipt"] = "run-report.md"
        self.rehash_contract()
        first = self.assert_decision("PASS", 0)
        (self.root / "run-report.md").write_text(
            f"{first['decision']} — scores: {first['scores']}\n")
        second = self.assert_decision("PASS", 0)
        self.assertEqual(first["snapshot_id"], second["snapshot_id"])
        (self.root / "artifact.txt").write_text("An unreviewed substantive edit.\n")
        self.assert_decision("BLOCKED")

    def test_execution_receipt_cannot_replace_a_primary_deliverable(self):
        self.contract["execution_receipt"] = "artifact.txt"
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_execution_receipt_cannot_enter_the_candidate_snapshot(self):
        self.contract["execution_receipt"] = "run-report.md"
        (self.root / "run-report.md").write_text("Unfinished process receipt.\n")
        snap = gate.snapshot(self.root, ["artifact.txt", "test.log", "view.png", "run-report.md"])
        with self.assertRaises(gate.Invalid):
            gate.new_report(self.contract, snap, 1)
        self.report["snapshot"] = snap
        for critic in self.report["critics"]:
            critic["snapshot_id"] = snap["id"]
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_execution_receipt_path_must_be_canonical_or_null(self):
        for path in ("", "../report.md", "/report.md", "./report.md", [], True):
            with self.subTest(path=path):
                self.contract["execution_receipt"] = path
                self.rehash_contract()
                self.assert_decision("INVALID", 2)
        self.contract["execution_receipt"] = None
        self.rehash_contract()
        self.assert_decision("PASS", 0)

    def test_v1_compatibility_explicitly_discloses_unenforced_obligations(self):
        self.contract["schema_version"] = self.report["schema_version"] = 1
        self.report["coverage"] = []
        self.contract["time_limit_minutes"] = 1
        self.report["elapsed_seconds"] = 600
        self.rehash_contract()
        result = self.assert_decision("PASS", 0)
        self.assertTrue(any("Schema 1 compatibility" in warning for warning in result["warnings"]))
        self.assertTrue(any("coverage" in warning for warning in result["warnings"]))

    def test_report_cannot_downgrade_v2_contract(self):
        self.report["schema_version"] = 1
        self.assert_decision("INVALID", 2)

    def test_receipts_without_primary_deliverable_cannot_pass(self):
        self.report["snapshot"] = gate.snapshot(self.root, ["view.png", "test.log"])
        for critic in self.report["critics"]:
            critic["snapshot_id"] = self.report["snapshot"]["id"]
        result = self.assert_decision("BLOCKED")
        self.assertTrue(any("Primary deliverable missing" in reason for reason in result["reasons"]))
        self.assertTrue(all(score is None for score in result["scores"].values()))

    def test_every_deliverable_requires_coverage_obligation(self):
        self.contract["deliverables"].append("test.log")
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_missing_declared_mobile_error_coverage_blocks_visual_roles(self):
        self.contract["required_coverage"].append({
            "id": "mobile-error", "deliverable": "artifact.txt",
            "description": "Mobile error state", "evidence_kinds": ["screenshot"],
            "review_roles": ["design", "visual_qa"]})
        self.rehash_contract()
        result = self.assert_decision("BLOCKED")
        self.assertIsNone(result["scores"]["design"])
        self.assertIsNone(result["scores"]["visual_qa"])
        self.assertEqual(10, result["scores"]["content"])
        self.assertIn("Missing required coverage: mobile-error", result["reasons"])

    def test_coverage_must_be_declared_unique_and_well_formed(self):
        original = copy.deepcopy(self.report)
        for coverage in (None, {}, [7], [{"id": "unknown", "evidence": ["render"]}],
                         original["coverage"] * 2):
            with self.subTest(coverage=coverage):
                self.report = copy.deepcopy(original)
                self.report["coverage"] = coverage
                self.assert_decision("INVALID", 2)

    def test_omitted_empty_and_unknown_coverage_evidence_stay_unverified(self):
        for refs in (None, [], ["unknown"]):
            self.report["coverage"][0]["evidence"] = refs
            result = self.assert_decision("BLOCKED")
            self.assertIsNone(result["scores"]["design"])
        self.report.pop("coverage")
        self.assert_decision("BLOCKED")

    def test_source_cannot_stand_in_for_required_screenshot(self):
        self.report["evidence"]["source"] = {"path": "artifact.txt", "kind": "source"}
        self.report["coverage"][0]["evidence"] = ["source"]
        result = self.assert_decision("BLOCKED")
        self.assertTrue(any("Wrong evidence kind for coverage" in reason for reason in result["reasons"]))

    def test_required_role_must_actually_reference_coverage(self):
        self.report["evidence"]["second-view"] = {"path": "view.png", "kind": "screenshot"}
        self.report["coverage"][0]["evidence"] = ["second-view"]
        result = self.assert_decision("BLOCKED")
        self.assertTrue(any("has not reviewed required coverage" in reason for reason in result["reasons"]))
        for critic in self.report["critics"]:
            if critic["role"] in ("design", "visual_qa"):
                critic["criteria"][0]["evidence"].append("second-view")
        self.assert_decision("PASS", 0)

    def test_behavioral_check_requires_executed_evidence_kind(self):
        self.report["evidence"]["source"] = {"path": "artifact.txt", "kind": "source"}
        for refs in (["source"], ["source", "test"]):
            self.report["checks"][0]["evidence"] = refs
            result = self.assert_decision("BLOCKED")
            self.assertIn("Wrong evidence kind for check main-action: source", result["reasons"])

    def test_check_kind_contract_must_cover_exactly_all_checks(self):
        for specification in ({}, {"other": ["test"]}, {"main-action": []},
                              {"main-action": ["imaginary-kind"]}):
            self.contract["check_evidence_kinds"] = specification
            self.rehash_contract()
            self.assert_decision("INVALID", 2)

    def test_invalid_coverage_contracts_fail_closed(self):
        original = copy.deepcopy(self.contract)
        for field, value in (("id", ""), ("deliverable", "unlisted.txt"),
                             ("deliverable", "../artifact.txt"), ("description", ""),
                             ("evidence_kinds", []), ("evidence_kinds", ["imaginary-kind"]),
                             ("review_roles", []), ("review_roles", ["unknown-role"])):
            with self.subTest(field=field, value=value):
                self.contract = copy.deepcopy(original)
                self.contract["required_coverage"][0][field] = value
                self.rehash_contract()
                self.assert_decision("INVALID", 2)
        self.contract = copy.deepcopy(original)
        self.contract["required_coverage"] *= 2
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_nonvisual_code_deliverable_uses_source_and_tests_without_screenshots(self):
        self.contract["visual_mode"] = "text"
        self.contract["required_coverage"][0].update({
            "description": "API source and behavior", "evidence_kinds": ["source", "test"],
            "review_roles": list(gate.ROLES)})
        self.report["evidence"]["source"] = {"path": "artifact.txt", "kind": "source"}
        self.report["evidence"].pop("render")
        self.report["coverage"][0]["evidence"] = ["source", "test"]
        for critic in self.report["critics"]:
            for criterion in critic["criteria"]:
                criterion["evidence"] = ["source", "test"]
        self.rehash_contract()
        self.assert_decision("PASS", 0)

    def test_test_only_nonvisual_evidence_passes_without_weakening_rendered_requirements(self):
        self.contract["visual_mode"] = "text"
        self.contract["required_coverage"][0].update({
            "description": "Executed nonvisual behavior",
            "evidence_kinds": ["test"], "review_roles": list(gate.ROLES)})
        self.report["coverage"][0]["evidence"] = ["test"]
        for critic in self.report["critics"]:
            for criterion in critic["criteria"]:
                criterion["evidence"] = ["test"]
        self.rehash_contract()
        self.assert_decision("PASS", 0)
        self.contract["visual_mode"] = "rendered"
        self.rehash_contract()
        result = self.assert_decision("BLOCKED")
        for role in ("design", "visual_qa"):
            self.assertIsNone(result["scores"][role])
            self.assertIn(f"{role} lacks required rendered evidence", result["reasons"])

    def test_multi_output_contract_cannot_drop_second_artifact(self):
        (self.root / "second.txt").write_text("A second requested deliverable")
        self.contract["deliverables"].append("second.txt")
        self.contract["required_coverage"].append({
            "id": "second-output", "deliverable": "second.txt", "description": "Second output",
            "evidence_kinds": ["source"], "review_roles": ["content"]})
        self.rehash_contract()
        result = self.assert_decision("BLOCKED")
        self.assertIn("Primary deliverable missing from snapshot: second.txt", result["reasons"])
        self.assertIn("Missing required coverage: second-output", result["reasons"])

    def test_findings_identify_valid_affected_criteria(self):
        finding = {"severity": "minor", "location": "copy", "problem": "Optional polish"}
        self.report["critics"][0]["findings"] = [finding]
        for refs in (None, [], ["unknown"], ["c0", "c0"]):
            finding["criteria"] = refs
            self.assert_decision("INVALID", 2)
        finding["criteria"] = ["c0"]
        self.assert_decision("PASS", 0)

    def test_major_finding_cannot_coexist_with_perfect_affected_scores(self):
        critic = self.report["critics"][0]
        for severity in ("major", "blocker"):
            critic["findings"] = [{"severity": severity, "location": "main action",
                                   "problem": "The requested outcome fails", "criteria": ["c0", "c1"]}]
            critic["criteria"][0]["points"] = 2
            self.assert_decision("INVALID", 2)
            critic["criteria"][0]["points"] = 1.5
            result = self.assert_decision("REVISE")
            self.assertEqual(9.5, result["scores"]["design"])

    def test_declared_time_limit_requires_actual_elapsed_time(self):
        self.contract["time_limit_minutes"] = 1
        self.rehash_contract()
        result = self.assert_decision("BLOCKED")
        self.assertEqual("PASS", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])
        self.report.pop("elapsed_seconds")
        self.assert_decision("BLOCKED")

    def test_late_quality_pass_remains_time_limit(self):
        self.contract["time_limit_minutes"] = 1
        self.rehash_contract()
        self.report["elapsed_seconds"] = 60
        self.assert_decision("PASS", 0)
        self.report["elapsed_seconds"] = 60.01
        result = self.assert_decision("TIME_LIMIT")
        self.assertEqual("PASS", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])

    def test_recorded_time_limit_preserves_underlying_quality_failure(self):
        self.contract["time_limit_minutes"] = 1
        self.rehash_contract()
        self.report["elapsed_seconds"] = 90
        self.report["critics"][0]["criteria"][0]["points"] = 0
        result = self.assert_decision("TIME_LIMIT")
        self.assertEqual("REVISE", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])

    def test_malformed_elapsed_and_budget_values_fail_closed(self):
        original = copy.deepcopy(self.contract)
        for value in (-1, True, "60", 10 ** 400):
            self.report["elapsed_seconds"] = value
            self.assert_decision("INVALID", 2)
        self.report["elapsed_seconds"] = None
        for value in (0, -1, True, "1", 10 ** 400):
            self.contract = copy.deepcopy(original)
            self.contract["time_limit_minutes"] = value
            self.rehash_contract()
            self.assert_decision("INVALID", 2)

    def test_cost_cap_requires_matching_metered_cost(self):
        self.contract["cost_limit"] = {"amount": 2, "currency": "USD"}
        self.rehash_contract()
        for cost in (None, {"amount": None, "currency": "USD", "measurement": "unknown"},
                     {"amount": 1, "currency": "USD", "measurement": "estimated"},
                     {"amount": 1, "currency": "EUR", "measurement": "metered"}):
            self.report["cost"] = cost
            result = self.assert_decision("BLOCKED")
            self.assertFalse(result["can_build_next"])
            self.assertEqual("PASS", result["underlying_decision"])

    def test_recorded_cost_overrun_cannot_become_quality_pass(self):
        self.contract["cost_limit"] = {"amount": 2, "currency": "USD"}
        self.rehash_contract()
        self.report["cost"] = {"amount": 2, "currency": "USD", "measurement": "metered"}
        self.assert_decision("PASS", 0)
        self.report["cost"]["amount"] = 2.01
        result = self.assert_decision("COST_LIMIT")
        self.assertEqual("PASS", result["underlying_decision"])
        self.assertFalse(result["can_build_next"])
        self.assertTrue(any("not pre-call spend enforcement" in reason for reason in result["reasons"]))

    def test_time_and_cost_overruns_are_both_reported(self):
        self.contract.update({"time_limit_minutes": 1,
                              "cost_limit": {"amount": 2, "currency": "USD"}})
        self.rehash_contract()
        self.report.update({"elapsed_seconds": 61,
                            "cost": {"amount": 3, "currency": "USD", "measurement": "metered"}})
        result = self.assert_decision("TIME_LIMIT")
        self.assertTrue(any("cost_limit" in reason for reason in result["reasons"]))
        self.assertTrue(any("time_limit_minutes" in reason for reason in result["reasons"]))

    def test_malformed_cost_data_and_contracts_fail_closed(self):
        original = copy.deepcopy(self.contract)
        for value in ({}, {"amount": -1, "currency": "USD"},
                      {"amount": True, "currency": "USD"}, {"amount": 1, "currency": "usd"}):
            self.contract = copy.deepcopy(original)
            self.contract["cost_limit"] = value
            self.rehash_contract()
            self.assert_decision("INVALID", 2)
        self.contract = original
        self.rehash_contract()
        for value in ([], {}, {"amount": True, "currency": "USD", "measurement": "metered"},
                      {"amount": 1, "currency": "USD", "measurement": "claimed"}):
            self.report["cost"] = value
            self.assert_decision("INVALID", 2)

    def test_generated_v2_report_is_explicitly_unreviewed(self):
        self.report = gate.new_report(self.contract, self.report["snapshot"], 1)
        self.assertEqual(2, self.report["schema_version"])
        self.assertEqual([{"id": "primary-view", "evidence": []}], self.report["coverage"])
        self.assertIsNone(self.report["elapsed_seconds"])
        self.assertIsNone(self.report["cost"])
        self.assert_decision("BLOCKED")


if __name__ == "__main__":
    unittest.main()
