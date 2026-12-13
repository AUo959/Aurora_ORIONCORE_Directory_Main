import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__PHYSICAL_STATION__v1.0__2026-12-13.py'))['plan']()


class Layout(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(json.loads(json.dumps(P)),json.loads((ROOT/'catalog/ORION__RESULTS__PHYSICAL_STATION__v1.0__2026-12-13.json').read_text()))

    def test_habitation(self):
        self.assertAlmostEqual(P['free_m3'],284.47,places=2)
        self.assertGreater(min(P['volumes_m3'].values()),0)
        for deck in P['decks'].values():
            self.assertEqual(sum(n for _,n in deck),75)
        self.assertGreater(P['spare_housing_arc_m'],10)
        self.assertEqual(P['cabins'],56)

    def test_single_cut(self):
        for groups in P['wheel_cuts'].values():
            self.assertEqual(len(groups),1)
            self.assertGreaterEqual(groups[0]['places'],56)

    def test_double_cut(self):
        self.assertIn(dict(sectors=[1],places=0),P['double_cut'])

    def test_observatory(self):
        self.assertEqual(P['relief']['relief'],2)
        self.assertFalse(P['bearing_loss']['relief'])
        self.assertTrue(P['bearing_loss']['refuge'])

    def test_crossover(self):
        self.assertEqual(P['relief_routes'], dict(clear=4,lobby=2,lower=2,both=0))

    def test_fleet(self):
        self.assertEqual(len(P['fleet']),15)
        checked = [s for s in P['fleet'].values() if 'beam_m' in s]
        self.assertEqual(len(checked),7)
        self.assertEqual(min(s['wheel_gap_m'] for s in checked),21.9)
        self.assertEqual(min(s['bank_gap_m'] for s in checked),40.9)
        self.assertTrue(all(s['clearance']=='unverified' for s in P['fleet'].values()))

    def test_exterior(self):
        self.assertEqual(P['length_m'],425)
        self.assertEqual(P['radiator_area_m2'],94500)


if __name__ == '__main__':
    unittest.main()
