import json
import runpy
import unittest
from pathlib import Path

Y = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__RESEARCH_PRIORITIES__v1.0__2026-12-17.py'))
data = Y['study']()
run = Y['research']


class Priorities(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(Y['OUT'].read_text()), data)
        self.assertEqual(Y['VIEW'].read_text(), Y['render'](data)+'\n')

    def test_no_future(self):
        rows = list(Y['ledger']('mixed'))
        series = [dict(a=r['arrivals'],b=r['backlog']) for r in rows]
        for n in range(1,13):
            self.assertEqual(run(series[:n]),run(series)[:n])

    def test_quiet(self):
        self.assertEqual(run([dict(a=3)]*12)[-1]['state'],'quiet')

    def test_access(self):
        for v in data.values():
            for role,events in v['single'].items():
                for e in events:
                    self.assertEqual(list(e['observed']),[Y['ACCESS'][role][0]])

    def test_backlog(self):
        events = data['mixed']['paired']['transport']
        self.assertEqual(events[6]['state'],'abandoned')
        self.assertEqual(events[11]['previous'],dict(day=7,result='abandoned'))
        self.assertEqual(events[11]['question'],events[3]['question'])

    def test_disproof(self):
        for role in ('volume','transport'):
            self.assertEqual(data['mixed']['paired'][role][8]['state'],'counterexample')

    def test_duty(self):
        for v in data.values():
            for events in v['duty surge'].values():
                self.assertEqual(sum(e['work'] for e in events[4:6]),0)

    def test_memory_changes_selection_on_synthetic_recurrence(self):
        idle = [dict(alpha=0,beta=0)]*3
        pair = dict(alpha=2,beta=1)
        stream = idle+[pair,dict(alpha=2,beta=0)]+idle+[pair]
        saved, fresh = run(stream),run(stream,archive=False)
        self.assertEqual(saved[4]['state'],'counterexample')
        self.assertEqual(saved[-1]['deferred'],fresh[-1]['question'])
        self.assertNotEqual(saved[-1]['question'],fresh[-1]['question'])

    def test_open_at_end(self):
        self.assertEqual(run([dict(a=x) for x in (1,1,1,9)])[-1]['state'],'opened')

    def test_research_budget(self):
        for v in data.values():
            for case in v.values():
                for events in case.values():
                    self.assertTrue(all(e['work'] in (0,1) for e in events))


if __name__ == '__main__':
    unittest.main()
