import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_RECOVERY__v1.0__2026-12-19.py'))
D = M['study']()
OK = dict.fromkeys(M['CHECKS'],True)
WHOLE = M['METHODS'][2]


class Recovery(unittest.TestCase):
    def test_no_credit(self):
        self.assertTrue(all(not x['finish'] for x in D['existing']))
        self.assertIsNone(D['collar_fault']['finish'])
        for method in M['METHODS']:
            self.assertIsNone(M['recover'](100,method,{})['finish'])

    def test_sequence(self):
        holders = [h for h,_ in D['modes'][WHOLE][-1]['trace']]
        self.assertEqual(holders,['Original','Original','Original + bridge','Bridge',
                                  'Bridge + rescue','Rescue','Rim'])
        for k in ('support','intact','ring','interface','clearance','power','proof','brake','retention'):
            self.assertEqual(D['faults'][k]['trace'][-1][0],'Original')
        for k,h in [('release','Original + bridge'),('travel','Bridge'),
                    ('receiver','Bridge'),('stow','Rescue'),('landing','Rescue')]:
            self.assertEqual(D['faults'][k]['trace'][-1][0],h)

    def test_fail_closed(self):
        for k in D['faults']:
            for x in (False,None,1):
                self.assertIsNone(M['recover'](200,WHOLE,{**OK,k:x})['finish'])
        self.assertIsNotNone(M['recover'](0,WHOLE,{**OK,'ring':False})['finish'])

    def test_geometry(self):
        self.assertTrue(all(s['sweep_margin'] < s['rail_margin'] for s in D['stations']))
        self.assertEqual(sum(s['sweep_margin']<=0 for s in D['stations']),18)
        self.assertAlmostEqual(D['pitch']-D['side'],3.2)
        self.assertAlmostEqual(D['stations'][0]['bridge_Nm_t'],3685.3,places=1)

    def test_clocks(self):
        for method,rows in D['modes'].items():
            self.assertEqual(len(rows),201)
            for row in rows:
                self.assertEqual(row['finish']+row['margin'],1800)
        self.assertEqual(D['modes'][WHOLE][-1]['finish'],1037)
        self.assertLess(D['late']['margin'],0)
        self.assertGreater(D['late']['resource_margin'],0)
        self.assertGreater(M['recover'](200,WHOLE,OK,speed=.025)['finish'],1037)

    def test_rebuild(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))


if __name__ == '__main__':
    unittest.main()
