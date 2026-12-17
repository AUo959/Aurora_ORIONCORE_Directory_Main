import json
from pathlib import Path
import runpy
import unittest

J = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__WORKING_COMPLEMENT__v1.0__2026-12-16.py'))
rotate = J['rotation']


class Complement(unittest.TestCase):
    def test_watch_capacity(self):
        self.assertEqual(rotate(4)['unfilled'],4)
        for pool in (5,6):
            for absent in range(pool):
                case = rotate(pool,[absent])
                self.assertEqual(case['unfilled'],4 if pool==5 else 0)
                for row in case['schedule']:
                    people = [x for x in row if x is not None]
                    self.assertEqual(len(people),len(set(people)))
                    self.assertNotIn(absent,people)
                self.assertLessEqual(max(case['loads']),6)

    def test_week_boundary(self):
        result = rotate(5)
        self.assertEqual(result['unfilled'],0)
        self.assertEqual(sum(result['loads']),28)
        self.assertEqual(result['min_break_minutes'],1065)
        self.assertEqual(result['max_duty_minutes'],2250)
        self.assertEqual(rotate(5,overlap=30)['min_break_minutes'],1050)

    def test_absence(self):
        self.assertEqual(J['trial']()['neither_senior'],[])
        self.assertEqual(J['trial'](True)['neither_senior'],[2])
        self.assertEqual(J['trial'](True,True)['delta_distinct_post_deficit'],4)
        self.assertEqual(len(J['FLEET']),5)
        self.assertGreater(J['trial'](True,True,True)['delta_distinct_post_deficit'],4)

    def test_no_authority_inferred(self):
        self.assertFalse(J['B']['eligible']('Delta',300,120,360,approved=False))
        self.assertIsNone(J['study']()['occupancy'])

    def test_replay(self):
        self.assertEqual(J['study'](),json.loads(J['RESULT'].read_text()))


if __name__=='__main__':
    unittest.main()
