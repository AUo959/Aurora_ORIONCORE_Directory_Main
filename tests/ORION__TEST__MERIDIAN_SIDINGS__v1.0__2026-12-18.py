import json
from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_SIDINGS__v1.0__2026-12-18.py'))
data=M['study']()
sim=M['simulate']


class Siding(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_fit(self):
        g=data['geometry']
        self.assertEqual((g['ring_gap'],g['old_lobby'],g['new_lobby']),(.6,-1.5,.9))

    def test_phase(self):
        for t in range(181):
            r=sim(t,30)
            for f in r['ends']:
                self.assertEqual((f-15)%30,0)
            if r['pocket'] is not None:
                j=r['pocket']
                self.assertGreaterEqual(r['return_start'],r['release'])
                self.assertGreaterEqual(r['ends'][j]-15,r['return_start']+20)
                self.assertGreaterEqual(r['ends'][1-j]-15,r['parked'])

    def test_hold(self):
        self.assertEqual(sim(None,30)['ends'],[None,75])
        self.assertEqual(sim(30,None)['ends'],[75,None])

    def test_fail_closed(self):
        self.assertEqual(sim(120,30,jam=True)['ends'],[None,None])
        self.assertEqual(sim(120,30,exit_ok=None)['ends'],[None,75])

    def test_delay(self):
        self.assertEqual(sim(46,30)['ends'],[135,75])
        self.assertEqual(sim(45,30)['ends'],[75,75])


if __name__=='__main__':
    unittest.main()
