import json
import runpy
import unittest
from pathlib import Path

from orion_design_replay import difference

L = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__WALL_SECTION__v1.0__2026-12-24.py'))


class Section(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = L['study']()

    def test_replay(self):
        self.assertEqual(difference(json.loads(json.dumps(self.d)),json.loads(L['OUT'].read_text())),'')

    def test_gap(self):
        self.assertEqual([v['beyond_14'] for v in self.d['air_gap']],[0,0,0,52920,52920])

    def test_mask(self):
        self.assertEqual(self.d['missing_with_passive_face'],15435)
        self.assertEqual(self.d['missing_with_independent_750'],0)
        self.assertEqual(self.d['full_face_uncovered_mm'],238)

    def test_clearance(self):
        self.assertTrue(self.d['fit'][4]['passes'])
        self.assertFalse(self.d['fit'][5]['passes'])

    def test_flow(self):
        self.assertEqual([v['rise_K'] for v in self.d['loads']],[5,10,None]*4)
        self.assertAlmostEqual(self.d['loads'][-3]['current_A'],12.5)

    def test_boundaries(self):
        cases = self.d['cases']
        for case in ('leak','unbounded_bright','failed_exclusion'):
            self.assertFalse(any(cases[case].values()))
        for case in ('jam','isolation_unknown','unrestrained'):
            self.assertFalse(cases[case]['pull_candidate'])
        self.assertFalse(cases['lost_clock']['adjacent_candidate'])
        self.assertFalse(cases['no_science']['adjacent_candidate'])

    def test_return(self):
        args = dict(captured=True,isolated=False,clear=True,remaining_verified=True,
                    science=True,contained=True,excluded=True)
        for checks in ([],[True]*4,[True]*4+[None],[True]*5):
            self.assertEqual(L['screen'](**args,checks=checks)['return_review'],checks==[True]*5)


if __name__=='__main__':
    unittest.main()
