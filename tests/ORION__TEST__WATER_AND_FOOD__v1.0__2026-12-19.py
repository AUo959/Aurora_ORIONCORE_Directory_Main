import json
from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__WATER_AND_FOOD__v1.0__2026-12-19.py'))
trial = M['trial']


class Continuity(unittest.TestCase):
    def test_reserve(self):
        self.assertEqual(M['WORK'],2000)
        self.assertEqual(trial(48)['first_gap_day'],87)
        self.assertEqual(trial(78)['first_gap_day'],54)
        self.assertIsNone(trial(78)['separate_14200_gap_day'])
        self.assertIsNone(trial(78,recovery=1)['first_gap_day'])

    def test_timing(self):
        early = trial(78,7)
        late = trial(78,7,start=174)
        self.assertAlmostEqual(early['peak_work_L'],14227.2)
        self.assertEqual(early['backlog_clear_day'],51)
        self.assertAlmostEqual(early['closing_draw_L'],trial(78)['closing_draw_L'])
        self.assertEqual(late['remaining_retained_L'],13104)
        self.assertGreater(late['peak_work_L'],early['peak_work_L'])
        self.assertIsNone(late['backlog_clear_day'])

    def test_unprocessed(self):
        self.assertEqual(trial(78,3,surge=0)['remaining_retained_L'],5616)
        self.assertEqual(trial(78,180,start=1)['closing_draw_L'],180*1872)

    def test_crops(self):
        x = trial(78,crop_out=7)
        self.assertEqual(x['dry_food'],trial(78)['dry_food'])
        self.assertEqual(x['produce_lost_kg'],12)
        self.assertEqual(x['dry_food']['first_gap'],91)

    def test_feed(self):
        self.assertAlmostEqual(trial(78,feed=True)['extra_daily_L'],71.955)
        self.assertEqual(trial(78,feed=True)['first_gap_day'],19)

    def test_inputs(self):
        for args in [(0,), (1,-1), (1,151), (1,0,1.1)]:
            with self.assertRaises(ValueError):
                trial(*args)

    def test_balance(self):
        data = M['study']()
        for a in data['rows']:
            gross = a['gross_daily_L']*180
            returned = (gross-a['remaining_retained_L'])*a['recovery']
            self.assertAlmostEqual(a['closing_draw_L'],gross-returned+180*a['extra_daily_L'])
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data))


if __name__ == '__main__':
    unittest.main()
