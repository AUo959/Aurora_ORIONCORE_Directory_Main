import json
import math
import os
from pathlib import Path
import runpy
import subprocess
import unittest

ROOT=Path(__file__).resolve().parents[1]
api=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OBSERVATORY_PHYSICS__v1.0__2026-12-14.py'))
model=api['MODEL']
data=api['study']()


class ObservatoryPhysics(unittest.TestCase):
    def test_archive(self):
        saved=json.loads(api['RESULT'].read_text())
        self.assertEqual(saved,dict(data,rotations=[r for r in data['rotations']
                                                  if r['diameter'] in (80,100,120,140)]))

    def test_rotation(self):
        for r in data['rotations']:
            self.assertAlmostEqual(r['speed']**2/r['radius'],.9*9.80665)
            self.assertEqual(r['fits'],r['diameter']>=r['minimum_diameter'])
            self.assertLess(r['head_g'],.9)
        self.assertFalse(api['rotation'](120,3.5)['fits'])
        self.assertTrue(api['rotation'](120,4)['fits'])
        self.assertFalse(api['rotation'](100,4)['fits'])
        self.assertTrue(api['rotation'](100,4.5)['fits'])
        with self.assertRaises(ValueError):
            api['rotation'](120,0)

    def test_optical_scaling(self):
        a,b=api['optics'](8),api['optics'](60)
        self.assertEqual(a['samples'],b['samples'])
        self.assertAlmostEqual(b['pitch_mm']/a['pitch_mm'],7.5)
        self.assertGreater(b['gbps'],100)
        self.assertAlmostEqual(api['optics'](60,2)['gbps'],b['gbps']/4)
        self.assertLess(b['off_axis_deg'],a['off_axis_deg'])

    def test_geometry(self):
        r=api['rotation'](120,4)
        self.assertAlmostEqual(data['volume'],288000*math.pi)
        self.assertLess(data['gallery']+r['ring_m3'],.01*data['volume'])
        self.assertAlmostEqual(r['blocked_fraction'],.0633,places=4)
        self.assertEqual(data['fixed_dais_g'],0)
        self.assertAlmostEqual(data['stationary_floor_force_N'],661.948875)

    def test_viewer_sweep(self):
        html=model.read_text()
        source=html[html.index('function physicalTrial'):html.index('function physicsReadout')]
        cases=[[r['diameter'],r['rpm'],1] for r in data['rotations']]
        values=json.loads(subprocess.check_output(['node','-e',source+
            'console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>physicalTrial(...c))))']))
        for obj,row in zip(values,data['rotations'],strict=True):
            for key,field in [('r','radius'),('gap','outer_gap'),('minimum','minimum_diameter'),
                              ('speed','speed'),('head','head_g'),('blocked','blocked_fraction')]:
                self.assertAlmostEqual(obj[key],row[field])
            self.assertAlmostEqual(obj['rate'],api['optics'](row['diameter']/2)['gbps'])

    @unittest.skipUnless(os.getenv('ORION_7N_BROWSER'),'Chromium optional')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7N_BROWSER'])
            page=b.new_page()
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(model.as_uri())
            self.assertFalse(errors)
            self.assertIn('5.62 m',page.inner_text('#physics'))
            page.select_option('#rpm','3.5')
            self.assertIn('Outside shell',page.inner_text('#physics'))
            page.select_option('#sphere','140')
            self.assertEqual(page.input_value('#diam'),'140')
            self.assertNotIn('Outside shell',page.inner_text('#physics'))
            page.select_option('#concept','Fixed gallery')
            self.assertTrue(page.is_disabled('#rpm'))
            page.select_option('#pitch','2')
            self.assertIn('53.46',page.inner_text('#optical'))
            page.click('#reset')
            page.get_by_role('button',name='Gallery',exact=True).click()
            self.assertEqual(page.input_value('#sphere'),'120')
            self.assertEqual(page.inner_text('#countA'),'49,244')
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
