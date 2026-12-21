"""Offline 10D regression probes."""
import json
import runpy
from pathlib import Path
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.py'))


class Maintenance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = M['study']()

    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),self.r)
        self.assertEqual(self.r['identity'],['ORD-1','identity_projected','unresolved'])
        self.assertEqual(self.r['base_hours'],20)

    def test_cars(self):
        for window in ((90,120),(180,210),(330,360)):
            for seed in range(100):
                cars = [(0,60),(0,60)]
                for i,start,end,side,load in M['traffic'](seed,window,park=True)['trips']:
                    self.assertEqual(cars[i][0],side)
                    self.assertLessEqual(cars[i][1],start)
                    self.assertLessEqual(load,6)
                    self.assertEqual(end-start,4)
                    if i==0:
                        self.assertTrue(end<=window[0] or start>=window[1])
                    cars[i]=(1-side,end)

    def test_relief(self):
        r = self.r['trials']
        self.assertEqual([r[k]['both'] for k in ('late_alpha','positioned')],[2,100])
        self.assertEqual(self.r['last_call'],[380,None])
        self.assertNotIn('AR',M['traffic'](8,ack=None)['home'])
        self.assertEqual(r['group']['both'],50)

    def test_fleet(self):
        g = self.r['gamma']
        self.assertTrue(g['routine']['eligible'])
        self.assertFalse(g['routine']['intervention_review'])
        self.assertEqual(g['routine']['charging'],6)
        for key in ('breach','inspection','unverified','crew_near'):
            self.assertFalse(g[key]['eligible'])
        self.assertTrue(g['breach']['recall_requested'])
        self.assertTrue(g['recalled']['intervention_review'])
        with self.assertRaises(ValueError):
            M['gamma'](ready=12,units_offline=1)

    def test_staff(self):
        j = self.r['joint']
        self.assertTrue(j['leave']['staff']['panel'])
        self.assertFalse(j['leave']['staff']['analysis_capacity'])
        self.assertTrue(j['separate']['staff']['analysis_capacity'])
        self.assertFalse(j['fleet']['staff']['panel'])
        self.assertEqual(j['absence']['staff']['post_gap'],1)
        self.assertFalse(j['emergency']['staff']['panel'])
        self.assertFalse(j['emergency']['exterior_review_possible'])
        self.assertFalse(M['overlap'](4,12)['exterior_review_possible'])


if __name__=='__main__':
    unittest.main()
