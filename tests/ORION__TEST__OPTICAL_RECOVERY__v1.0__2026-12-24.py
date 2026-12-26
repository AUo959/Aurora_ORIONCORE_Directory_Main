import json
import runpy
import unittest
from pathlib import Path

from orion_design_replay import difference

K = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OPTICAL_RECOVERY__v1.0__2026-12-24.py'))


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = K['study']()

    def test_replay(self):
        self.assertEqual(difference(json.loads(json.dumps(self.data)),json.loads(K['OUT'].read_text())),'')
        self.assertEqual(self.data['paths'],52920)

    def test_adjacent(self):
        self.assertEqual([r['missing'] for r in self.data['failures']],[15435,0,22946,6729,0])

    def test_timing(self):
        for row in self.data['timing']:
            expected = min(1,(row['detect_ms']+row['start_ms'])/K['T'])*(1-row['share'])
            self.assertLessEqual(row['pair_gap'],row['peak_loss']+1e-12)
            if not row['phase']:
                self.assertAlmostEqual(row['peak_loss'],expected)

    def test_output(self):
        for r in self.data['optics']:
            self.assertEqual(r['min_eye']==1,r['gain']>=r['full_gain'])
        self.assertAlmostEqual(self.data['skew'][4]['arcmin'],.9)

    def test_limits(self):
        self.assertEqual([r['allocation'] for r in self.data['power']],[True,True,False,False,False,False])
        self.assertLess(self.data['power'][-1]['cold_margin_MW'],0)


if __name__=='__main__':
    unittest.main()
