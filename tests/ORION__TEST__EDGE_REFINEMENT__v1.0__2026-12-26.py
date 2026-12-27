import json
import runpy
import unittest
from pathlib import Path

import numpy as np

S = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__EDGE_REFINEMENT__v1.0__2026-12-26.py'))


class Refinement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = S['study']()
        cls.rows = cls.d['runs']

    def test_replay(self):
        self.assertEqual(self.d,json.loads(S['OUT'].read_text()))

    def test_equal(self):
        for a,b in zip(self.rows[:16:2],self.rows[1:16:2]):
            self.assertEqual(a['addresses'],b['addresses'])
            self.assertEqual(a['reveals'],b['reveals'])
            self.assertEqual(a['samples'],262080)
            self.assertLess(b['wrong'],a['wrong'])

    def test_baseline(self):
        self.assertEqual(self.rows[0]['wrong'],800)
        self.assertEqual(self.rows[0]['missed'],44)
        self.assertEqual(self.rows[1]['writes'],0)

    def test_retarget(self):
        sorted_row,retain,swept = self.rows[9],self.rows[16],self.rows[17]
        for key in ('wrong','missed','mae','addresses'):
            self.assertEqual(sorted_row[key],retain[key])
        self.assertLess(retain['retarget'],sorted_row['retarget'])
        self.assertEqual(swept['retarget'],0)
        self.assertGreater(swept['writes'],0)

    def test_boundaries(self):
        tab = S['table']('cross',43,80,True)
        self.assertTrue(np.all(np.diff(tab,axis=1)>0))
        self.assertIsNotNone(S['lookup'](tab,-800,40))
        for x,y in ((801,0),(0,-41),(-801,40)):
            self.assertIsNone(S['lookup'](tab,x,y))
        self.assertEqual(self.d['outside_eye_frames'],80)
        self.assertEqual(self.d['first_outside'],67)

    def test_writes(self):
        for row in self.rows:
            self.assertEqual(sum(t[1] for t in row['timeline']),row['writes'])
            self.assertGreaterEqual(row['writes'],max(row['retarget'],row['rgb_changes']))
            self.assertLessEqual(row['writes'],row['retarget']+row['rgb_changes'])


if __name__=='__main__':
    unittest.main()
