import json
import runpy
import unittest
from pathlib import Path

A = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__LIVING_RESEARCH_STATION__v1.0__2026-12-17.py'))
data = A['study']()
cases = data['cases']
base = cases['Protected']


class ResearchDay(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(A['OUT'].read_text()), data)
        self.assertEqual(A['VIEW'].read_text(), A['render'](data)+'\n')

    def test_one_activity(self):
        self.assertEqual(len(data['occupancy']),24)
        for hour in data['occupancy']:
            self.assertEqual(sum(hour.values()),data['fixture_count'])

    def test_roster(self):
        self.assertEqual(data['owner'],A['C']['XO'])
        with self.assertRaises(PermissionError):
            A['C']['issue'](A['N']['H']['CO'])
        self.assertTrue(base['observation']['review']['dissent'])

    def test_clock(self):
        for case in cases.values():
            p = case['research']
            self.assertEqual(sum(p['minutes'].values()),120)
            self.assertEqual(p['reviewed']+p['unread'],3)
            last = 480
            for start,end,_ in p['blocks']:
                self.assertGreaterEqual(start,last)
                self.assertLessEqual(end,690)
                last = end
            if p['observed']<120:
                self.assertNotIn('active_wars',p)

    def test_transfer(self):
        self.assertEqual(base['observation']['transfer'],max(base['morning']['transfers']))
        for k in ('No acknowledgment','Unverified relief','Collar closed','Late arrival'):
            self.assertIsNone(cases[k]['observation']['transfer'])
            self.assertEqual(cases[k]['research']['observed'],0)

    def test_context(self):
        for k in ('Missing receipt','Stale handoff'):
            self.assertIsNotNone(cases[k]['observation']['transfer'])
            self.assertEqual(cases[k]['research']['observed'],0)
        self.assertEqual(cases['Live explanation']['observation']['transfer'],375)
        self.assertEqual(cases['No clearance']['research']['reviewed'],0)

    def test_floor(self):
        self.assertEqual(cases['Floor crossing']['observation']['floor'],'stop')
        self.assertEqual(cases['Floor crossing']['research'],base['research'])

    def test_policy(self):
        for k in ('Conflicting briefing','Interruptions'):
            self.assertEqual(cases[k]['research']['observed'],90)
        self.assertEqual(cases['Cancelled briefing']['research']['observed'],120)
        self.assertEqual(base['research']['active_wars'],[0,5])
        self.assertEqual(base['research']['unread'],1)
        self.assertEqual(cases['No review']['research']['unread'],3)

    def test_personal_time(self):
        for k,v in cases.items():
            for event in v['shared']:
                self.assertEqual(set(event),{'room','hour','activity'})
            if k not in ('Screen fixture','Lounge cancellation'):
                self.assertEqual(v['shared'],base['shared'])
        self.assertFalse(any(e['hour']==20 for e in cases['Lounge cancellation']['shared']))

    def test_sensitivity(self):
        self.assertGreater(data['sweep']['note']['complete'],data['sweep']['fallback']['complete'])


if __name__ == '__main__':
    unittest.main()
