import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py'))
case = M['case']


class Continuity(unittest.TestCase):
    def test_each_outage(self):
        for site in ('W0','W4','Aft','Forward'):
            row = case((60,42),site)
            self.assertTrue(row['process_fit'])
            self.assertAlmostEqual(row['total_L'],1468.8)
            self.assertEqual(row['equal_gap_L'],0)
            for zone in row['zones'].values():
                self.assertNotIn(site,zone['live'])

    def test_lost_utility(self):
        for fault in ('Power A','Cooling B'):
            self.assertTrue(case((60,42),fault)['process_fit'])
        a = case((60,42),'Power A + cooling B')
        self.assertAlmostEqual(a['total_L'],102*24*30)
        self.assertTrue(all(not z['live'] for z in a['zones'].values()))
        b = case((60,42),'Wheel utility trunk')
        self.assertEqual(b['zones']['Wheel']['held_L'],43200)
        self.assertEqual(b['zones']['Fixed']['oxygen_gap_kg'],0)

    def test_distribution(self):
        a = case((72,30),'W4')
        self.assertFalse(a['process_fit'])
        z = a['zones']['Wheel']
        self.assertAlmostEqual(z['oxygen_gap_kg'],295.2)
        self.assertAlmostEqual(z['capture_gap_kg'],374.4)
        self.assertEqual(z['held_L'],8640)
        b = case((72,30),'W4',rating=72)
        self.assertTrue(b['process_fit'])
        self.assertAlmostEqual(b['equal_gap_L'],36.8)
        self.assertEqual(b['pooled_gap_L'],0)
        self.assertFalse(case((60,42),'W4',rating=48)['process_fit'])

    def test_feed(self):
        a = case((60,42),'Aft',True)
        self.assertAlmostEqual(a['total_L'],1468.8+30*M['O']['N']['demand'](102)['electrolysis_water_kg_day'])

    def test_watch(self):
        for n,extra,ok in [(1,0,False),(2,.05,True),(2,.1,False),(3,.1,False)]:
            self.assertEqual(M['thermal'](n,extra)['watch_fit'],ok)

    def test_inputs(self):
        with self.assertRaises(ValueError):
            case((78,),'Aft')
        with self.assertRaises(ValueError):
            case((60,42),'unknown')

    def test_rebuild(self):
        data = M['study']()
        self.assertEqual(len(data['rows']),324)
        self.assertEqual(json.loads(M['OUT'].read_text()),json.loads(json.dumps(data)))
        self.assertEqual(M['VIEW'].read_text(),M['render'](data))


if __name__ == '__main__':
    unittest.main()
