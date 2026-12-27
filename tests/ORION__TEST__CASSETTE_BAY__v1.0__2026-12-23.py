import json
import runpy
import unittest
from pathlib import Path

H = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CASSETTE_BAY__v1.0__2026-12-23.py'))


class Bay(unittest.TestCase):
    def test_snapshot(self):
        d = H['study']()
        self.assertEqual(d,json.loads(H['OUT'].read_text()))
        self.assertEqual(d['masked'],[False,False,True,True,False,False])
        self.assertEqual([r['pending'] for r in d['monthly']],[7,17,27])

    def test_fit(self):
        cases = H['study']()['cases']
        for key in ('yaw','warm','shallow'):
            self.assertFalse(cases[key]['clear'])
        self.assertTrue(cases['reference']['clear'])
        self.assertTrue(cases['wider']['clear'])

    def test_path(self):
        for x,z in H['study']()['track']:
            if x>0:
                self.assertEqual(z,.46)
                self.assertGreater(z-H['SAG'],.30)
            self.assertLess(x+H['W']/2,1.7)
        self.assertEqual(H['track'](1),[1.1,.46])

    def test_release(self):
        decide = H['decision']
        for i in range(3):
            args=[True]*3
            args[i]=None
            self.assertEqual(decide(2,*args,[]),'hold')
        for i in range(5):
            checks=[True]*5
            checks[i]=False
            self.assertEqual(decide(5,True,True,True,checks),'unverified')
        self.assertEqual(decide(5,True,True,True,[True]*5),'eligible')


if __name__=='__main__':
    unittest.main()
