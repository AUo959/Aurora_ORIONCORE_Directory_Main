import json
import math
import os
from pathlib import Path
import runpy
import subprocess
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__PHYSICS_BOUNDARY__v1.0__2026-12-14.py'))
data=api['study']()
model=api['MODEL']


class PhysicsBoundary(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(data,json.loads(api['RESULT'].read_text()))
        self.assertEqual(len(data['drops']),54)

    def test_release(self):
        d=api['flight'](4,1,0)
        self.assertAlmostEqual(d['arc'],-.135764,places=6)
        self.assertAlmostEqual(d['time'],.483264,places=6)
        self.assertGreater(d['time'],d['flat'])
        self.assertEqual(d['flat_x'],0)
        with self.assertRaises(ValueError):
            api['flight'](4,60,0)

    def test_inertial_intersection(self):
        for d in data['drops']:
            omega=math.tau*d['rpm']/60
            r=api['A']/omega**2
            angle=omega*d['time']+d['arc']/r
            self.assertAlmostEqual(r*math.cos(angle),r-d['height'])
            self.assertAlmostEqual(r*math.sin(angle),((r-d['height'])*omega+d['speed'])*d['time'])
            self.assertAlmostEqual(api['A']*d['flat']**2/2,d['height'])

    def test_shell(self):
        self.assertAlmostEqual(data['shell']['mass_kg']/data['mass_lower_kg'],3)
        for a in data['shell']['axis_m_s2']:
            self.assertAlmostEqual(a,api['A'],places=5)
        self.assertAlmostEqual(api['dipole'](30)['mass_kg']/data['shell']['mass_kg'],.25)

    def test_resource_bounds(self):
        self.assertGreater(data['photon_required_W'],1.2e9)
        self.assertAlmostEqual(data['photon_N']*api['C'],2.4e9)
        self.assertFalse(data['pulse']['thermal_pass'])
        self.assertGreater(data['pulse']['end_MWh'][0],17)
        self.assertLess(data['limits']['headroom'],.2)

    def test_viewer(self):
        html=model.read_text()
        js=html[html.index('function ball('):html.index('function drawDrop')]
        args=[[d[k] for k in ('rpm','height','speed')] for d in data['drops']]
        out=json.loads(subprocess.check_output(['node','-e',js+
            'console.log(JSON.stringify('+json.dumps(args)+'.map(v=>ball(...v))))']))
        for x,d in zip(out,data['drops'],strict=True):
            for k in ('arc','flat','time','flat_x'):
                self.assertAlmostEqual(x[k],d[k])

    @unittest.skipUnless(os.getenv('ORION_7R_BROWSER'),'Chromium optional')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7R_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(model.as_uri())
            self.assertFalse(errors)
            self.assertIn('-13.6 cm',p.inner_text('#dropResults'))
            p.select_option('#launch','1')
            self.assertIn('33.5 cm',p.inner_text('#dropResults'))
            p.select_option('#rpm','3')
            self.assertIn('Outside shell',p.inner_text('#dropResults'))
            p.select_option('#concept','Fixed gallery')
            self.assertEqual(p.locator('#paths polyline').count(),2)
            p.click('#reset')
            self.assertEqual(p.locator('#paths polyline').count(),3)
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
