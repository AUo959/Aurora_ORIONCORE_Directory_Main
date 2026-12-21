"""10B capacity checks. No credentials or assignments issued."""
import json
from collections import Counter
from pathlib import Path
import runpy
import unittest

B = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OPERATIONAL_COMPLEMENT__v1.0__2026-12-20.py'))


class Complement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = B['study']()

    def test_source(self):
        self.assertEqual(self.r,json.loads(B['OUT'].read_text()))
        self.assertEqual(self.r['research']['estimated_minutes'],30)
        self.assertEqual(self.r['spare_if_102_held'],10)
        self.assertEqual(self.r['command'],{'4':[4,10],'5':[0,4],'6':[0,0]})

    def test_release(self):
        with self.assertRaises(PermissionError):
            B['F']['D']['proposal'](B['N']['H']['CO'],B['F']['D']['FREE'])
        for (plan,off),slots in zip(B['F']['roster'](B['N']['H']['XO'],True,True),
                                    B['schedule'](True,True),strict=True):
            self.assertFalse(set(slots) & (off | B['J']['FLEET']))
            self.assertTrue(slots.items() <= dict(plan['slots']).items())
        self.assertFalse(B['J']['B']['eligible']('Alpha',360,345,840,approved=False))

    def test_minimum(self):
        for row in self.r['cases'].values():
            for policy,limit in [('same_night',0),('carry_two',2)]:
                r = row[policy]
                slots = r['slots']
                counts = Counter(i for night in slots for i in night)
                self.assertTrue(all(len(set(s))==len(s) for s in slots))
                self.assertLessEqual(max(counts.values()),6)
                self.assertEqual(len(counts),r['pool'])
                self.assertEqual(sum(counts.values()),r['shifts'])
                self.assertTrue(all(day['short']==0 and day['backlog']<=limit for day in r['trace']))
                self.assertEqual(r['trace'][-1]['backlog'],0)
                # Independent upper bound on service by any smaller pool.
                queue = 0
                for count,need in zip(row['delta'],row['units']):
                    available = count+r['pool']-1-row['posts']
                    if available<0:
                        break
                    queue = max(0,queue+need-2*available)
                    if queue>limit:
                        break
                else:
                    self.assertTrue(queue or 2*(sum(row['delta'])+6*(r['pool']-1)
                                                  -7*row['posts'])<sum(row['units']))

    def test_shortage(self):
        cases = self.r['cases']
        self.assertEqual(cases['leave']['unassisted'][-1]['backlog'],10)
        self.assertEqual(cases['combined']['unassisted'][2]['short'],1)
        self.assertEqual(cases['combined']['carry_two']['pool'],2)
        self.assertEqual(cases['loaded']['carry_two']['pool'],3)
        self.assertEqual(B['solve']([5]*7,[4]*7,3,0)['pool'],0)

    def test_science(self):
        rows = self.r["science_windows"]
        self.assertEqual([r["day"] for r in rows if not r["on_shift"]],[1])
        self.assertEqual([r["day"] for r in rows if not r["independent"]],[1,3,6])

    def test_travel(self):
        note,live = self.r['travel']['Maintenance']
        self.assertIsNone(live)
        self.assertEqual(note['home'],399)
        self.assertGreater(note['until_sleep'],120)
        self.assertEqual(note['until_next_start']-note['until_sleep'],480)


if __name__=='__main__':
    unittest.main()
