"""Offline 9M regression checks."""
import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py'))
D = M['study']()


class Pressure(unittest.TestCase):
    def test_partition(self):
        nodes = sum(M['ZONES'].values(), [])
        self.assertEqual(len(nodes),len(set(nodes)))
        self.assertTrue(set(M['BASE']) <= set(nodes))
        for zone in M['ZONES']:
            g = M['trial']([zone],split=True)
            self.assertFalse(set(g).intersection(M['ZONES'][zone]))
            for a, edges in g.items():
                for b,*_ in edges:
                    self.assertIn(a,[e[0] for e in g[b]])

    def test_open_arena(self):
        g = M['trial'](['Arena'])
        self.assertNotIn('Walking floor',g)
        self.assertNotIn('Observatory deck',g)
        base, alt = D['cases']['Upper collar']
        self.assertIn('Observatory deck',base['unserved'])
        self.assertNotIn('Observatory deck',alt['unserved'])
        self.assertIn('Walking floor',alt['unserved'])
        self.assertNotIn('Observatory deck',D['reserve_loss']['unserved'])

    def test_aft(self):
        g = M['trial'](['Fixed transfer'])
        self.assertIsNone(M['C']['route'](g,'Medical','Engineering'))
        self.assertEqual(D['aft']['unserved'],['Walking floor','Lower collar'])
        for site in M['L']['LANDINGS']:
            self.assertIn(site,D['service']['unserved'])

    def test_rotation(self):
        for spoke in ('Transfer 0','Transfer 4'):
            self.assertIsNone(M['C']['route'](M['trial'](bearing=False),spoke,'Hub'))
            self.assertTrue(M['C']['route'](M['trial'](),spoke,'Hub'))

    def test_crossing(self):
        cross = M['crossing']
        for side,other in [('A','B'),('B','A')]:
            self.assertEqual(cross('Inside',side)[0],'Eligible toward '+other)
            for fault in (None,False,1):
                for i in range(5):
                    flags = [True]*5
                    flags[i] = fault
                    self.assertEqual(cross('Inside',side,flags)[0],'Hold')
            for loss in (side,other,'Lock'):
                self.assertIn('Inhibit motion',cross(side+' sill',loss)[1])
        self.assertEqual(cross('Inside','Lock')[0],'Exposure possible')

    def test_rebuild(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))


if __name__ == '__main__':
    unittest.main()
