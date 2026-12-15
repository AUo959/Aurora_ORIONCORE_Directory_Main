import json
import math
import os
from pathlib import Path
import runpy
import unittest

m = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ROTATION_AND_VOYAGES__v1.0__2026-12-15.py'))
q = m['study']()


class Rotation(unittest.TestCase):
    def test_records(self):
        self.assertEqual(q,json.loads(m['RESULT'].read_text()))
        self.assertEqual(q,json.loads(m['VIEW'].read_text().split('const data = ')[1].split(';')[0]))

    def test_latitude(self):
        for v in q['lat']:
            self.assertAlmostEqual(math.hypot(v['contact_g'],v['along_g']),
                                   .9*math.cos(math.radians(v['deg'])))
            self.assertAlmostEqual(m['latitude'](-v['deg'])['along_g'],-v['along_g'])
        self.assertEqual(q['lat'][90]['contact_g'],0)
        self.assertAlmostEqual(q['lat'][90]['band_m2'],4*math.pi*60**2)

    def test_track(self):
        r=q['rings'][2]
        self.assertAlmostEqual(r['feet_g'],.9)
        self.assertAlmostEqual(r['with_g']-r['against_g'],4*1.2*r['speed']/48/m['G'])
        self.assertLess(q['rings'][3]['skin_gap'],0)
        self.assertGreater(q['rings'][4]['skin_gap'],2)
        self.assertAlmostEqual(q['rings'][0]['feet_g']*2.25,q['rings'][1]['feet_g'])

    def test_dish(self):
        a,b,c=q['dish']
        self.assertEqual(a['radial_g'],0)
        self.assertAlmostEqual(c['rise_m'],4*b['rise_m'])
        self.assertAlmostEqual(b['total_g'],.904,delta=.001)

    def test_gap_on_reunion(self):
        available={(17,i) for i in range(-80,81) if i!=0}
        for d,missing in [(0,0),(19,1),(38,0)]:
            poses=q['paths']['return'][d]['poses']
            self.assertEqual(m['tiles']([x for x,_ in poses],17,available)['missing'],missing)
            for x,_ in poses:
                self.assertEqual(m['tiles']([x],17,available)['missing'],missing)

    def test_shared(self):
        f=q['paths']['together'][19]
        self.assertEqual((f['asked'],f['distinct'],f['shared'],f['missing']),(51,17,17,1))
        # Same hole remains unavailable to each observer.
        available={(17,i) for i in range(-80,81) if i!=12}
        for x,_ in f['poses']:
            self.assertEqual(m['tiles']([x],17,available)['missing'],1)
        self.assertEqual(len(available),160)
        self.assertEqual(q['wrong_tick']['missing'],17)

    def test_limits(self):
        path=q['paths']['apart']
        self.assertEqual(path[19]['margin'],0)
        self.assertEqual(path[20]['span'],42)
        self.assertLess(path[20]['margin'],0)
        self.assertEqual(path[7]['shared'],1)
        self.assertEqual(path[8]['shared'],0)
        self.assertEqual(path[8]['distinct'],34)

    def test_revisit(self):
        p=q['paths']['return']
        self.assertEqual(p[19]['shared'],15)
        for i in range(19):
            for key in ('poses','distinct','missing','shared'):
                self.assertEqual(p[i][key],p[38-i][key])

    @unittest.skipUnless(os.getenv('ORION_7W_BROWSER'),'chromium')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7W_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(m['VIEW'].as_uri())
            self.assertIn('At physical limit',p.inner_text('#result'))
            p.locator('#step').press('ArrowRight')
            self.assertIn('Cannot fit',p.inner_text('#result'))
            p.select_option('#kind','together')
            self.assertIn('17 unique',p.inner_text('#result'))
            p.locator('#lat').press('End')
            self.assertIn('0.000 g',p.inner_text('#loads'))
            p.select_option('#ring',index=3)
            self.assertIn('collision',p.inner_text('#track'))
            p.set_viewport_size(dict(width=390,height=844))
            self.assertTrue(p.evaluate('document.documentElement.scrollWidth<=390'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
