import json
import runpy
import unittest
from pathlib import Path

Z = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__RESEARCH_COMMUNITY__v1.0__2026-12-17.py'))
data = Z['study']()
rows = list(Z['Y']['ledger']('mixed'))


class Community(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(json.loads(Z['OUT'].read_text()),data)
        self.assertEqual(Z['VIEW'].read_text(),Z['render'](data)+'\n')

    def test_isolation(self):
        prior = json.loads(Z['Y']['OUT'].read_text())
        for name,v in data.items():
            for desk,events in v['isolated']['logs'].items():
                self.assertEqual([e['action'] for e in events],
                                 [e['state'] for e in prior[name]['paired'][desk]])
            self.assertEqual(v['isolated']['totals']['contrasts'],0)

    def test_prefix(self):
        for mode,full in data['mixed'].items():
            for day in range(1,13):
                early = Z['run'](rows[:day],mode)
                for k,events in early['logs'].items():
                    self.assertEqual(events,full['logs'][k][:day])

    def test_joint_evidence(self):
        event = data['mixed']['exchange']['logs']['transport'][5]
        self.assertEqual((event['cut'],event['source'],event['day']),(4,5,6))
        self.assertEqual(event['contrasts'],[dict(days=[1,4],fixed=dict(arrivals=6,backlog=0),
                                                   varying='unmet',values=[24,12])])

    def test_access(self):
        for desk in ('trade','volume'):
            self.assertFalse(any(e['action']=='review' for e in data['late']['one reader']['logs'][desk]))

    def test_cost_and_causality(self):
        for v in data.values():
            for mode,r in v.items():
                for role,log in r['logs'].items():
                    self.assertEqual([e['day'] for e in log],list(range(1,13)))
                    receipts = set()
                    for e in log:
                        if e['action']=='review':
                            source = e['author'],e['source']
                            self.assertNotIn(source,receipts)
                            receipts.add(source)
                            self.assertLessEqual(e['source']+Z['CASES'][mode],e['day'])
                            self.assertEqual(r['logs'][e['author']][e['source']-1]['action'],'send')

    def test_unmatched(self):
        note = dict(author='trade',sent=5,arrival=6,cut=4,
                    series=dict(backlog=[99]*4,unmet=[0]*4))
        for day in (5,6):
            with self.assertRaises(ValueError):
                Z['read']('transport',rows,note,day)

    def test_inheritance(self):
        case = data['mixed']['exchange']
        self.assertEqual(case['logs']['trade'][6]['follow'],'repeat in P6')
        self.assertEqual(case['totals']['rescued'],1)

    def test_protection(self):
        for v in data.values():
            self.assertEqual(v['isolated']['totals']['completed'],v['protected']['totals']['completed'])
            for role,events in v['limited']['logs'].items():
                self.assertLessEqual(sum(e['action']=='send' for e in events),1)


if __name__ == '__main__':
    unittest.main()
