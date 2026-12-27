"""Published GUMAS runs say what other seeds gave, so Aurora can tell when a result is surprising."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "catalog/schemas/gumas_run_expectation.schema.json").read_text(encoding="utf-8"))
MAX_BYTES = 65_536
PUBLISHED = sorted((ROOT / "reports/analysis").glob("gumas_*/run_expectation.json"))
sys.path.insert(0, str(ROOT / "tools"))

import gumas_run_expectation  # noqa: E402
import gumas_run_record  # noqa: E402


def small_record(kind, measure, seed=7, turns=2):
    """Build the parts of a record that an expectation reads."""
    return {
        "run_id": f"GUMAS.{kind}.T{turns}.S{seed}", "replay": {"inputs": {"seed": seed, "turns": turns}},
        "what_happened": {"measured": measure(seed, turns)},
    }


class GumasRunExpectationTests(unittest.TestCase):
    """Check the expectations on file and how new ones are made."""

    def assert_valid(self, expected):
        """Validate one expectation against the shared schema, and give each measure one value per seed."""
        self.assertEqual([error.message for error in Draft202012Validator(SCHEMA).iter_errors(expected)], [])
        self.assertEqual({len(values) for values in expected["results"].values()}, {len(expected["seeds"])})

    def test_every_published_expectation_fits_the_record_beside_it(self):
        """Hold each file Aurora will read to the contract and to its own record."""
        self.assertTrue(PUBLISHED)
        for path in PUBLISHED:
            with self.subTest(folder=path.parent.name):
                self.assertLessEqual(path.stat().st_size, MAX_BYTES)
                expected = json.loads(path.read_text(encoding="utf-8"))
                record = json.loads((path.parent / "run_record.json").read_text(encoding="utf-8"))
                measured = record["what_happened"]["measured"]
                self.assert_valid(expected)
                self.assertEqual(expected["run_id"], record["run_id"])
                self.assertEqual(expected["result_sha256"], gumas_run_record.digest(measured))
                self.assertEqual(set(expected["results"]), set(measured))
                self.assertNotIn(str(record["replay"]["inputs"]["seed"]), expected["seeds"])

    def test_both_kinds_of_run_can_be_measured_on_other_seeds(self):
        """Give the same values as running each other seed alone."""
        kinds = {"GALAXY": gumas_run_expectation.measure_galaxy, "MEMORY_AB": gumas_run_expectation.measure_memory}
        for kind, measure in kinds.items():
            with self.subTest(kind=kind):
                expected = gumas_run_expectation.expectation(small_record(kind, measure), 19)
                self.assert_valid(expected)
                third = {name: values[2] for name, values in expected["results"].items()}
                self.assertEqual(third, measure(int(expected["seeds"][2]), 2))

    def test_the_runs_own_seed_is_left_out(self):
        """Compare a run with others only."""
        self.assertEqual(gumas_run_expectation.other_seeds(2, 3), [1, 3, 4])
        self.assertEqual(gumas_run_expectation.other_seeds(42, 3), [1, 2, 3])

    def test_a_changed_engine_makes_no_expectation(self):
        """Refuse when the recorded result no longer comes back."""
        record = small_record("GALAXY", gumas_run_expectation.measure_galaxy)
        record["what_happened"]["measured"]["risk_end"] += 0.1
        with self.assertRaisesRegex(ValueError, "no longer gives"):
            gumas_run_expectation.expectation(record, 19)

    def test_a_run_without_a_method_is_refused(self):
        """Name the run instead of comparing it with another kind."""
        with self.assertRaisesRegex(ValueError, "GUMAS.OBSERVATORY"):
            gumas_run_expectation.expectation({"run_id": "GUMAS.OBSERVATORY.T1.a", "replay": {"inputs": {}}})

    def test_only_committed_code_publishes_an_expectation(self):
        """Refuse uncommitted code, and otherwise write the file beside the record."""
        record = small_record("GALAXY", gumas_run_expectation.measure_galaxy)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "run_record.json"
            path.write_text(json.dumps(record), encoding="utf-8")
            with mock.patch.object(gumas_run_record, "code_state", return_value=("a" * 40, False)):
                with self.assertRaisesRegex(ValueError, "Commit"):
                    gumas_run_expectation.publish(path)
            with mock.patch.object(gumas_run_record, "code_state", return_value=("a" * 40, True)):
                written = gumas_run_expectation.publish(path)
            self.assertEqual(written, Path(folder) / "run_expectation.json")
            self.assert_valid(json.loads(written.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
