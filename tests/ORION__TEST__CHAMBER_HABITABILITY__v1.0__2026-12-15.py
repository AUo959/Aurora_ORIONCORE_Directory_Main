import json
import math
from pathlib import Path
import runpy
import os
import unittest

m = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CHAMBER_HABITABILITY__v1.0__2026-12-15.py'))
q = m['study']()


class Chamber(unittest.TestCase):
    def test_reproduction(self):
        self.assertEqual(q, json.loads(m['RESULT'].read_text()))
        self.assertEqual(q, json.loads(m['MODEL'].read_text().split('const checks = ')[1].split(';')[0]))

    def test_air(self):
        a = m['air']()
        self.assertAlmostEqual(a['tonnes'], m['air'](22, 4000)['tonnes'], places=7)
        self.assertAlmostEqual(a['tonnes'], m['P']*m['V']/m['GAS']/295150, delta=.01)
        self.assertLess(m['P'], a['floor_Pa'])
        self.assertEqual(a['pioneer12'],91)
        self.assertEqual(m['air'](24)['lots45'],24)

    def test_equilibrium(self):
        s = m['skin'](200)
        self.assertAlmostEqual(2*s['mm']*.001*200e6/60, m['air']()['bottom_Pa'])
        self.assertAlmostEqual(m['skin'](100)['tonnes'],2*s['tonnes'])

    def test_fields(self):
        for b in (66,72,90):
            f = m['taper']
            self.assertEqual(f(54,b),(1,0))
            self.assertEqual(f(b,b),(0,0))
            self.assertAlmostEqual(f(60,b)[0],1)
            self.assertAlmostEqual(f(b-1e-8,b)[0],0)
            r = (60+b)/2
            self.assertAlmostEqual((f(r+.001,b)[0]-f(r-.001,b)[0])/.002,f(r,b)[1])
            self.assertGreater(m['shell'](b)['inner_pole_up_g'],2.9)

    def test_exit(self):
        for h in (6,8):
            paths = m['routes'](h)
            for portal in ('aft','forward','port','starboard'):
                self.assertEqual(paths,m['routes'](h,[portal]))
            self.assertIsNone(m['routes'](h,['aft','forward'])['floor'])
            self.assertIsNone(m['routes'](h,['port','starboard'])['bridge'])
        with self.assertRaises(ValueError):
            m['routes'](4)

    def test_stop(self):
        self.assertAlmostEqual(m['walk'](1.2,.25,1)['travel_m'],1.02)
        self.assertLess(m['walk'](2,.25,1)['margin_m'],0)
        with self.assertRaises(ValueError):
            m['walk'](1,0,0)

    @unittest.skipUnless(os.getenv('ORION_7V_BROWSER'), 'chromium')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=os.environ['ORION_7V_BROWSER'])
            p = b.new_page()
            errors = []
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(m['MODEL'].as_uri())
            self.assertIn('9.96 g',p.inner_text('#trial'))
            for key, index, match in [('closed',3,'No route'),('temp',2,'90 theoretical'),
                                      ('radius',2,'2.94 g'),('speed',1,'Exceeds'),
                                      ('rise',0,'Select rim')]:
                p.select_option('#'+key,index=index)
                self.assertIn(match,p.inner_text('#trial'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
