import json
import runpy
import unittest
from pathlib import Path

R = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__SPATIAL_FIELD__v1.0__2026-12-26.py'))


class SpatialField(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = R['study']()

    def test_replay(self):
        self.assertEqual(self.d,json.loads(R['OUT'].read_text()))

    def test_reference(self):
        for row in self.d['runs']:
            self.assertEqual(row['mismatches'],0)
            self.assertLess(row['selective_shades'],row['full_shades'])
            self.assertEqual(row['rgb_bytes'],3*(row['addresses']+row['rgb_changes']))

    def test_motion(self):
        self.assertEqual(self.d['runs'][0]['rgb_changes'],0)
        self.assertGreater(self.d['motion'][0]['view_changes'],0)
        self.assertEqual(len({r['view_changes'] for r in self.d['motion']}),1)

    def test_guard(self):
        for r in self.d['motion']:
            self.assertGreaterEqual(r['flagged'],r['wrong_surface'])
            self.assertEqual(r['unflagged_errors'],0)
        self.assertLess(self.d['motion'][-1]['wrong_surface'],self.d['motion'][-2]['wrong_surface'])

    def test_changes(self):
        still,obj,light,cut = self.d['runs'][:4]
        self.assertGreater(obj['depth_changes'],0)
        self.assertGreater(light['rgb_changes'],0)
        self.assertEqual(light['depth_changes'],0)
        self.assertEqual(cut['writes'][44],cut['addresses'])
        self.assertEqual(cut['peak'],1)

    def test_exact_direction(self):
        import numpy as np
        central = R['field'](80)[31]
        np.testing.assert_allclose(central,R['rays']([(0,0)])[0])


if __name__=='__main__':
    unittest.main()
