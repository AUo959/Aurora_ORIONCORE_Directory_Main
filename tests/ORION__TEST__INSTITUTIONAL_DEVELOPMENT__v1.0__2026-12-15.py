import json
from pathlib import Path
import random
import runpy
import unittest

app = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.py'))
data = json.loads(app['RESULT'].read_text())


class Development(unittest.TestCase):
    def test_replay_and_rng(self):
        state = random.getstate()
        self.assertEqual(data, app['study']())
        self.assertEqual(state, random.getstate())

    def test_dates(self):
        events = data['source_events']
        self.assertLess(events['Module Bay Alpha'], events['Solar array expansion'])
        self.assertLess(events['Solar array expansion'], events['Constancy docking port'])
        self.assertEqual(data['days'], 385)
        self.assertEqual(data['minimum_prior_assembled_t'], 71351.1)

    def test_paired(self):
        self.assertEqual(len(data['cases']), 12)
        for row in data['cases']:
            self.assertGreaterEqual(min(row['delay_years']), 0)
            if row['policy'] == 'parallel':
                self.assertEqual(row['delayed'], 0)
            if row['policy'] == 'late_yard':
                self.assertEqual(row['delayed'], data['paired_draws'])

    def test_protected_segment(self):
        for row in data['cases']:
            windows = row['build_years_after_enabling']
            self.assertEqual(windows['1'], [0, 0, 0])
            for q in range(3):
                self.assertGreaterEqual(windows['0.25'][q], windows['0.5'][q])
                self.assertGreaterEqual(windows['0.5'][q], windows['0.75'][q])
                self.assertLessEqual(row['disrupted_window_half'][q], windows['0.5'][q])

    def test_gates(self):
        self.assertEqual(data['relief']['short']['end_queue'], 192)
        self.assertEqual(data['relief']['two']['end_queue'], 0)
        self.assertEqual(data['gap_days']['missed'], 130)
        self.assertEqual(sum(x['passes'] for x in data['radiator_cases']), 2)
        self.assertIsNone(data['permanent_residence_date'])
        self.assertIsNone(data['observatory_opening_date'])

    def test_invalid_model(self):
        for policy, fraction in [('automatic', .5), ('parallel', 0), ('late_yard', 2)]:
            with self.assertRaises(ValueError):
                app['path']({}, 6000, policy, fraction)


if __name__ == '__main__':
    unittest.main()
