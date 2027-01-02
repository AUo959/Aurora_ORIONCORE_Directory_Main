import json
import runpy
import unittest
from pathlib import Path

T = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OPTICAL_BUDGET__v1.0__2027-01-02.py'))


class Budget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = T['study']()
        cls.rows = cls.d['runs']

    def test_replay(self):
        self.assertEqual(self.d,json.loads(T['OUT'].read_text()))

    def test_cap(self):
        for r in self.rows:
            self.assertEqual(r['addresses'],45360)
            self.assertEqual(r['timeline'][0][0],0)
            self.assertLessEqual(max(x[0] for x in r['timeline']),r['cap'])
            self.assertLessEqual(r['station_MW'],18)

    def test_accounting(self):
        for r in self.rows:
            self.assertEqual(r['shown']+r['missing'],262080)
            self.assertEqual(r['immediate']+r['delayed']+r['unresolved'],r['reveals'])
            self.assertEqual(sum(x[2] for x in r['timeline']),r['missing'])

    def test_baseline(self):
        self.assertEqual(self.rows[2]['wrong'],2041)
        self.assertEqual(self.rows[2]['writes'],19654)
        self.assertEqual(self.rows[2]['immediate'],391)

    def test_saturation(self):
        self.assertGreater(self.rows[4]['missing'],0)
        self.assertEqual(self.rows[6]['missing'],0)
        self.assertEqual(self.rows[10]['writes'],0)

    def test_extension(self):
        self.assertEqual([r['outside'] for r in self.rows[-4:]],[57600,57600,0,0])


if __name__=='__main__':
    unittest.main()
