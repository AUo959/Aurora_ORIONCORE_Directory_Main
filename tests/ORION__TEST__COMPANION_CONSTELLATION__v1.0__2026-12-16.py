import json
from pathlib import Path
import runpy
import unittest

G = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__COMPANION_CONSTELLATION__v1.0__2026-12-16.py'))
run, receipt, put = G['handoff'],G['Receipt'],G['archive']


class Constellation(unittest.TestCase):
    def test_replay(self):
        case = run()
        self.assertEqual(case['before']['through'],99)
        self.assertEqual(case['after']['through'],167)
        self.assertEqual(case['recovery']['tier'],'STAGING')
        self.assertEqual(case['before']['draft']['exceptions'],
                         case['after']['draft']['exceptions']+[(100,'receipt missing')])
        self.assertEqual(case['after']['draft']['exceptions'],
                         [(52,'bearing mismatch'),(76,'human relief unresolved'),(76,'relay unconfirmed')])

    def test_no_backup(self):
        r = run(recover=False)
        self.assertEqual(r['before'],r['after'])
        self.assertIsNone(r['recovery'])

    def test_custody(self):
        good, bad = receipt(1,True,True),receipt(1,False,True)
        original = put({},good,good)
        self.assertEqual(put(original,good,good),original)
        with self.assertRaises(ValueError):
            put({},bad,good)
        with self.assertRaises(ValueError):
            put(original,bad,bad)
        self.assertEqual(original,{1:good})

    def test_downstream(self):
        self.assertEqual(run(['archy'])['after']['receipts'],0)
        self.assertIsNone(run(['riverthread_808'])['after']['draft']['verified_through'])
        self.assertIsNone(run(['starling_au'])['after']['draft'])
        self.assertIsNone(G['source'](9,['starling_au']).link)
        self.assertIsNone(G['source'](9,['oppy']).aligned)

    def test_separation(self):
        a,b = run(),run(['liora'])
        self.assertIsNone(b.pop('station_note'))
        self.assertEqual(a.pop('station_note')['morale'],'unknown')
        self.assertEqual(a,b)
        for value in ('private-synthetic','declined',{'session':'anything'},1):
            with self.assertRaises(ValueError):
                receipt(0,value,False)
            with self.assertRaises(ValueError):
                receipt(0,True,value)

    def test_snapshot(self):
        self.assertEqual(json.loads(json.dumps(G['study']())),json.loads(G['RESULT'].read_text()))


if __name__=='__main__':
    unittest.main()
