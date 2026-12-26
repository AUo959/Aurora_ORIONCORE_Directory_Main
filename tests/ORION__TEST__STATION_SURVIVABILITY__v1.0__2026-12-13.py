"""Checks for the station fault study."""
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = runpy.run_path(str(ROOT / 'tools/ORION__ANALYSIS__STATION_SURVIVABILITY__v1.0__2026-12-13.py'))
DATA = MODEL['study']()
ACCESS = DATA['access']


class Faults(unittest.TestCase):
    def test_saved(self):
        self.assertEqual(DATA, json.loads((ROOT / 'catalog/ORION__RESULTS__STATION_SURVIVABILITY__v1.0__2026-12-13.json').read_text()))

    def test_wheel(self):
        base = ACCESS['current']
        for spoke in ('north','south'):
            self.assertEqual(base[spoke]['walk_m'], 2*base['normal']['walk_m'])
            self.assertEqual(base[spoke]['relief'], 1)
        self.assertFalse(base['north+south']['relief'])

    def test_common_failure(self):
        self.assertTrue(ACCESS['parallel']['tube1']['relief'])
        self.assertFalse(ACCESS['parallel']['watch_lobby']['relief'])
        self.assertEqual(ACCESS['separate']['north+watch_lobby']['relief'], 1)
        self.assertTrue(ACCESS['current']['tube1']['freight'])
        self.assertFalse(ACCESS['current']['dock']['freight'])

    def test_isolation(self):
        row = ACCESS['separate']
        self.assertFalse(row['transfer']['relief'])
        self.assertTrue(row['transfer']['refuge'])
        self.assertFalse(row['observatory']['refuge'])
        self.assertFalse(row['tube1+tube2']['refuge'])
        with self.assertRaises(ValueError):
            MODEL['access']('current',['unknown'])

    def test_heat(self):
        heat = DATA['heat']
        self.assertEqual(heat['gaps'], ['heat_capacity'])
        self.assertAlmostEqual(heat['stored_MWh_6h'],54,places=1)
        self.assertGreater(heat['after_lab_factory_stop_MW'],3.79)
        self.assertLess(heat['surviving_two_at_90pct_MW'],18)
        self.assertGreater(heat['three_banks_one_lost_105m_MW'],18)

    def test_reception(self):
        self.assertEqual([x['wait_h'] for x in DATA['reception']['4'].values()],
                         [0,4,3,2,1,0])
        self.assertEqual(DATA['separate_reception']['wait_h'],0)

    def test_overlap(self):
        week = DATA['shelter']['56']['7']
        self.assertEqual(week['normal']['food_kg'],243.04)
        self.assertEqual(week['lost']['makeup_l'],9408)
        self.assertEqual(week['normal']['places_per_zone'],28)
        self.assertEqual(week['normal']['without_seat'],32)


if __name__ == '__main__':
    unittest.main()
