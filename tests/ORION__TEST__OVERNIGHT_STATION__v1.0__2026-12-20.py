"""Regression checks for both sides of the night shift."""
import json
from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OVERNIGHT_STATION__v1.0__2026-12-20.py'))


class Overnight(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = M['study']()

    def test_replay(self):
        self.assertEqual(self.r,json.loads(M['OUT'].read_text()))
        self.assertEqual(len(self.r['week']),7)
        for r in self.r['week']:
            a = r['inbound']
            self.assertLessEqual(a['transfer'],140)
            self.assertGreaterEqual(a['transfer'],a['bridge']+15)
            self.assertLess(a['transfer'],a['charlie_home'])
            self.assertLessEqual(max(r['transfers']),380)
            self.assertLess(max(r['transfers']),r['delta_home'])

    def test_no_automatic_release(self):
        for key in ('approved','accept','release'):
            r = M['night'](3,8,**{key:(True,None,True)})
            self.assertNotIn('charlie_home',r['inbound'])
            self.assertNotIn('transfers',r)
        self.assertEqual(self.r['missing']['open_posts'],1)
        self.assertNotIn('delta_home',self.r['missing'])

    def test_routes(self):
        for kw in (dict(connected=False),dict(fault='hold'),dict(pickup=False)):
            self.assertNotIn('transfer',M['relief'](4,8,**kw))
        self.assertEqual(self.r['combined']['inbound']['missing'],1)

    def test_overlap(self):
        s = self.r['sweep']
        self.assertEqual(s['pickup']['punctual'],s['no_cover']['both'])
        self.assertEqual(s['pickup']['last_inbound'],131)
        self.assertEqual(s['pickup']['home'],100)
        self.assertGreater(s['local']['punctual'],s['pickup']['punctual'])
        self.assertEqual(s['stress']['both'],16)
        self.assertEqual(s['no_breakfast_pickup']['both'],0)

    def test_task(self):
        r = self.r['requests']
        self.assertEqual(r['pickup']['states'][0],'pending')
        self.assertEqual(r['pickup']['after_if_released'],30)
        self.assertEqual(r['fleet']['unposted_minutes'],0)
        self.assertIsNone(r['fleet']['after_if_released'])
        self.assertIsNone(r['combined']['unposted_minutes'])


if __name__=='__main__':
    unittest.main()
