import json
import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_RESCUE__v1.0__2026-12-17.py'))
data=M['study']()
trial=M['trial']


class Rescue(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_inhibited(self):
        for opts in (dict(structure=False),dict(haul=False,bypass=False),
                     dict(jam=True,team=False),dict(seal=None),dict(seal=False)):
            self.assertIsNone(trial(**opts)['finish'])

    def test_retry(self):
        self.assertEqual(trial(jam=True,retry=True)['finish']-trial(jam=True)['finish'],180)

    def test_paired(self):
        r=trial(paired=True)
        self.assertEqual(r['people'],12)
        self.assertEqual(r['finish'],1464)
        self.assertLess(trial(paired=True,retry=True,fraction=1)['margin'],0)

    def test_distance(self):
        for a,b in zip(data['sweep'],data['sweep'][1:]):
            self.assertLess(a['single'],b['single'])
            self.assertLess(a['paired'],b['paired'])

    def test_reserve(self):
        self.assertEqual(data['cases']['Short reserve']['margin'],-162)
        for r in data['cases'].values():
            self.assertEqual(r['events'],sorted(r['events'],key=lambda x:x[0]))


if __name__=='__main__':
    unittest.main()
