import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__VOLUME_BUDGET__v1.0__2026-12-13.py'))
S = M['study']()


class Volume(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(S,json.loads((ROOT/'catalog/ORION__RESULTS__VOLUME_BUDGET__v1.0__2026-12-13.json').read_text()))

    def test_reference_is_not_a_cap(self):
        self.assertEqual(M['budget'](30000)['program_m3'], S['base']['program_m3'])
        self.assertAlmostEqual(sum(S['base']['prior'].values()),18416.53,places=2)
        self.assertAlmostEqual(S['base']['over_early_m3'],540.53,places=2)

    def test_alternatives(self):
        self.assertAlmostEqual(S['without_indoor_drone_m3'],18950.53,places=2)
        self.assertAlmostEqual(S['auxiliary_sweep']['8'],19386.61,places=2)
        with self.assertRaises(ValueError):
            M['budget'](aux=9)

    def test_growth(self):
        self.assertEqual([M['growth'](n)['bands'] for n in (56,57,112,113)], [1,2,2,3])
        self.assertAlmostEqual(S['occupancy']['150']['shuttle_gap_m'],16.8)
        with self.assertRaises(ValueError):
            M['growth'](0)

    def test_no_double_count(self):
        low,high = S['arena_union_bounds_m3']
        self.assertTrue(0 < high-low < 2.4)
        self.assertAlmostEqual(low,921031.05,places=2)
        self.assertLess(high,S['sphere_m3']+S['base']['program_m3']-2785)

    def test_gross_fraction(self):
        self.assertAlmostEqual(S['gross_sensitivity_m3']['20']*.8,S['base']['program_m3'])


if __name__ == '__main__':
    unittest.main()
