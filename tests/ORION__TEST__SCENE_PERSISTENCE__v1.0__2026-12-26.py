import json
import runpy
import unittest
from pathlib import Path

Q = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__SCENE_PERSISTENCE__v1.0__2026-12-26.py'))


class Persistence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = Q['study']()
        cls.rows = {(r['case'],r['width']):r for r in cls.d['rows']}

    def test_replay(self):
        self.assertEqual(self.d,json.loads(Q['OUT'].read_text()))
        self.assertEqual(len(self.rows),20)

    def test_static(self):
        for n in ('stars','landscape'):
            r = self.rows[n,48]
            self.assertEqual(r['rgb_changes'],0)
            self.assertAlmostEqual(r['cold'],1/91)

    def test_shadow(self):
        r = self.rows['shadow',48]
        self.assertEqual(r['surface_changes'],0)
        self.assertEqual(r['depth_changes'],0)
        self.assertGreater(r['rgb_same_surface'],0)
        self.assertGreater(r['tile_fraction'],self.d['limit'])

    def test_writes(self):
        for r in self.rows.values():
            self.assertLessEqual(r['coarse_changes'],r['rgb_changes'])
            self.assertLessEqual(r['steady'],r['tile_fraction'])
            self.assertLessEqual(r['rgb_changes'],2*r['direction_union'])
            self.assertEqual(r['bytes_rgb'],3*(r['frame_samples']+r['rgb_changes']))

    def test_cut(self):
        r = self.rows['cut',48]
        self.assertGreater(r['peak'],.5)
        self.assertEqual([i+1 for i,n in enumerate(r['timeline']) if n],[45])

    def test_ship(self):
        self.assertTrue(self.rows['ship',48]['fits'])
        self.assertFalse(self.rows['ship',96]['fits'])

    def test_views(self):
        g = Q['grid'](48)
        for name in ('walk','pair','room'):
            left,right = [Q['render'](name,60,s,g)[0] for s in (-1,1)]
            self.assertTrue((left!=right).any())


if __name__=='__main__':
    unittest.main()
