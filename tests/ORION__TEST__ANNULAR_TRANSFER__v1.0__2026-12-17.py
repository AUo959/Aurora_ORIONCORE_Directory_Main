import json
import math
from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ANNULAR_TRANSFER__v1.0__2026-12-17.py'))
data=M['study']()


class Indexing(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_deadline(self):
        self.assertEqual(M['exchange'](45,30)['ends'],[75,75])
        self.assertEqual(M['exchange'](46,30)['ends'],[105,105])
        self.assertEqual(M['exchange'](46,30,policy='split')['ends'],[105,75])

    def test_alignment(self):
        for ramp in (10,15,20,30):
            for dwell in range(121):
                f=M['exchange'](dwell,dwell,ramp)['ends'][0]
                self.assertGreaterEqual(f-2*ramp,dwell)
                angle,speed=M['motion'](f,ramp,f)
                self.assertAlmostEqual(math.cos(angle-M['W']*f),1)
                self.assertAlmostEqual(speed,M['W'])
                self.assertEqual(M['motion'](ramp,ramp,f)[1],0)

    def test_conjunction(self):
        for cases in data['cases'].values():
            for r in cases:
                if r['collision'] is not None:
                    a,b=[M['motion'](r['collision'],r['ramp'],f)[0] for f in r['ends']]
                    self.assertAlmostEqual(math.cos(a-b),-1)

    def test_hold(self):
        self.assertEqual(M['exchange'](None,30)['ends'],[None,None])
        self.assertEqual(M['exchange'](None,30,policy='split')['ends'],[None,75])


if __name__=='__main__':
    unittest.main()
