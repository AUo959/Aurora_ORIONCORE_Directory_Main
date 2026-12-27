import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tools.orion_frontier_watch import load_journal, main, project


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/orion_frontier_watch.jsonl"
CASE = "gh-cloudbank-1361"
OTHER = "gh-cloudbank-1526"
EARLY = "2026-12-08T12:10:00Z"


def run_cli(argv):
    output = io.StringIO()
    with redirect_stdout(output):
        status = main(argv)
    if status != 0:
        raise AssertionError(f"orion_frontier_watch exited {status}")
    return output.getvalue()


def item(key, required=False):
    return {
        "id": key, "repo": "CloudBank", "status": "ready",
        "approval_required": required, "assigned_to": "either", "next_action": "Review",
    }


class TestFrontierWatch(unittest.TestCase):
    def setUp(self):
        self.queue = {"task_queue": [item(CASE, True), item(OTHER)]}
        self.log = load_journal(FIXTURE)

    def view(self, role, cutoff=None, case=CASE):
        return project(self.queue, self.log, role, cutoff, [case])["cases"][0]

    def test_started_case_stays_visible_as_the_active_task(self):
        for status in ("active", "suspended"):
            queue = {"active_task": dict(item(CASE, True), status=status), "task_queue": [item(OTHER)]}
            cases = {view["case"]: view for view in project(queue, self.log, "records")["cases"]}
            self.assertEqual(cases[CASE]["queue"]["status"], status)
            self.assertTrue(cases[CASE]["observations"])
            self.assertEqual({v["case"] for v in project(queue, [], "command")["cases"]}, {CASE, OTHER})

    def test_filing_is_not_delivery_and_delivery_is_not_retroactive(self):
        self.assertEqual(self.view("command", EARLY)["observations"], [])
        self.assertEqual(len(self.view("engineering", EARLY)["observations"]), 1)
        self.assertEqual(len(self.view("records", EARLY)["observations"]), 2)
        command = self.view("command")["observations"]
        self.assertEqual(next(x for x in command if x["id"] == "watch-e1")["available_at"],
                         "2026-12-08T12:20:00Z")
        self.assertEqual(self.view("command", EARLY)["observations"], [])

    def test_voluntary_stillness_is_case_scoped_and_never_expires_into_action(self):
        self.assertIsNotNone(self.view("command", "2026-12-10T12:10:00Z")["stillness"])
        self.assertIsNone(self.view("command", EARLY, OTHER)["stillness"])
        self.assertEqual(self.view("command", EARLY, OTHER)["observations"][0]["id"], "watch-e2")
        self.assertTrue(self.view("engineering")["queue"]["approval_required"])

    def test_revision_change_is_role_scoped_and_retains_older_receipts(self):
        self.log.append(dict(self.log[0], id="rev2", at="2026-12-08T12:22:00Z",
                             revision="a"*40))
        old = next(x for x in self.view("command")["observations"] if x["id"] == "watch-e1")
        self.assertTrue(old["matches_visible_revision"])
        self.log.append(dict(self.log[-1], kind="deliver", id="drev2", evidence="rev2", to="command"))
        self.log[-1].pop("revision")
        self.log[-1].pop("ref")
        old = next(x for x in self.view("command")["observations"] if x["id"] == "watch-e1")
        self.assertFalse(old["matches_visible_revision"])

    def test_handoff_review_cannot_resume_itself(self):
        bad = dict(case=CASE, by="records", platform="codex", kind="resume",
                   id="resume1", at="2026-12-08T12:22:00Z", note="Not a Command decision")
        self.log.append(bad)
        with self.assertRaisesRegex(ValueError, "requires Command"):
            self.view("records")
        self.log[-1] = dict(bad, by="command", platform="operator", note="Resume review only")
        self.assertIsNone(self.view("records")["stillness"])
        self.assertTrue(self.view("records")["queue"]["approval_required"])

    def test_foreign_delivery_and_duplicate_ids_fail_closed(self):
        self.log[-1]["case"] = OTHER
        with self.assertRaisesRegex(ValueError, "prior case observation"):
            self.view("command")
        self.log[-1]["id"] = self.log[0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate event"):
            self.view("command")

    def test_repeat_projection_does_not_edit_the_queue_or_journal(self):
        before = copy.deepcopy((self.queue, self.log))
        self.assertEqual(self.view("command"), self.view("command"))
        self.assertEqual(before, (self.queue, self.log))

    def test_cli_projects_without_rewriting_inputs(self):
        with tempfile.TemporaryDirectory() as scratch:
            queue = Path(scratch) / "queue.json"
            queue.write_text(json.dumps(self.queue))
            original = queue.read_bytes(), FIXTURE.read_bytes()
            argv = ["--queue", str(queue), "--journal", str(FIXTURE), "--role", "command", "--case", CASE]
            early = json.loads(run_cli([*argv, "--through", EARLY]))
            later = json.loads(run_cli(argv))
            self.assertEqual(early["cases"][0]["observations"], [])
            self.assertEqual(len(later["cases"][0]["observations"]), 2)
            self.assertEqual(original, (queue.read_bytes(), FIXTURE.read_bytes()))


if __name__ == "__main__":
    unittest.main()
