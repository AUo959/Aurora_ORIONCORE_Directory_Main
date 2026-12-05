"""Institutional communication should cause the disposition, not decorate it."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import l1_pat_deliberation as pat


def run_cli(*args):
    with redirect_stdout(StringIO()) as stdout:
        pat.main(list(args))
    return json.loads(stdout.getvalue())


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
                        trace = run_cli(
                            "--evidence-file", str(case), "--challenge-delay", str(delay),
                        )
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

    def test_cli_runs_registered_workers_and_matches_fixture(self):
        self.assertEqual(run_cli("--adapter", "fixture"), pat.run_watch(pat.fixture_actor))

    def test_cli_only_accepts_source_registered_adapters(self):
        with patch.object(pat, "adapter_process") as invoke, redirect_stderr(StringIO()):
            for args in (("--adapter", "unregistered"), ("--actor-command", "python")):
                with self.subTest(args=args), self.assertRaises(SystemExit) as exc:
                    pat.main(args)
                self.assertEqual(exc.exception.code, 2)
            invoke.assert_not_called()

    def test_rejects_unauthorized_pat_route(self):
        with self.assertRaisesRegex(ValueError, "route or claim not permitted"):
            pat.validate_route({"kind": "proposal", "to": "tanaka", "claim": "patch_available"}, "oppy")

    def test_rejects_duplicate_warrants(self):
        action = {"value": "recommend_superseded", "citations": ["pat-oppy-1", "pat-oppy-1"]}
        inbox = {"pat-oppy-1": {"kind": "proposal"}}
        with self.assertRaisesRegex(ValueError, "unsupported disposition"):
            pat.validate_disposition(action, "shepard", inbox)

    def test_broker_does_not_override_authorized_actor_judgment(self):
        def disagree(view):
            actions = pat.fixture_actor(view)
            if view["actor"] == "shepard" and actions:
                actions[0]["value"] = "recommend_continue_patch"
            return actions

        self.assertEqual(pat.run_watch(disagree)["outcome"], "recommend_continue_patch")


if __name__ == "__main__":
    unittest.main()
