import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py'))
D = M['study']()


class Wheel(unittest.TestCase):
    def test_inventory(self):
        doors = {r['name'] for sector in D['rows'] for r in sector if 'door' in r}
        self.assertEqual(doors,{f'{s}{i}-{n:02}' for s in 'AB' for i in (1,3,5,7)
                                for n in range(1,15)})
        self.assertIsNone(M['PLAN']['current_occupancy'])

    def test_fit(self):
        for i,sector in enumerate(D['rows']):
            for side in 'AB':
                blocks = [r for r in sector if r['side']==side]
                end = 0
                for r in blocks:
                    if i in (0,4) and abs(end-D['arc']/2+6)<1e-6:
                        end += 12
                    self.assertGreater(r['length'],0)
                    self.assertAlmostEqual(end,r['start'])
                    end += r['length']
                self.assertAlmostEqual(end,D['arc'])
            if i%2:
                a,b = [[r['door'] for r in sector if 'door' in r and r['side']==s] for s in 'AB']
                self.assertTrue(all(abs(y-x-1)<1e-6 for x,y in zip(a,b)))
            else:
                self.assertEqual(sum(r['name']=='Shelter' for r in sector),1)

    def test_width(self):
        self.assertEqual(D['sections'][0]['program_margin'],-3)
        self.assertEqual(D['sections'][2]['outer_margin'],0)
        self.assertAlmostEqual(D['partial_m3'],17997.61,places=2)
        self.assertGreater(D['bypass_each'],2)
        self.assertLess(D['axial_at_split'],2)

    def test_reach(self):
        for i,f in enumerate(D['failures']):
            self.assertEqual(f['reachable'],84 if i%2 else 112)
            self.assertFalse(f['disconnected'])
        self.assertEqual(D['double_cut']['disconnected'],[1])
        self.assertEqual(M['reach']([0,4])['reachable'],0)

    def test_holds(self):
        self.assertEqual([r['balance'] for r in D['layouts'][:3]],[10,-4,-18])
        self.assertEqual(D['layouts'][6]['balance'],-38)

    def test_rebuild(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))


if __name__ == '__main__':
    unittest.main()
