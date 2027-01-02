import json
import math
import runpy
import unittest
from pathlib import Path

V = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.py'))


class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = V['study']()

    def test_replay(self):
        self.assertEqual(self.d,json.loads(V['OUT'].read_text()))

    def test_shared(self):
        for k in ('offset','down'):
            self.assertLess(math.dist(self.d[k],self.d['bridge']),1e-9)
        x = self.d['bridge'][0]
        self.assertLess(V['clearance'](x,1.8),0)
        self.assertGreater(V['clearance'](x+.6,1.8),0)

    def test_access(self):
        self.assertAlmostEqual(self.d['walkway'],8.93326,places=4)
        self.assertLess(self.d['rail'][0],0)
        self.assertGreater(self.d['rail'][1],0)

    def test_budget(self):
        ordinary,shock = self.d['loads']
        self.assertEqual([ordinary[0]['writes'],shock[0]['writes']],[28379,30096])
        self.assertLess(shock[2]['station_MW'],18)
        self.assertGreater(shock[3]['station_MW'],18)
        self.assertGreater(self.d['preload_MW'],18)

    def test_fault(self):
        self.assertEqual(V['event'](42,'tray'),(False,False,True))
        self.assertEqual(V['event'](55,'near'),(False,True,True))
        self.assertEqual(V['event'](56,'near'),(True,True,True))
        self.assertEqual(self.d['failures']['blackout'],[14]*3)


if __name__=='__main__':
    unittest.main()
