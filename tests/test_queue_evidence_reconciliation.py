import copy
import unittest
from datetime import datetime, timedelta, timezone

from tools.queue_evidence_reconciliation import reconcile

NOW = datetime(2026, 12, 10, 23, tzinfo=timezone.utc)
PR = "https://github.com/AUo959/root/pull/7"
ISSUE = "https://github.com/AUo959/root/issues/8"


def state(*tasks):
    return {"schema_version": 3, "last_updated": NOW.isoformat(),
            "active_task": None, "task_queue": list(tasks)}


def task(identity="a", refs=(PR,), **kw):
    return {"id": identity, "status": "ready", "evidence_refs": list(refs), **kw}


def snapshot(*entries):
    return {"schema_version": 1, "observations": [
        {"url": url, "state": value, "observed_at": when.isoformat()}
        for url, value, when in entries]}


class ReconciliationTests(unittest.TestCase):
    def test_merged_never_closes_queue(self):
        original = state(task())
        before = copy.deepcopy(original)
        result = reconcile(original, snapshot((PR, "pr_merged", NOW)), NOW)
        self.assertEqual(result["items"][0]["recommendation"], "review_landed_scope_against_acceptance")
        self.assertEqual(original, before)

    def test_draft_takes_priority_over_landed(self):
        result = reconcile(state(task(refs=(PR, ISSUE, PR.replace("/7", "/9")))),
                           snapshot((PR, "pr_merged", NOW), (ISSUE, "issue_closed", NOW),
                                    (PR.replace("/7", "/9"), "pr_draft", NOW)), NOW)
        self.assertEqual(result["items"][0]["recommendation"], "inspect_existing_pr_before_work")

    def test_missing_stale_and_future(self):
        for observed in (snapshot(), snapshot((PR, "pr_merged", NOW - timedelta(minutes=31))),
                         snapshot((PR, "pr_merged", NOW + timedelta(seconds=1)))):
            result = reconcile(state(task()), observed, NOW)
            self.assertEqual(result["items"][0]["recommendation"], "refresh_missing_or_stale_evidence")

    def test_gate_and_inflight(self):
        s = state(task("a", approval_required=True), task("b"))
        s["active_task"] = task("c")
        result = reconcile(s, snapshot((PR, "pr_merged", NOW)), NOW, {"b"})
        self.assertEqual([x["recommendation"] for x in result["items"]],
                         ["preserve_existing_gate_or_state", "protected_in_flight", "protected_in_flight"])

    def test_closed_issue_not_completion(self):
        result = reconcile(state(task(refs=(ISSUE,))), snapshot((ISSUE, "issue_closed", NOW)), NOW)
        self.assertEqual(result["items"][0]["recommendation"], "review_closed_reference_not_completion")

    def test_no_bare_number_or_title_inference(self):
        result = reconcile(state(task(refs=("root #7",), pr_number=7)),
                           snapshot((PR, "pr_merged", NOW)), NOW)
        self.assertEqual(result["items"][0]["recommendation"], "no_explicit_github_reference")

    def test_duplicate_and_wrong_type_fail(self):
        for invalid in (snapshot((PR, "issue_closed", NOW)),
                        snapshot((PR, "pr_open", NOW), (PR, "pr_merged", NOW))):
            with self.assertRaises(ValueError):
                reconcile(state(task()), invalid, NOW)


if __name__ == "__main__":
    unittest.main()
