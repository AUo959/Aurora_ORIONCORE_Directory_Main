import json
from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MODULAR_MERIDIAN__v1.0__2026-12-18.py'))
data=M['study']()


class Modular(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_fit(self):
        g=data['geometry']
        self.assertLess(g['tube_margin'],0)
        self.assertLess(g['lane_margin'],0)
        self.assertGreater(g['shell_margin'],0)
        self.assertEqual(M['journey'](bypass=False)[-1]['seconds'],0)

    def test_continuity(self):
        for log in data['cases'].values():
            for prev,event in zip(log,log[1:]):
                self.assertGreaterEqual(event['seconds'],prev['seconds'])
                if event['carrier']!=prev['carrier']:
                    self.assertEqual(prev['action'],'Dual capture with '+event['carrier'])

    def test_failure(self):
        for origin,target in zip(['spoke','ring','table','rail','arc'],['ring','table','rail','arc','port']):
            last=M['journey'](fail=target)[-1]
            self.assertEqual(last['carrier'],origin)
            self.assertEqual(last['action'],'Hold on original support')

    def test_door(self):
        for signal in (None,False,1):
            self.assertEqual(M['journey'](seal=signal)[-1]['action'],'Sealed hold')
        self.assertEqual(M['journey']()[-1]['seconds'],308)


if __name__=='__main__':
    unittest.main()
