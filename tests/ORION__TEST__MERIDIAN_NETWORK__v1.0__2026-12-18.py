import json
from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_NETWORK__v1.0__2026-12-18.py'))
data=M['study']()
reserve=M['reserve']


class Network(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_isolation(self):
        for k in ('Core threshold','Engineering'):
            self.assertIsNone(data['cargo'][k])
        for k in ('MCP crew lock','Walking floor','Observatory deck'):
            self.assertIsNone(data['restricted'][k])
        self.assertGreater(data['backup']['Observatory deck'],data['trial']['Observatory deck'])

    def test_spokes(self):
        self.assertEqual(data['spokes']['Transfer 0'],240)
        self.assertEqual(data['spokes']['Transfer 4'],240)

    def test_limits(self):
        for k,t in [('Instrument',600),('Tools',630),('Provisions',660)]:
            self.assertEqual(reserve(k,0,t-1,checked=True)['status'],'defer')
            self.assertEqual(reserve(k,0,t,checked=True)['slack'],0)

    def test_eligibility(self):
        for k,ok,n in [('Fuel',True,2),('Tools',None,2),('Tools',True,1)]:
            self.assertEqual(reserve(k,0,900,checked=ok,lanes=n)['status'],'ineligible')

    def test_surprise(self):
        r=reserve('Tools',0,630,checked=True,unexpected=30)
        self.assertEqual((r['second_delay'],r['last_delay']),(480,120))
        self.assertEqual(reserve('Tools',0,630,checked=True,unexpected=630)['last_delay'],0)


if __name__=='__main__':
    unittest.main()
