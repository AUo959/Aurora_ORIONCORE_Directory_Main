import json
import math
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INTEGRATED_ORION__v1.0__2026-12-19.py'))
D = M['study']()


class Integrated(unittest.TestCase):
    def test_program(self):
        homes = [b['name'] for sector in D['rows'] for b in sector if b.get('door')]
        self.assertEqual(len(set(homes)),112)
        self.assertEqual(D['rows'][0],D['rows'][4])
        for sector in (0,4):
            for side in 'AB':
                total = sum(b['length'] for b in D['rows'][sector] if b['side']==side)
                self.assertAlmostEqual(total+D['terminal_arc'],D['arc'])

    def test_landing(self):
        self.assertEqual(D['terminal']['routes'],2)
        self.assertEqual(D['section']['sphere_gap'],23)
        self.assertAlmostEqual(D['section']['bay_gap'],21.8)
        self.assertEqual(D['ring_holds'],18)
        self.assertGreater(D['insert']['transient_over'],0)
        for i,p in enumerate(D['stops']):
            y = D['outer_y']+(D['inner_y']-D['outer_y'])*i/200
            self.assertAlmostEqual(math.hypot(y,D['pitch']/2),p['radius'])

    def test_heat(self):
        a,b,c,d = D['thermal']
        self.assertAlmostEqual(a['area']+2*14.8*5.2,M['Q']['geometry']()['rim_m2']*.65)
        self.assertGreater(a['margin'],0)
        self.assertTrue(all(x['margin']<0 for x in (b,c,d)))
        self.assertAlmostEqual(b['area'],a['area']/2)

    def test_access(self):
        self.assertEqual(D['both']['reachable'],0)
        self.assertEqual(D['blocked']['disconnected'],[1])
        self.assertEqual(D['services'],{'Engineering':None,'Core threshold':None})
        self.assertEqual(D['wheel_loads'][1]['zones']['Wheel']['headroom'],-12)

    def test_entry(self):
        self.assertAlmostEqual(D['shell'][1],-52)
        self.assertAlmostEqual(D['entry_length']-D['entry_span'],1)
        self.assertAlmostEqual(D['entry_span'],7.93,places=2)
        self.assertGreater(D['rail']['polyline_margin'],3.24)
        self.assertIn('end-21,.3,3',M['VIEW'].read_text())

    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))


if __name__ == '__main__':
    unittest.main()
