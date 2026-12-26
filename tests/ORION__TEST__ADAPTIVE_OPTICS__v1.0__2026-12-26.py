import json
import runpy
import unittest
from pathlib import Path

O = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ADAPTIVE_OPTICS__v1.0__2026-12-26.py'))


class Adaptive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = O['study']()

    def test_replay(self):
        self.assertEqual(self.d,json.loads(O['OUT'].read_text()))

    def test_group(self):
        rows = self.d['patches']['lanes']
        for single,group in zip(rows[::2],rows[1::2]):
            self.assertFalse(single['aperture_ok'])
            self.assertTrue(group['aperture_ok'])
            self.assertEqual(single['available'],group['available'])
        self.assertEqual([r['source_ok'] for r in rows[::2]],[False,True,True])

    def test_opposing(self):
        m = self.d['motion']
        self.assertEqual(m['samples'],181*2*2*2*49)
        self.assertEqual(m['different'],72)
        self.assertEqual(m['clear_counts'][0],[[98,98],[98,98]])
        self.assertTrue(any(r[0][0]==0 and r[1][0]==98 for r in m['clear_counts']))

    def test_hold(self):
        s = self.d['motion']['stale']
        self.assertEqual(s['1']['wrong'],0)
        self.assertEqual(s['2']['false_clear'],190)
        self.assertGreater(s['10']['wrong'],s['2']['wrong'])

    def test_mask(self):
        m = self.d['motion']
        self.assertEqual(m['masked'],5880)
        self.assertEqual(m['other_changed'],0)

    def test_trade(self):
        rows = [r for r in self.d['hybrid'] if r['floor']['pixel_um']==5 and r['medium_share']==.5]
        self.assertTrue(rows[-1]['allocation'])
        self.assertFalse(rows[-1]['floor']['spatial_ok'])
        self.assertFalse(any(r['allocation'] and r['floor']['spatial_ok'] for r in rows))
        self.assertAlmostEqual(rows[0]['floor_W_m2'],800)


if __name__=='__main__':
    unittest.main()
