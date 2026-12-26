"""Regression checks for the historical complement audit."""
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
app = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.py'))
data = json.loads(app['RESULT'].read_text())


class Census(unittest.TestCase):
    @unittest.skipUnless(all(x.is_dir() for x in app['DIRS'].values()), 'set CANONREC and CLOUDBANK')
    def test_source_replay(self):
        self.assertEqual(app['audit'](), data)

    def test_scopes(self):
        self.assertEqual(data['active'], 78)
        self.assertEqual(data['manifest'], dict(total=67, humans=45, systems=22))
        self.assertEqual(data['location']['On Station'], 48)
        self.assertEqual(data['status']['On Station'], 48)
        for field in ('historical_humans_aboard', 'current_occupancy', 'missing_identity_count'):
            self.assertIsNone(data[field])

    def test_discrepancies(self):
        self.assertEqual(data['status_sum'], 78)
        self.assertEqual(data['status']['On Mission'], 19)
        self.assertEqual(data['mission_detail_sum'], 39)
        self.assertEqual(data['location_sum'], 118)
        self.assertEqual(data['department_sum'], 157)
        self.assertEqual(data['clearance_level_sum'], 70)

    def test_no_duplicate_identity(self):
        self.assertEqual(data['multiple_ids']['Carmen Rivas'], ['ENG_RIVAS_002', 'LOG_RIVAS_003'])
        self.assertEqual(len(data['manifest_mentions']), 15)
        self.assertEqual(len(set(data['manifest_mentions']) - set(app['REG']['people'])), 0)

    def test_quarantine(self):
        self.assertEqual(data['review'].keys(), app['REG']['review'].keys())
        self.assertEqual(len(data['review']), 29)
        for row in data['review'].values():
            self.assertIsNone(row['residence'])
            self.assertIsNone(row['station_presence'])
        conflicts = {n for n, row in data['review'].items() if row.get('other_roster_label_at_post')}
        self.assertEqual(conflicts, {'Sofia Reyes', 'Anara Velin', 'Leila Hassan', 'Mateo Rivas', 'Yuki Tanaka'})

    def test_duplicate_category_rejected(self):
        with self.assertRaises(ValueError):
            app['counts']('- **People**: 12\n- **People**: 12')


if __name__ == '__main__':
    unittest.main()
