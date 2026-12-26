import json
import runpy
import unittest
from pathlib import Path

G = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OBSERVATORY_SERVICE__v1.0__2026-12-23.py'))


class Service(unittest.TestCase):
    def test_snapshot(self):
        r = G['study']()
        self.assertEqual(r,json.loads(G['OUT'].read_text()))
        self.assertEqual(r['conflicts'],[3])
        self.assertEqual(len(r['dates']),10)

    def test_clearance(self):
        self.assertLess(G['envelope'](3)['edge_gap'],0)
        self.assertGreater(G['envelope'](2)['edge_gap'],0)
        self.assertFalse(G['Z']['route'](100,.8)['review_possible'])

    def test_fidelity(self):
        r = G['study']()
        for i,key in enumerate(('walker_a','walker_b','bridge')):
            self.assertEqual(r['probes'][key]['local'],
                             ['unavailable' if j//2==i else 'visible' for j in range(6)])
        self.assertEqual(r['remote'],['visible']*6)
        self.assertEqual(r['split_eye'].count('unavailable'),1)
        self.assertEqual(r['probes']['walker_a']['obstacle'][:2],['occluded']*2)

    def test_capacity(self):
        self.assertEqual(G['backlog'](1,.001,60,10)['pending'],17)
        self.assertEqual(G['backlog'](1,.001,60,9)['pending'],20)
        self.assertGreater(G['access'](4,.1)['round_trip_bound_min'],G['access'](8,.1)['round_trip_bound_min'])


if __name__=='__main__':
    unittest.main()
