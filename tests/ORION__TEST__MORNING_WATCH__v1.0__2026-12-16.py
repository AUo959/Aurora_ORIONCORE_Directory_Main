import json
from pathlib import Path
import runpy
import unittest

app = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MORNING_WATCH__v1.0__2026-12-16.py'))
issue, run, xo = app['issue'],app['morning'],app['XO']
base = issue(xo)
data = json.loads(app['RESULT'].read_text())


class Morning(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(app['study'](),data)

    def test_roster(self):
        self.assertEqual(xo,'ORION.ENTITY.0008')
        with self.assertRaises(PermissionError):
            issue('ORION.ENTITY.0001',base)
        with self.assertRaises(ValueError):
            issue(xo,base,shifts={})
        slots = dict(base[-1]['slots'])
        a,b = [next(k for k,v in slots.items() if v==s) for s in ('Alpha','Bravo')]
        slots[a],slots[b] = slots[b],slots[a]
        revised = issue(xo,base,shifts=slots)
        self.assertEqual(revised[:-1],base)
        self.assertNotEqual(revised[-1]['slots'],base[-1]['slots'])

    def test_off_watch(self):
        for key in app['SHIFTS']:
            start = app['FREE'][key]
            self.assertLessEqual(start+120,1440)
            for pair in (app['SHIFTS'][key]['sleep'],app['SHIFTS'][key]['work']):
                self.assertTrue(set(range(start,start+120)).isdisjoint(
                    {n%1440 for n in range(pair[0]*60,pair[1]*60)}))
        with self.assertRaises(ValueError):
            issue(xo,base,cover=500)

    def test_cancellation(self):
        a = run(base,connected=True)
        b = run(issue(xo,base,briefing=False),connected=True)
        self.assertEqual(b,dict(a,briefing='cancelled',prep_and_meeting_person_minutes=0))
        self.assertEqual(a['prep_and_meeting_person_minutes'],135)

    def test_no_automatic_acceptance(self):
        self.assertEqual(run(base)['uncovered'],3)
        self.assertEqual(run(base,connected=True)["uncovered"],3)
        for reply in (False,None):
            row = run(base,connected=True,confirmations=(True,reply,True))
            self.assertEqual(row['uncovered'],1)

    def test_social(self):
        cases = data['cases']
        self.assertTrue(0<cases['proposed']['shared_pause_runs']<100)
        self.assertEqual(cases['no_pause']['shared_pause_runs'],0)
        self.assertNotIn('ORION.ENTITY',str(data))

    def test_contention(self):
        cases = data['cases']
        self.assertEqual(cases['regular']['all_covered'],0)
        self.assertLess(cases['proposed']['all_covered'],cases['more_wash']['all_covered'])
        self.assertEqual(data['flexible_late_runs'],0)


if __name__ == '__main__':
    unittest.main()
