"""10E offline regressions."""
import json
from pathlib import Path
import runpy
import unittest

E = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.py'))


class Workforce(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = E['study']()
        cls.c = cls.r['cases']

    def test_snapshot(self):
        self.assertEqual(self.r,json.loads(E['OUT'].read_text()))
        self.assertEqual(self.r['identity'],['ORD-1','identity_projected','unresolved'])
        self.assertEqual(sum(self.r['counts'].values()),15)
        self.assertEqual(self.r['declared'],16)

    def test_reserve(self):
        for n in range(12,24):
            self.assertLess(E['week'](n)['served'],42)
        self.assertEqual(self.c['twenty_four']['served'],42)
        self.assertEqual(self.c['rotation']['min_free'],0)
        self.assertEqual(self.c['alternate']['served'],21)
        self.assertEqual(self.c['daily']['served'],7)

    def test_inventory(self):
        for key,case in self.c.items():
            if key!='rotation':
                self.assertGreaterEqual(case['min_free'],12)
            for event in case['first_day']:
                ids = event['work']+event['charging']+event['queued']
                self.assertEqual(len(ids),len(set(ids)))
                self.assertEqual(len(ids)+event['free'],len(case['unit_hours']))
            self.assertEqual(sum(case['unit_hours']),24*case['served'])

    def test_outages(self):
        self.assertEqual(self.c['inspection']['served'],21)
        self.assertEqual(self.c['spare']['served'],42)
        self.assertEqual(self.c['no_host']['served'],2)
        self.assertEqual(self.c['half_pads']['served'],22)
        self.assertEqual(self.c['fast_half']['served'],42)

    def test_power(self):
        self.assertAlmostEqual(self.c['tool']['draw_kwh']-self.c['twenty_four']['draw_kwh'],84)
        self.assertEqual(E['week'](24,weld=60)['served'],0)
        self.assertEqual(self.r['hours_minimum']['24'],40)

    def test_clearance(self):
        self.assertFalse(E['route'](100,.45,True)['fits'])
        self.assertFalse(E['route'](100,.8)['review_possible'])
        self.assertTrue(E['route'](100,.8,True)['review_possible'])


if __name__=='__main__':
    unittest.main()
