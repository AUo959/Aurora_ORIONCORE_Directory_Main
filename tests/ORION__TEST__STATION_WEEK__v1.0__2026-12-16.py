import json
from pathlib import Path
import runpy
import unittest

F = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__STATION_WEEK__v1.0__2026-12-16.py'))
R = F['study']()


class Week(unittest.TestCase):
    def test_xo(self):
        with self.assertRaises(PermissionError):
            list(F['roster']('archy',True,False))
        off = [x for _,x in F['roster'](F['C']['XO'],True,False)]
        self.assertEqual(len(set.union(*off)),42)
        self.assertEqual(sum(map(len,off)),42)

    def test_clock(self):
        self.assertTrue(all(len(s['hours'])==168 for s in F['life']()['state'].values()))
        self.assertGreater(R['debt'][-1],R['debt'][0])
        self.assertEqual(len(set(R['earlier_sleep'])),1)
        self.assertEqual(R['overlap'],[120,90])

    def test_queue(self):
        for case,end in zip(('baseline','leave','absence','one_spare','two_spares'),
                            (0,10,12,2,0)):
            self.assertEqual(R[case]['days'][-1]['backlog'],end)

    def test_companions(self):
        self.assertEqual(R['baseline']['replies'],dict.fromkeys(F['ROLES'],168))
        self.assertEqual(R['disruption']['through'],99)
        self.assertEqual(R['disruption']['archived'],167)
        self.assertEqual(R['disruption']['flags'],
                         dict(oppy=1,starling_au=1,archy=1,riverthread_808=68))
        self.assertEqual(R['disruption']['days'][3]['uncovered'],1)
        self.assertEqual(R['absence']['days'][3]['uncovered'],0)

    def test_bearing_wrap(self):
        check = F['check']
        self.assertTrue(check(0,359.99,.01,True,True,-1)[1]['oppy'])
        self.assertFalse(check(0,None,.01,True,True,-1)[1]['oppy'])
        self.assertFalse(check(0,1,1,None,True,-1)[1]['starling_au'])

    def test_privacy(self):
        for value in ('private-synthetic','declined',None,True,{'mood':3}):
            with self.assertRaises(ValueError):
                F['morale'](value)
        self.assertEqual(R['morale'][0]['morale'],'unknown')
        for p in F['B']['CREW']:
            self.assertNotIn(p['name'],json.dumps(R))
        self.assertNotIn('liora',F['LINES'])

    def test_replay(self):
        expected = json.loads(F['RESULT'].read_text())
        if not F['D']['PORT']:
            expected['social'] = None
        self.assertEqual(expected,R)


if __name__=='__main__':
    unittest.main()
