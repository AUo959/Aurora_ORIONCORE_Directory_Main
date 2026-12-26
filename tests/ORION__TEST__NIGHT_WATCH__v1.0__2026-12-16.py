import json
from pathlib import Path
import runpy
import unittest

E = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__NIGHT_WATCH__v1.0__2026-12-16.py'))
plan,rows = E['night']()
access = E['opportunity']
result = E['study']()


class Night(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(result,json.loads(E['RESULT'].read_text()))

    def test_distribution(self):
        self.assertEqual(plan['owner'],E['C']['XO'])
        for h,r in result['hourly'].items():
            self.assertEqual(sum(r.values()),42)
            self.assertEqual(r['on_shift'],5 if int(h)<6 else 16)

    def test_continuity(self):
        self.assertEqual(access(rows)['continuous'],30)
        self.assertEqual(access(rows)['usable'],0)
        self.assertEqual(access(rows,move=True)['usable'],60)
        self.assertEqual(rows,E['night']()[1])

    def test_capacity(self):
        self.assertFalse(access(rows,True,5)['feasible'])
        self.assertTrue(access(rows,True,6)['feasible'])
        self.assertEqual(access(rows,True,exercise=0)['exercise_slots'],0)

    def test_late(self):
        self.assertEqual(access(rows,True,delay=10)['usable'],50)
        self.assertEqual(access(rows,True,travel=50)['usable'],0)

    def test_relief(self):
        for k in ('missing','closed','regular'):
            self.assertEqual(result['relief'][k]['complete'],0)
        self.assertEqual(result['relief']['pickup']['complete'],85)

    def test_privacy(self):
        for p in E['B']['CREW']:
            self.assertNotIn(p['name'],json.dumps(result))


if __name__=='__main__':
    unittest.main()
