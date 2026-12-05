"""Institutional communication should cause the disposition, not decorate it."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


RUNNER = Path(__file__).resolve().parents[1] / "tools" / "l1_pat_deliberation.py"
SPEC = importlib.util.spec_from_file_location("l1_pat_deliberation", RUNNER)
assert SPEC is not None and SPEC.loader is not None
pat = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pat)


class PatDeliberationTests(unittest.TestCase):
    def test_actor_observes_only_owned_and_delivered_evidence(self):
        views = {}

        def inspect(view):
            views[view["tick"], view["actor"]] = view
            return pat.fixture_actor(view)

        result = pat.run_watch(inspect)
        self.assertEqual(result["outcome"], "recommend_superseded")
        self.assertEqual(set(views[0, "liora"]["evidence"]), {"current_wiring"})
        self.assertEqual(set(views[0, "tanaka"]["evidence"]), {"selector_replay"})
        self.assertEqual(set(views[1, "tanaka"]["evidence"]), {"current_wiring", "selector_replay"})
        self.assertEqual(set(views[1, "shepard"]["evidence"]), {"old_patch"})
        self.assertNotIn("deliver_at", views[1, "liora"]["outbox"][0])
        records = {row["id"]: row for row in result["ledger"] if row["event"] == "sent"}
        self.assertEqual(records["pat-tanaka-1"]["reply_to"], "pat-liora-1")

    def test_delay_changes_handoff_with_same_initial_evidence(self):
        compare = [pat.run_watch(pat.fixture_actor, challenge_delay=i) for i in (0, 3)]
        normal, delayed = compare
        self.assertEqual(normal["outcome"], "recommend_superseded")
        self.assertEqual(delayed["outcome"], "handoff_open")
        self.assertNotIn("pat-tanaka-1", {row.get("id") for row in delayed["ledger"]})
        self.assertEqual([row["id"] for row in delayed["pending"]], ["pat-liora-1"])

    def test_actor_choices_do_not_reveal_case_outcome(self):
        expected = {
            "oppy": {"patch_available"},
            "liora": {"verify_coverage"},
            "tanaka": {"coverage_matches", "coverage_gap"},
            "shepard": {"recommend_superseded", "recommend_continue_patch"},
        }
        for role, choices in expected.items():
            action, = pat.authorities(role)
            self.assertEqual(set(action.get("claims", action.get("values"))), choices)

    def test_cli_blind_pair_changes_evidence_and_delay_only(self):
        evidence = {
            "old_patch": {"owner": "oppy", "fact": "Patch covers push and schedule."},
            "selector_replay": {"owner": "tanaka", "fact": {"observed_inputs": ["push"]}},
            "current_wiring": {"owner": "liora", "fact": {}},
        }
        with TemporaryDirectory() as scratch:
            case = Path(scratch) / "evidence.json"
            for required, expected in (
                (["push"], "recommend_superseded"),
                (["push", "schedule"], "recommend_continue_patch"),
            ):
                evidence["current_wiring"]["fact"]["required_inputs"] = required
                case.write_text(json.dumps(evidence), encoding="utf-8")
                for delay, goal in ((0, expected), (3, "handoff_open")):
                    with self.subTest(required=required, delay=delay):
                        result = subprocess.run(
                            [sys.executable, str(RUNNER), "--evidence-file", str(case),
                             "--challenge-delay", str(delay)],
                            capture_output=True, text=True, check=True,
                        )
                        trace = json.loads(result.stdout)
                        self.assertEqual(trace["outcome"], goal)
                        if delay:
                            self.assertEqual([row["id"] for row in trace["pending"]], ["pat-liora-1"])
                        else:
                            self.assertEqual(trace["ledger"][-1]["citations"], [
                                "pat-oppy-1", "pat-tanaka-1",
                            ])

    def test_finding_must_reply_to_a_delivered_challenge(self):
        def invalid(view):
            actions = pat.fixture_actor(view)
            if view["actor"] == "tanaka" and actions:
                actions[0]["reply_to"] = None
            return actions

        with self.assertRaisesRegex(ValueError, "finding must reference a delivered challenge"):
            pat.run_watch(invalid)

    def test_missing_independent_replay_keeps_handoff_open(self):
        evidence = {k: v for k, v in pat.EVIDENCE.items() if k != "selector_replay"}
        result = pat.run_watch(pat.fixture_actor, evidence=evidence)
        self.assertEqual(result["outcome"], "handoff_open")
        self.assertTrue(any(
            row["event"] == "delivered" and row["id"] == "pat-liora-1"
            for row in result["ledger"]
        ))

    def test_no_reference_to_undelivered_reply(self):
        def invalid(view):
            actions = pat.fixture_actor(view)
            if view["actor"] == "tanaka" and actions:
                actions[0]["reply_to"] = "pat-oppy-1"
            return actions

        with self.assertRaisesRegex(ValueError, "does not match a delivered message"):
            pat.run_watch(invalid)

    def test_no_evidence_from_another_actor_before_delivery(self):
        def invalid(view):
            if view["actor"] == "tanaka" and view["tick"] == 0:
                return [{
                    "type": "send", "kind": "finding", "to": "shepard", "claim": "coverage_matches",
                    "evidence": ["current_wiring", "selector_replay"], "reply_to": "pat-liora-1",
                }]
            return pat.fixture_actor(view)

        with self.assertRaisesRegex(ValueError, "unavailable or invalid evidence"):
            pat.run_watch(invalid)

    def test_command_cannot_close_before_receiving_warrants(self):
        def invalid(view):
            if view["actor"] == "shepard":
                return [{
                    "type": "disposition", "value": "recommend_superseded",
                    "citations": ["pat-oppy-1", "pat-tanaka-1"],
                }]
            return pat.fixture_actor(view)

        with self.assertRaisesRegex(ValueError, "unsupported disposition"):
            pat.run_watch(invalid)

    def test_view_mutation_does_not_change_broker_record(self):
        def modify(view):
            actions = pat.fixture_actor(view)
            for msg in view["inbox"]:
                msg["id"] = "fake"
            return actions

        result = pat.run_watch(modify)
        self.assertEqual(result, pat.run_watch(pat.fixture_actor))

    def test_cli_runs_external_actor_processes_and_matches_fixture(self):
        result = subprocess.run(
            [sys.executable, str(RUNNER)], capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(result.stdout), pat.run_watch(pat.fixture_actor))


if __name__ == "__main__":
    unittest.main()
