import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
app = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.py'))
data = json.loads(app['RESULT'].read_text())
at, change = app['at'], app['succession']
carmen, marcus = 'ORION.ENTITY.0005', 'ORION.ENTITY.0026'


class History(unittest.TestCase):
    @unittest.skipUnless(all(p.is_dir() for p in app['prior']['DIRS'].values()), 'set CANONREC and CLOUDBANK')
    def test_replay(self):
        self.assertEqual(app['compile_history'](), data)

    def test_stale_assignments(self):
        rows = [a for m in data['mission_records'] for a in m['assignments']]
        self.assertEqual({a['reference'] for a in rows if a['entity'] == carmen},
                         {'ENG_RIVAS_002', 'LOG_RIVAS_003'})
        self.assertTrue(all(a['presence'] is None for a in rows))
        self.assertIsNone(data['rivas']['turnover_time'])
        self.assertIsNone(data['active_human_complement'])

    def test_estimates(self):
        entries = data['estimate_intersections']
        self.assertEqual({i['entity']: i['estimated_overlap_minutes'] for i in entries},
                         {carmen: 150, marcus: 720})
        self.assertTrue(all(i['actual_overlap'] is None for i in entries))

    def test_late_evidence_and_expiry(self):
        records = [(carmen, 'presence', 'A', 0, 10, 0, 'fixture'),
                   (carmen, 'presence', 'B', 10, 20, 14, 'delayed')]
        self.assertEqual(at(records, carmen, 'presence', 9, 19)['value'], 'A')
        self.assertIsNone(at(records, carmen, 'presence', 10, 13)['value'])
        self.assertEqual(at(records, carmen, 'presence', 10, 14)['value'], 'B')
        stale = at(records, carmen, 'presence', 20, 20)
        self.assertIsNone(stale['value'])
        self.assertEqual(stale['last_supported_values'], ['B'])
        self.assertEqual(stale['last_supported_minute'], 19)

    def test_conflicts_and_future(self):
        r = [(marcus, 'presence', x, 0, 20, 0, 'fixture') for x in 'AB']
        self.assertTrue(at(r, marcus, 'presence', 2, 2)['conflict'])
        self.assertIsNone(at(r[::-1], marcus, 'presence', 2, 2)['value'])
        self.assertIsNone(at(r[:1], marcus, 'presence', 3, 2)['value'])
        with self.assertRaises(ValueError):
            at([(marcus, 'presence', 'A', 0, None, 0, 'fixture')], marcus, 'presence', 1, 1)

    def test_acting_and_tenure(self):
        r = [('post', 'holder', carmen, 0, 100, 0, 'fixture'),
             ('post', 'acting', marcus, 1, 10, 1, 'fixture')]
        self.assertEqual(at(r, 'post', 'acting', 4, 4)['value'], marcus)
        self.assertEqual(at(r, 'post', 'holder', 4, 4)['value'], carmen)
        self.assertIsNone(at(r, carmen, 'presence', 4, 4)['value'])
        self.assertIsNone(at(r, marcus, 'qualified', 4, 4)['value'])

    def test_succession(self):
        for n, label in [(9, 'overlap_review'), (10, 'adjacent_candidate'), (11, 'gap_review')]:
            self.assertEqual(change(('p', marcus, n, 20), ('p', carmen, 0, 10)), label)
        self.assertEqual(len(data['disputed_posts']), 5)
        self.assertEqual(data['proven_successions'], [])

    def test_record_dates(self):
        self.assertEqual([r['identifier'] for r in data['qin_identifiers']], ['ENG_010', 'SIM_002'])
        self.assertIsNone(data['rivers']['appointment_date'])
        self.assertEqual(len({e['vessel'] for e in data['fleet_milestones']}), 9)


if __name__ == '__main__':
    unittest.main()
