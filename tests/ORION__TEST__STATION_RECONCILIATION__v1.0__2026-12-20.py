"""10A offline regression. Uses the 8M companion checkouts."""
import json
import runpy
from pathlib import Path
import unittest

A = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__STATION_RECONCILIATION__v1.0__2026-12-20.py'))


class Week(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = A['study']()

    def test_saved(self):
        self.assertEqual(self.r,json.loads(A['OUT'].read_text()))

    def test_duty(self):
        days = self.r['week']['days']
        self.assertEqual(len(days),7)
        self.assertTrue(all(d['fits'] and not d['on_leave'] for d in days))
        self.assertEqual([d['backlog'] for d in days],[2,4,6,8,10,10,10])
        self.assertEqual(self.r['disrupted']['days'][3]['uncovered'],1)
        self.assertEqual(self.r['disrupted']['through'],99)

    def test_relief(self):
        for checked,limit in [(True,21),(False,11)]:
            for seconds in (0,1):
                case = dict(held=0,waiting=0,worst=240+limit*60+seconds)
                self.assertEqual(A['probe'](case,checked)['complete'],seconds==0)
        note,live = self.r['traffic']['Maintenance']
        self.assertEqual(note['transfer'],375)
        self.assertIsNone(live['transfer'])
        self.assertFalse(self.r['no_ack']['complete'])
        self.assertTrue(all(r['transfer'] is None for r in self.r['traffic']['No recovery']))

    def test_physical(self):
        self.assertEqual(self.r['wheel_spare'],{'60':0,'72':-12})
        self.assertEqual(self.r['linked'],[112,84,0])
        for result in self.r['thermal'].values():
            self.assertEqual(len(result['daily_peak_sample_K']),7)
            self.assertLess(result['peak_K'],305)
            self.assertLess(abs(result['residual_kJ']),.001)
            self.assertGreater(result['bus_kW'],0)


if __name__=='__main__':
    unittest.main()
