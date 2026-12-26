import json
import runpy
import unittest
from pathlib import Path

N = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__FIELD_RESOLUTION__v1.0__2026-12-26.py'))


class Field(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = N['study']()

    def test_replay(self):
        self.assertEqual(self.d,json.loads(N['OUT'].read_text()))

    def test_source(self):
        c = N['source'](3,5,25)
        self.assertEqual(c['channels'],360000)
        self.assertAlmostEqual(c['pupil_step_mm'],87.267,places=3)
        self.assertGreater(N['source'](3,5,75,5)['pupil_step_mm'],2)

    def test_budget(self):
        full = N['capacity'](5,1,1)
        sparse = N['capacity'](5,self.d['max_fraction_5um_1nJ'],1)
        self.assertAlmostEqual(full['per_m2_Tbps'],86.4)
        self.assertAlmostEqual(sparse['station_MW'],18)
        self.assertFalse(full['thermal'])
        self.assertEqual(sparse['surface_MW'],full['surface_MW'])

    def test_sightlines(self):
        self.assertEqual([r['blocked'] for r in self.d['sightlines']],[True,False,False])
        self.assertGreater(self.d['sightlines'][2]['aperture_red_mm'],30)

    def test_cache(self):
        for r in self.d['cache']:
            self.assertEqual(r['late_steps']==0,r['guard_m']>0)
            self.assertEqual(r['refresh_saving'][-1]['saved'],0)
            self.assertTrue(all(x['fetch']<=x['resident']<=x['separate'] for x in r['snapshots']))

    def test_divergence(self):
        together,split=self.d['cache'][1::3]
        self.assertGreater(split['peak'],together['peak'])
        self.assertLess(split['union_saving'],together['union_saving'])


if __name__=='__main__':
    unittest.main()
