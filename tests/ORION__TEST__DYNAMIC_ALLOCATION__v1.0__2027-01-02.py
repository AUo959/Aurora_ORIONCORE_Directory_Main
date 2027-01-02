import json
import runpy
import unittest
from pathlib import Path

U = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__DYNAMIC_ALLOCATION__v1.0__2027-01-02.py'))


class Allocation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = U['study']()
        cls.r = cls.d['runs']

    def test_replay(self):
        self.assertEqual(self.d,json.loads(U['OUT'].read_text()))

    def test_budget(self):
        for r in self.r:
            self.assertEqual(r['addresses'],45360)
            self.assertTrue(all(t[1]+t[2]<=t[0] for t in r['log']))
            self.assertEqual(r['writes'],sum(t[1]+t[2] for t in r['log']))

    def test_reference(self):
        self.assertEqual(self.r[0]['outside'],57600)
        self.assertEqual(self.r[1]['wrong'],2417)

    def test_coverage(self):
        for r in self.r:
            if r['moves']:
                self.assertEqual(r['moves'],8640)
                self.assertEqual({t[3] for t in r['log']},{800,900,1000})
        self.assertEqual(self.r[8]['outside'],0)
        self.assertGreater(self.r[10]['outside'],0)

    def test_recovery(self):
        self.assertLess(self.r[8]['clear'],self.r[7]['clear'])
        self.assertLess(self.r[8]['missing'],self.r[7]['missing'])

    def test_accounting(self):
        for r in self.r:
            self.assertEqual(r['immediate']+r['delayed']+r['unresolved'],r['reveals'])
            self.assertTrue(all(t[5]<=t[6] and t[6]+t[7]<=2880 for t in r['log']))


if __name__=='__main__':
    unittest.main()
