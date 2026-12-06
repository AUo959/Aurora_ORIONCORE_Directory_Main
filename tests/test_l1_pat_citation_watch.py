"""Regression tests for the isolated PAT citation experiment."""

import unittest

from tools import l1_pat_citation_watch as trial


def run_case(mode, case, *, inject=False, inspect=lambda view: None):
    evidence, delay = trial.case_inputs(case)

    def invoke(view):
        inspect(view)
        if view["actor"] == "shepard":
            return trial.fixture_command(view, inject_invalid=inject)
        return trial.pat.fixture_actor(view)

    return trial.run_watch(invoke, mode=mode, evidence=evidence, challenge_delay=delay)


class CitationWatchTests(unittest.TestCase):
    def test_guided_shows_only_delivered_warrants(self):
        views = {}
        run_case("guided", "complete", inspect=lambda v: views.update({(v["actor"], v["tick"]): v}))
        self.assertNotIn("eligible_pat_ids", views["tanaka", 1])
        self.assertEqual(views["shepard", 0]["eligible_pat_ids"], {"finding": [], "proposal": []})
        self.assertEqual(views["shepard", 1]["eligible_pat_ids"], {
            "finding": [], "proposal": ["pat-oppy-1"],
        })
        self.assertEqual(views["shepard", 2]["eligible_pat_ids"], {
            "finding": ["pat-tanaka-1"], "proposal": ["pat-oppy-1"],
        })

    def test_retry_once_preserves_first_rejection(self):
        for mode in trial.MODES:
            repaired = []
            trace = run_case(mode, "complete", inject=True, inspect=lambda v: (
                repaired.append(v["repair"]) if "repair" in v else None
            ))
            self.assertEqual(len(repaired), 1)
            self.assertEqual("eligible_pat_ids" in repaired[0], mode == "guided")
            self.assertEqual(trace["outcome"], "recommend_continue_patch")
            rejection, verdict = trace["ledger"][-2:]
            self.assertEqual((rejection["event"], rejection["attempt"]), ("command_rejected", 1))
            self.assertIn("current_wiring", rejection["citations"])
            self.assertEqual(verdict["citations"], ["pat-oppy-1", "pat-tanaka-1"])

    def test_failed_retry_is_a_named_handoff_without_further_attempts(self):
        def invoke(view):
            if view["actor"] == "shepard" and view["tick"] == 2:
                return [{"type": "disposition", "value": "recommend_continue_patch",
                         "citations": ["not-delivered"]}]
            return [] if view["actor"] == "shepard" else trial.pat.fixture_actor(view)

        trace = trial.run_watch(invoke, mode="guided")
        self.assertEqual(trace["outcome"], "handoff_open")
        self.assertEqual([row["attempt"] for row in trace["ledger"]
                          if row["event"] == "command_rejected"], [1, 2])
        self.assertEqual(trace["ledger"][-1]["owner"], "shepard")

    def test_delayed_or_conflicting_evidence_has_a_named_owner(self):
        for mode in trial.MODES:
            for case, owner in (("late", "tanaka"), ("conflict", "liora")):
                with self.subTest(mode=mode, case=case):
                    trace = run_case(mode, case)
                    self.assertEqual(trace["outcome"], "handoff_open")
                    self.assertEqual(trace["ledger"][-1]["owner"], owner)
                    findings = [row for row in trace["ledger"]
                                if row["event"] == "sent" and row["kind"] == "finding"]
                    self.assertEqual(len(findings), int(case == "conflict"))

    def test_evidence_judgment_is_not_a_citation_check(self):
        def invoke(view):
            actions = trial.fixture_command(view, inject_invalid=False) if (
                view["actor"] == "shepard") else trial.pat.fixture_actor(view)
            if actions and actions[0]["type"] == "handoff":
                actions = [{"type": "disposition", "value": "recommend_continue_patch",
                            "citations": actions[0]["citations"]}]
            return actions

        evidence, delay = trial.case_inputs("conflict")
        trace = trial.run_watch(invoke, mode="guided", evidence=evidence, challenge_delay=delay)
        self.assertEqual(trace["outcome"], "recommend_continue_patch")


if __name__ == "__main__":
    unittest.main()
