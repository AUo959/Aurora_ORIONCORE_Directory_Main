import itertools
import json
import math
import os
from pathlib import Path
import runpy
import unittest

m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.py'))
q=m['study']()
paths=q['paths']


class Voyages(unittest.TestCase):
    def test_reproduce(self):
        self.assertEqual(q,json.loads(m['RESULT'].read_text()))
        self.assertEqual(q,json.loads(m['VIEW'].read_text().split('const data = ')[1].split(';')[0]))

    def test_landmark(self):
        self.assertEqual(paths['split'][-1]['arch'],2)
        self.assertFalse(any(f['stop'] for f in paths['split']))
        self.assertEqual(paths['split'][15]['missing'],1)
        self.assertIsNone(m['read'](('terrain-A',18),(15,0)))
        self.assertIsNone(m['read'](('terrain-B',17),(15,0)))
        self.assertIsNone(m['read'](m['REV'],(0,12)))
        for p in paths['split'][-1]['p']:
            self.assertIn((15,0),m['window'](p))
            self.assertEqual(m['read'](m['REV'],(15,0))[-1],'arch')

    def test_loop(self):
        a,b=paths['loop'][0],paths['loop'][-1]
        self.assertEqual(a['p'],b['p'])
        self.assertEqual(a['unique'],b['unique'])
        self.assertTrue(all(not f['stop'] and f['gap']>24 for f in paths['loop']))

    def test_cross(self):
        a,b=paths['cross'][1:3]
        for p in (a,b):
            self.assertGreater(math.dist(*p['p']),1)
        self.assertEqual(b['gap'],-1)
        self.assertTrue(paths['cross'][-1]['stop'])

    def test_edge(self):
        self.assertFalse(paths['apart'][18]['stop'])
        self.assertTrue(paths['apart'][19]['stop'])
        self.assertEqual(q['compression'][2]['edge'],0)
        self.assertLess(q['compression'][1]['edge'],0)
        self.assertLess(m['rescale']([[0,0],[1.2,0]],.75)['clearance'],0)

    def test_bridge(self):
        self.assertFalse(m['visible'](-19))
        self.assertTrue(m['visible'](0))
        self.assertTrue(all(all(f['bridge']) for f in paths['split']))

    def test_motion(self):
        for row in q['transfer']:
            self.assertAlmostEqual(row['rim']**2/row['radius'],.9*9.80665)
            self.assertAlmostEqual(row['port']*row['period'],4*math.pi)
            self.assertGreater(row['arc_m'],row['radius']-2)
            self.assertAlmostEqual(row['torque_Nm']*120*math.pi/row['period'],row['energy_MJ']*1e6)
        self.assertEqual(q['transfer'][1]['ideal_s'],75)
        self.assertAlmostEqual(q['transfer'][1]['arc_s'],109.25,places=2)

    def test_release(self):
        self.assertEqual(sum(m['release'](*flags) for flags in itertools.product([True,False],repeat=5)),1)
        self.assertFalse(m['release'](True,True,None,True,True))
        self.assertEqual([i for i,x in enumerate(q['failures']) if x=='matched'],[0,2])

    @unittest.skipUnless(os.getenv('ORION_7X_BROWSER'),'chromium')
    def test_controls(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(m['VIEW'].as_uri())
            p.locator('#step').press('End')
            self.assertIn('2 windows',p.inner_text('#result'))
            p.select_option('#kind','cross')
            self.assertIn('Stop',p.inner_text('#result'))
            p.select_option('#failure',index=4)
            self.assertIn('No demonstrated',p.inner_text('#state'))
            p.select_option('#rotor',index=1)
            self.assertIn('60.0 s',p.inner_text('#times'))
            p.set_viewport_size(dict(width=390,height=844))
            self.assertTrue(p.evaluate('document.documentElement.scrollWidth<=390'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
