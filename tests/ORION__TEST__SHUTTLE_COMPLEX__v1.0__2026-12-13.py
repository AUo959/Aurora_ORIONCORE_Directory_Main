import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__SHUTTLE_COMPLEX__v1.0__2026-12-13.py'))
S = MODEL['study']()


class ShuttleComplex(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(S,json.loads((ROOT/'catalog/ORION__RESULTS__SHUTTLE_COMPLEX__v1.0__2026-12-13.json').read_text()))

    def test_registry(self):
        self.assertEqual(len(S['shuttles']),5)
        for ship in S['shuttles'].values():
            self.assertIn('1.2m',ship['collar'])
        self.assertIn('Bay 3',S['shuttles']['ORS-03']['collar'])
        self.assertIn('Bay 4',S['shuttles']['ORS-04']['collar'])

    def test_boxes(self):
        self.assertEqual(S['common_box'],[52.9,22.4,15.2])
        self.assertEqual(S['separate_m3'],55893.658)
        self.assertGreater(S['all_box_m3_by_margin']['3'],S['separate_m3'])
        with self.assertRaises(ValueError):
            MODEL['ships'](-1)

    def test_sector(self):
        self.assertGreater(S['corner_margin_m']['2'],0)
        self.assertLess(S['corner_margin_m']['3'],0)
        self.assertEqual([S['wheel_gap_m'],S['bank_gap_m']],[24.8,43.8])

    def test_capacity(self):
        self.assertEqual(S['unplaced']['2'],[0,1])
        self.assertEqual(MODEL['parking'](1,0,2),0)
        self.assertEqual(MODEL['parking'](0,1,0),2)
        with self.assertRaises(ValueError):
            MODEL['parking'](4,1)

    def test_pressure(self):
        self.assertEqual(sum(S['inhabited_m3'].values()),201)
        self.assertAlmostEqual(S['remaining_m3'],83.469)
        self.assertGreater(S['external_drone_cell_m3'],S['remaining_m3'])

    def test_work(self):
        self.assertEqual(sum(row['work_person_hours'] for row in S['scenarios']),44)
        self.assertEqual(sum(row['energy_kwh'] for row in S['scenarios']),440)


if __name__ == '__main__':
    unittest.main()
