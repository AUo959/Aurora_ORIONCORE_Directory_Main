"""Every GUMAS study leaves a run record that Aurora can read."""
import contextlib
import hashlib
import io
import json
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
STUDIES = sorted({path.parent for path in (ROOT / "reports/analysis").glob("gumas_*/battles*.jsonl")})
SCHEMA = json.loads((ROOT / "catalog/schemas/gumas_run_record.schema.json").read_text(encoding="utf-8"))
REPOSITORY = "AUo959/Aurora_ORIONCORE_Directory_Main"
MAX_BYTES = 16_384
PUBLISHED = sorted((ROOT / "reports/analysis").glob("gumas_*/run_record.json"))
RUNNER = ROOT / "skills/gumas-simulation-engine/scripts/run_gumas_advanced.py"
sys.path.insert(0, str(ROOT / "tools"))

import gumas_memory_run  # noqa: E402
import gumas_run_record  # noqa: E402


class GumasRunRecordTests(unittest.TestCase):
    """Check each study folder that holds battles."""

    def records(self):
        """Yield each study folder with its record."""
        self.assertTrue(STUDIES)
        for folder in STUDIES:
            with self.subTest(study=folder.name):
                path = folder / "run_record.json"
                self.assertTrue(path.is_file(), "a study needs run_record.json, or Aurora never learns of it")
                self.assertLessEqual(path.stat().st_size, MAX_BYTES)
                yield folder, json.loads(path.read_text(encoding="utf-8"))

    def test_records_follow_the_contract(self):
        """Validate each record against the shared schema."""
        validator = Draft202012Validator(SCHEMA)
        for _, record in self.records():
            self.assertEqual([error.message for error in validator.iter_errors(record)], [])

    def test_run_ids_are_unique(self):
        """Keep two studies from replacing each other in Aurora's view."""
        names = [record["run_id"] for _, record in self.records()]
        self.assertEqual(len(names), len(set(names)))

    def test_evidence_is_the_committed_evidence(self):
        """Match every hash, so a changed result cannot keep an old record."""
        for folder, record in self.records():
            local = [item for item in record["evidence"] if item["repository"] == REPOSITORY]
            self.assertIn(f"reports/analysis/{folder.name}/battles.jsonl", [item["path"] for item in local])
            for item in local:
                content = (ROOT / item["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(content).hexdigest(), item["sha256"], item["path"])

    def test_battle_counts_match_the_data(self):
        """Compare the stated number of battles with the rows on file."""
        for folder, record in self.records():
            rows = (folder / "battles.jsonl").read_text(encoding="utf-8").splitlines()
            self.assertEqual(record["what_happened"]["measured"]["battles"], len(rows))


class StrategicRunRecordTests(unittest.TestCase):
    """Check the records that turn-based galaxy runs leave."""

    def assert_valid(self, record):
        """Validate one record against the shared schema."""
        self.assertEqual([error.message for error in Draft202012Validator(SCHEMA).iter_errors(record)], [])

    def run_galaxy(self, folder):
        """Run the engine's command and return the record it leaves."""
        output = Path(folder) / "state.json"
        command = [RUNNER.name, "--workspace", str(ROOT), "--turns", "6", "--seed", "7", "--output", str(output)]
        with mock.patch.object(sys, "argv", command), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(runpy.run_path(str(RUNNER))["main"](), 0)
        return json.loads((Path(folder) / "run_record.json").read_text(encoding="utf-8"))

    def test_every_published_record_is_valid_and_unique(self):
        """Hold every record Aurora will read to the contract."""
        records = [json.loads(path.read_text(encoding="utf-8")) for path in PUBLISHED]
        for record in records:
            with self.subTest(run=record["run_id"]):
                self.assert_valid(record)
                self.assertTrue(record["replay"]["clean"])
                for item in record["evidence"]:
                    if item["repository"] == REPOSITORY:
                        content = (ROOT / item["path"]).read_bytes()
                        self.assertEqual(hashlib.sha256(content).hexdigest(), item["sha256"], item["path"])
        self.assertEqual(len({record["run_id"] for record in records}), len(records))

    def test_a_finished_run_leaves_a_record_that_replays(self):
        """Give the same record when the same seed runs again."""
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            first, second = self.run_galaxy(one), self.run_galaxy(two)
        self.assert_valid(first)
        self.assertEqual(first["replay"]["expect"], second["replay"]["expect"])
        self.assertEqual(first["what_happened"]["measured"]["turns"], 6)

    def test_the_parts_add_up_to_the_change_in_stability(self):
        """Keep the account of what moved stability exact."""
        with tempfile.TemporaryDirectory() as folder:
            record = self.run_galaxy(folder)
        happened, parts = record["what_happened"]["measured"], record["what_decided_it"]["measured"]
        change = happened["stability_end"] - happened["stability_start"]
        self.assertAlmostEqual(sum(parts.values()), change, delta=0.0005)

    def test_the_memory_comparison_leaves_a_record(self):
        """Record both arms, and say one seed is one seed."""
        arms = [gumas_memory_run.run(7, 6, memory_on=on) for on in (False, True)]
        record = gumas_run_record.memory_record(*arms, ("a" * 40, True))
        self.assert_valid(record)
        self.assertEqual(record["what_decided_it"]["basis"], "paired_comparison")
        self.assertIn("One seed", record["limits"][0])

    def test_the_observatory_does_not_claim_a_cause_or_a_skipped_check(self):
        """Leave the cause open, and an unrun check unknown."""
        run = {"seed": 7, "sustained_civil_war_load": 1.5, "verdict": {"living_galaxy": False}}
        metrics = {"per_seed": [run], "turns": 240, "seeds": [7]}
        record = gumas_run_record.observatory_record(metrics, [], ("a" * 40, True), None)
        self.assert_valid(record)
        self.assertEqual(record["what_decided_it"]["basis"], "not_established")
        self.assertIsNone(record["checks_passed"])
        self.assertEqual(record["what_happened"]["measured"]["living_galaxies"], 0)

    def test_only_an_explicit_and_replayable_run_is_published(self):
        """Publish nothing by default, and refuse uncommitted code."""
        with tempfile.TemporaryDirectory() as folder:
            command = ["gumas_memory_run.py", "--turns", "2", "--out-json", str(Path(folder) / "result.json")]
            with mock.patch.object(sys, "argv", command), contextlib.redirect_stdout(io.StringIO()), \
                    mock.patch.object(gumas_run_record, "publish") as publish:
                gumas_memory_run.main()
            publish.assert_not_called()
            record = json.loads((Path(folder) / "run_record.json").read_text(encoding="utf-8"))
            for clean in (False, True):
                record["replay"]["clean"] = clean
                with contextlib.nullcontext() if clean else self.assertRaises(ValueError):
                    gumas_run_record.publish(record, Path(folder))
            published = list(Path(folder).glob("reports/analysis/gumas_*/run_record.json"))
            self.assertEqual(len(published), 1)
            replay = json.loads(published[0].read_text(encoding="utf-8"))["replay"]
            self.assertEqual(replay["commit"], gumas_run_record.SAME_COMMIT)  # a squash merge drops the run's commit

    def test_a_later_run_cannot_change_published_evidence(self):
        """Keep the published copy when the next run reuses the output folder."""
        with tempfile.TemporaryDirectory() as folder:
            table = Path(folder) / "per_turn.csv"
            table.write_bytes(b"first\n")
            record = gumas_run_record.memory_record(
                *[gumas_memory_run.run(7, 2, memory_on=on) for on in (False, True)], ("a" * 40, True)
            )
            published = json.loads(gumas_run_record.publish(record, Path(folder), [table]).read_text(encoding="utf-8"))
            table.write_bytes(b"second\n")
            self.assert_valid(published)
            [item] = published["evidence"]
            content = (Path(folder) / item["path"]).read_bytes()
            self.assertEqual(content, b"first\n")
            self.assertEqual(hashlib.sha256(content).hexdigest(), item["sha256"])


if __name__ == "__main__":
    unittest.main()
