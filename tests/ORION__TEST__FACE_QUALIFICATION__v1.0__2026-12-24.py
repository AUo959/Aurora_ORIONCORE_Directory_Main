import json
import runpy
import unittest
from pathlib import Path

from orion_design_replay import difference

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__FACE_QUALIFICATION__v1.0__2026-12-24.py'))


class Qualification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = M['study']()

    def test_replay(self):
        self.assertEqual(difference(json.loads(json.dumps(self.d)),json.loads(M['OUT'].read_text())),'')

    def test_plate(self):
        self.assertEqual(M['walk'](0,1.5),0)
        self.assertAlmostEqual(M['walk'](45,1),20)
        self.assertEqual([r['beyond14'] for r in self.d['plate'].values()],[52920,0,0])
        self.assertAlmostEqual(self.d['max_colour_split_um'],105.278,places=3)

    def test_cap(self):
        self.assertEqual(self.d['without_centre'],50)
        self.assertEqual([r['grid'] for r in self.d['cap_sweep']],[124,0,0,0])
        self.assertEqual(self.d['shared_exit_loss'],15435)

    def test_wear(self):
        rows = [r for r in self.d['exchanges'] if r['wear_mm']==.05]
        self.assertEqual([next(r['exchange'] for r in rows if r[k]) for k in ('grid','missing')],[6,15])

    def test_dark(self):
        self.assertFalse(M['cutoff'](True,True,None))
        self.assertFalse(M['cutoff'](False,False,True))
        self.assertTrue(M['cutoff'](False,True,True))
        self.assertEqual(sum(r['confirmed'] for r in self.d['cutoff']),3)

    def test_aperture(self):
        self.assertAlmostEqual(self.d['ideal_aperture_mm']['550'],2.307,places=3)
        self.assertAlmostEqual(self.d['four_face_first_pass'][1]['all_four'],.81450625)


if __name__=='__main__':
    unittest.main()
