# Copyright (c) 2026 Jeferson Propheta. SPDX-License-Identifier: MIT
"""Regression checks for portable evidence roots and independent critic packets."""
import json
import tempfile
import unittest
from pathlib import Path

import gate
import test_command_gate as fixtures


class RootTests(unittest.TestCase):
    def test_snapshot_under_directory_alias_preserves_containment(self):
        with tempfile.TemporaryDirectory() as tmp:
            top = Path(tmp).resolve()
            root, alias = top / "root", top / "alias"
            root.mkdir()
            (root / "ok").write_text("approved")
            (top / "other").write_text("unrelated")
            try:
                alias.symlink_to(root, target_is_directory=True)
                (root / "outside").symlink_to(top / "other")
            except (OSError, NotImplementedError):
                self.skipTest("directory aliases unavailable")
            self.assertEqual(gate.snapshot(alias, ["ok"]), gate.snapshot(root, ["ok"]))
            with self.assertRaises(gate.Invalid):
                gate.snapshot(alias, ["outside"])


class PacketTests(unittest.TestCase):
    run_cli = fixtures.CommandGateTests.run_cli
    assert_decision = fixtures.CommandGateTests.assert_decision
    rehash_contract = fixtures.CommandGateTests.rehash_contract
    capture = fixtures.CommandGateTests.capture
    refresh = fixtures.CommandGateTests.refresh

    def setUp(self):
        fixtures.CommandGateTests.setUp(self)
        self.contract.update(bind_reviews=True, working_language="pt-BR",
                             failure_examples=["A troca preserva a contagem."])
        self.contract["brief"]["locale"] = "es"
        self.assertEqual(self.capture()[0], 0)

    def packet(self, role):
        snap = self.root / "snapshot.json"
        snap.write_text(json.dumps(self.report["snapshot"]))
        evidence = self.root / "evidence.json"
        evidence.write_text(json.dumps(self.report["evidence"]))
        return self.run_cli(["critic-packet", "--evidence", str(evidence), "--contract", str(self.root / "contract.json"),
                             "--snapshot", str(snap), "--round", "1", "--role", role])

    def test_scope_and_language_one_role_only(self):
        code, packet = self.packet("language")
        self.assertEqual(code, 0)
        self.assertEqual(packet["working_language"], "pt-BR")
        self.assertEqual(packet["brief"]["locale"], "es")
        self.assertEqual(packet["observations"], self.contract["criterion_observations"]["language"])
        self.assertEqual(packet["failure_examples"], self.contract["failure_examples"])
        self.assertNotIn("threshold", packet)
        self.assertNotIn("critics", packet)
        self.assertNotIn("command_checks", packet)
        form = packet["response"]
        self.assertEqual(form["role"], "language")
        self.assertEqual(form["contract_hash"], gate.digest(self.contract))
        self.assertEqual(form["snapshot_id"], self.report["snapshot"]["id"])
        self.assertEqual(form["round"], 1)
        self.assertEqual(form["evidence_hash"], gate.digest(self.report["evidence"]))
        self.assertTrue(all(item["points"] is None for item in form["criteria"]))

    def bind(self):
        for critic in self.report["critics"]:
            response = self.packet(critic["role"])[1]["response"]
            response["criteria"] = critic["criteria"]
            critic.update(response)

    def test_unchanged_artifact_wrong_assignment_is_never_accepted(self):
        self.bind()
        self.assert_decision("PASS", 0)
        self.contract["brief"]["locale"] = "fr"
        self.rehash_contract()
        self.assert_decision("INVALID", 2)

    def test_missing_binding_and_wrong_round(self):
        self.assert_decision("INVALID", 2)
        self.bind()
        for wrong in (True, 1.0, 2, None):
            with self.subTest(wrong=wrong):
                self.report["critics"][2]["round"] = wrong
                self.assert_decision("INVALID", 2)

    def test_packet_rejects_unbound_or_incomplete_inputs(self):
        for flag in (False, None, 1, "yes"):
            self.contract["bind_reviews"] = flag
            self.assertEqual(self.packet("content")[0], 2)
        self.contract["bind_reviews"] = True
        self.report["snapshot"] = gate.snapshot(self.root, ["test.log"])
        code, result = self.packet("content")
        self.assertEqual(code, 2)
        self.assertIn("artifact.txt", result["errors"][0])

    def test_binding_does_not_override_existing_checks(self):
        self.bind()
        review = self.report["critics"][0]
        review["criteria"][0]["points"] = 10
        self.assert_decision("INVALID", 2)
        review["criteria"][0]["points"] = 2
        (self.root / "artifact.txt").write_text("A different candidate.")
        self.assert_decision("BLOCKED")

    def test_old_schema_cannot_request_bound_reviews(self):
        self.contract["schema_version"] = 2
        with self.assertRaisesRegex(gate.Invalid, "bind_reviews"):
            gate.validate_contract(self.contract)

    def test_scored_placeholder_is_not_a_review(self):
        self.bind()
        criterion = self.report["critics"][0]["criteria"][0]
        criterion["reason"] = "Not reviewed yet."
        self.assert_decision("INVALID", 2)
        criterion["points"] = None
        self.assert_decision("BLOCKED")
        criterion.update(points=2, reason="The button opens the expected project.")
        self.assert_decision("PASS", 0)

    def test_evidence_ids_cannot_be_reassigned_between_files(self):
        entries = self.report["evidence"]
        entries["first"] = {"kind": "source", "path": "artifact.txt"}
        entries["second"] = {"kind": "source", "path": "verify_artifact.py"}
        self.bind()
        self.report["critics"][1]["criteria"][0]["evidence"] = ["first"]
        self.assert_decision("PASS", 0)
        entries["first"], entries["second"] = entries["second"], entries["first"]
        self.assert_decision("INVALID", 2)

    def test_missing_evidence_binding_and_untracked_source(self):
        self.bind()
        del self.report["critics"][0]["evidence_hash"]
        self.assert_decision("INVALID", 2)
        self.report["evidence"]["extra"] = {"kind": "source", "path": "untracked.txt"}
        self.assertEqual(self.packet("design")[0], 2)
