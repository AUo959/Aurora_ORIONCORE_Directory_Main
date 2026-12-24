import json
import runpy
from pathlib import Path
import unittest

I = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OPTICAL_SEAMS__v1.0__2026-12-23.py'))


class Seam(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = I['study']()

    def test_replay(self):
        self.assertEqual(self.r,json.loads(I['OUT'].read_text()))
        view = json.loads(I['VIEW'].read_text().split('/*DATA*/')[1].split('/*END*/')[0])
        self.assertEqual(view['coverage'],self.r['coverage'])
        self.assertEqual(view['paths'],self.r['paths'])

    def test_motion(self):
        self.assertEqual(len(self.r['paths']),180)
        self.assertTrue(all(len(set(row))==4 for row in self.r['paths']))
        c = self.r['coverage']
        self.assertEqual(c['bare']['aligned']['monocular'],20)
        self.assertEqual(c['short']['aligned']['missing'],4)
        for key in ('relay','strip'):
            self.assertEqual(c[key]['aligned']['missing'],0)
            self.assertEqual(c[key]['failed']['incomplete'],180)

    def test_alias(self):
        offset = self.r['coverage']['relay']['offset']
        self.assertEqual(offset['missing'],0)
        self.assertEqual(offset['grid_misses'],9)
        self.assertFalse(any(I['sources'](2.5,'relay',shift=5)))

    def test_trim(self):
        self.assertTrue(I['residual'](120)['passes']['research'])
        self.assertFalse(I['residual'](120,False)['passes']['research'])
        self.assertTrue(I['residual'](120,False)['passes']['preview'])
        self.assertFalse(any(I['residual'](0,stale=True)['passes'].values()))
        self.assertFalse(I['residual'](120,skew=11.11)['passes']['preview'])

    def test_blend(self):
        b = self.r['midpoint']
        self.assertAlmostEqual(2*b['centroid_arcmin'],b['separation_arcmin'])
        self.assertIsNone(I['blend'](.5,[0]*5,True))


if __name__=='__main__':
    unittest.main()
