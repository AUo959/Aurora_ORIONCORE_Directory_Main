"""A coordination receipt can route work but cannot support a decision."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from tools import l1_pat_deliberation as pat
from tools import l1_pat_filing_watch as filing


def events(result, name):
    return [row for row in result["ledger"] if row["event"] == name]


class FilingWatchTests(unittest.TestCase):
    def test_pending_receipt_is_case_scoped_and_has_no_evidence(self):
        views = {}

        def observe(view):
            views[view["tick"], view["actor"]] = deepcopy(view)
            return filing.fixture_actor(view)

        result = filing.run_watch(observe, case="t1", finding_delay=8)
        self.assertEqual(result["outcome"], "handoff_open")
        command = views[1, "shepard"]
        self.assertEqual(command["coordination"], [{
            "id": "notice:t1:finding", "case": "t1",
            "author": "tanaka", "kind": "finding", "state": "pending",
        }])
        self.assertEqual(set(command["evidence"]), {"old_patch"})
        self.assertEqual([row["kind"] for row in command["inbox"]], ["proposal"])
        for (tick, role), view in views.items():
            if role != "shepard" or tick == 0:
                self.assertEqual(view["coordination"], [])
        handoff, = events(result, "coordination_handoff")
        self.assertEqual(handoff["owner"], "tanaka")
        self.assertEqual(handoff["task"], "request_delivery")
        self.assertEqual(handoff["coordination_refs"], ["notice:t1:finding"])

    def test_pending_view_is_identical_for_opposite_hidden_findings(self):
        def pending(evidence):
            snapshots = []

            def observe(view):
                if view["actor"] == "shepard":
                    snapshots.append(deepcopy(view))
                return filing.fixture_actor(view)

            filing.run_watch(observe, evidence=evidence, finding_delay=8)
            return snapshots

        evidence = deepcopy(pat.EVIDENCE)
        gap = deepcopy(evidence)
        gap["current_wiring"]["fact"] = {"required_inputs": ["push", "schedule", "manual"]}
        self.assertEqual(pending(evidence), pending(gap))

    def test_delivery_creates_warrant_and_supports_both_fixture_controls(self):
        evidence = deepcopy(pat.EVIDENCE)
        for required, expected in (
            (["push"], "recommend_superseded"),
            (["push", "manual"], "recommend_continue_patch"),
        ):
            with self.subTest(required=required):
                evidence["current_wiring"]["fact"] = {"required_inputs": required}
                evidence["selector_replay"]["fact"] = {"observed_inputs": ["push"]}
                result = filing.run_watch(filing.fixture_actor, evidence=evidence, finding_delay=1)
                self.assertEqual(result["outcome"], expected)
                self.assertEqual([row["state"] for row in events(result, "filing_status")],
                                 ["pending", "delivered"])
                self.assertEqual(events(result, "disposition")[0]["citations"],
                                 ["pat-oppy-1", "pat-tanaka-1"])
                self.assertFalse(events(result, "coordination_handoff"))

    def test_failed_transport_keeps_finding_out_of_the_inbox(self):
        result = filing.run_watch(filing.fixture_actor, fail_delivery=True)
        self.assertEqual(result["outcome"], "handoff_open")
        self.assertFalse(result["pending"])
        self.assertEqual([row["state"] for row in events(result, "filing_status")],
                         ["pending", "failed"])
        self.assertEqual(events(result, "coordination_handoff")[0]["task"], "reconcile_delivery")
        self.assertNotIn("pat-tanaka-1", [row["id"] for row in events(result, "delivered")])

    def test_expiry_including_boundary_tie_is_not_delivery(self):
        for delay in (0, 3):
            with self.subTest(delay=delay):
                result = filing.run_watch(filing.fixture_actor, ttl=1, finding_delay=delay)
                self.assertEqual(result["outcome"], "handoff_open")
                self.assertFalse(result["pending"])
                self.assertEqual([row["state"] for row in events(result, "filing_status")],
                                 ["pending", "expired"])
                self.assertEqual(events(result, "coordination_handoff")[0]["task"],
                                 "reconcile_expired_finding")
                self.assertNotIn("pat-tanaka-1", [row["id"] for row in events(result, "delivered")])

    def test_missing_finding_does_not_create_a_receipt(self):
        evidence = deepcopy(pat.EVIDENCE)
        del evidence["selector_replay"]
        result = filing.run_watch(filing.fixture_actor, evidence=evidence)
        self.assertEqual(result["outcome"], "handoff_open")
        self.assertFalse(events(result, "filing_status"))
        self.assertFalse(events(result, "coordination_handoff"))

    def test_notice_and_unreceived_finding_cannot_be_used_as_warrants(self):
        for reference in ("notice:archive:finding", "pat-tanaka-1"):
            def attempt(view):
                if view["actor"] == "shepard" and view["tick"] == 2:
                    return [{
                        "type": "disposition", "value": "recommend_superseded",
                        "citations": ["pat-oppy-1", reference],
                    }]
                return filing.fixture_actor(view)

            with self.subTest(reference=reference), self.assertRaisesRegex(ValueError, "unsupported"):
                filing.run_watch(attempt, finding_delay=8)

    def test_rejects_wrong_case_receipt_or_stale_handoff_task(self):
        for ref, task in (("notice:other:finding", "reconcile_delivery"),
                          ("notice:archive:finding", "request_delivery")):
            def attempt(view):
                if view["actor"] == "shepard" and view["tick"] == 4:
                    return [{
                        "type": "handoff", "task": task, "owner": "tanaka",
                        "coordination_refs": [ref],
                    }]
                return filing.fixture_actor(view)

            with self.subTest(ref=ref, task=task), self.assertRaisesRegex(ValueError, "invalid coordination"):
                filing.run_watch(attempt, fail_delivery=True)

    def test_finding_recipient_is_only_role_allowed_to_request_delivery(self):
        def attempt(view):
            if view["actor"] == "liora" and view["tick"] == 4:
                return [{
                    "type": "handoff", "task": "request_delivery", "owner": "tanaka",
                    "coordination_refs": ["notice:archive:finding"],
                }]
            return filing.fixture_actor(view)

        with self.assertRaisesRegex(ValueError, "requires one current coordination receipt"):
            filing.run_watch(attempt, finding_delay=8)

    def test_cannot_end_watch_early_using_pending_receipt(self):
        def attempt(view):
            if view["actor"] == "shepard" and view["tick"] == 1:
                return [{
                    "type": "handoff", "task": "request_delivery", "owner": "tanaka",
                    "coordination_refs": ["notice:archive:finding"],
                }]
            return filing.fixture_actor(view)

        with self.assertRaisesRegex(ValueError, "at cutoff"):
            filing.run_watch(attempt, finding_delay=8)

    def test_finding_must_arrive_before_relief(self):
        timely = filing.run_watch(filing.fixture_actor, relief=5, finding_delay=2)
        late = filing.run_watch(filing.fixture_actor, relief=5, finding_delay=3)
        self.assertEqual(timely["outcome"], "recommend_superseded")
        self.assertEqual(events(timely, "disposition")[0]["tick"], 4)
        self.assertEqual(late["outcome"], "handoff_open")
        self.assertEqual(late["pending"][0]["deliver_at"], 5)
        self.assertEqual(late["ledger"][-1], {
            "event": "watch_relief", "tick": 5, "outcome": "handoff_open",
        })
        self.assertEqual(late["ledger"][-2]["event"], "coordination_handoff")

    def test_cli_reports_all_four_delivery_states(self):
        script = Path(__file__).resolve().parents[1] / "tools/l1_pat_filing_watch.py"
        for args, state in (([], "delivered"), (["--finding-delay", "8"], "pending"),
                            (["--fail-delivery"], "failed"), (["--ttl", "1"], "expired")):
            with self.subTest(state=state):
                output = subprocess.check_output([sys.executable, str(script), *args], text=True)
                self.assertEqual(events(json.loads(output), "filing_status")[-1]["state"], state)
