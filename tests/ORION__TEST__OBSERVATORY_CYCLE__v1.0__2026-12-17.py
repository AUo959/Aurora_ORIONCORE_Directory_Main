import json
from pathlib import Path
import runpy
import unittest

N = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OBSERVATORY_CYCLE__v1.0__2026-12-17.py'))
run = N['example']


class Cycle(unittest.TestCase):
    def test_no_auto_selection(self):
        for kw in [dict(choice=None),dict(authorized=None),dict(aurora=None),dict(ethics=False)]:
            case = run(**kw)
            self.assertIsNone(case['selected'])
            self.assertEqual(len(case['pending']),2)
            self.assertNotIn('minutes',case)
        case = run(choice=N['OPTIONS'][1], dissent=True)
        self.assertTrue(case['review']['dissent'])
        self.assertEqual(case['pending'],[N['OPTIONS'][0]])
        self.assertEqual(case['floor'],'not requested')

    def test_watch_is_separate(self):
        for kw in [dict(accept=None),dict(release=False),dict(qualified=False),dict(collar=False)]:
            case = run(**kw)
            self.assertIsNone(case['transfer'])
            self.assertEqual(case['minutes']['uncovered'],40)
            self.assertNotIn('options',case)
        self.assertEqual(run(accept=None,cover=0)['minutes']['uncovered'],60)
        self.assertEqual(run()['owner'],N['H']['XO'])

    def test_context(self):
        for kw in [dict(note=False),dict(checked=False),dict(relay=False),
                   dict(revision=('terrain-A',16)),dict(revision=('other',17)),dict(mode='edit')]:
            case = run(**kw)
            self.assertEqual(case['transfer'],360)
            self.assertEqual(case['minutes']['technical hold'],60)
            back = run(method='fallback', **kw)
            self.assertEqual(back['transfer'],370)
            self.assertEqual(back['minutes'],{'observed':120})

    def test_boundary(self):
        for method,limit in [('note',21),('live',11)]:
            self.assertEqual(run(method=method,delay=limit)['transfer'],380)
            self.assertIsNone(run(method=method,delay=limit+1)['transfer'])

    def test_archive(self):
        gap = run(missing=(0,))
        self.assertEqual(gap['through'],-1)
        self.assertEqual(gap['minutes'],{'observed':120})
        self.assertFalse(gap['review_complete'])
        mismatch = run(mismatch=(1,))
        self.assertEqual(mismatch['through'],1)
        self.assertEqual(mismatch['minutes']['bearing hold'],60)
        self.assertEqual(mismatch['floor'],'deferred')

    def test_floor(self):
        self.assertEqual(run()['floor'],'sample complete')
        self.assertEqual(run(path='split')['floor'],'detail unavailable')
        self.assertEqual(run(path='cross')['floor'],'stop')
        self.assertEqual(run()['revision'],run(path='split')['revision'])

    def test_report(self):
        data = N['study']()
        self.assertEqual(data,json.loads(N['OUT'].read_text()))
        for r in data['cases'].values():
            self.assertEqual(sum(r['minutes'].values()),120)
            self.assertNotIn('participants',r)
        self.assertEqual(len(data['queue_minutes_0_to_30']),6)


if __name__=='__main__':
    unittest.main()
