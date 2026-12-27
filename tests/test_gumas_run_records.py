"""Every GUMAS study leaves a run record that Aurora can read."""
import hashlib
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
STUDIES = sorted({path.parent for path in (ROOT / "reports/analysis").glob("gumas_*/battles*.jsonl")})
SCHEMA = json.loads((ROOT / "catalog/schemas/gumas_run_record.schema.json").read_text(encoding="utf-8"))
REPOSITORY = "AUo959/Aurora_ORIONCORE_Directory_Main"
MAX_BYTES = 16_384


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


if __name__ == "__main__":
    unittest.main()
