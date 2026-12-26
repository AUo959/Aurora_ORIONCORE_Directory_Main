import json
import math
import os
from pathlib import Path
import runpy
import subprocess
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__BOUND_FIELD__v1.0__2026-12-14.py'))
sample=api['sample']
data=json.loads(api['RESULT'].read_text())


class Field(unittest.TestCase):
    def test_results(self):
        self.assertEqual(api['study'](),{k:v for k,v in data.items() if k!='fleet'})
        self.assertEqual(len(data['sweep']),54)
        self.assertEqual([k for k,v in data['fleet'].items() if v['listed_g']<=v['thrust_only_g']],['ORS-01_HELIOS'])

    @unittest.skipUnless(os.getenv('ORION_7O_SOURCES'),'pinned fleet checkout')
    def test_sources(self):
        self.assertEqual(api['audit_fleet'](),data['fleet'])

    def test_gradient(self):
        h=1e-5
        for x,z in [(0,0),(8,5),(20,25),(-30,3),(61,1)]:
            _,ax,az=sample(x,z)
            self.assertAlmostEqual(ax,(sample(x-h,z)[0]-sample(x+h,z)[0])/(2*h))
            self.assertAlmostEqual(az,(sample(x,z-h)[0]-sample(x,z+h)[0])/(2*h))
        self.assertEqual(sample(8,5)[2],-api['A'])
        self.assertEqual(sample(60,0),(0,0,0))
        self.assertLess(sample(-30,3)[1],0)
        self.assertEqual(sample(-30,3)[1],-sample(-30,-3)[1])

    def test_work(self):
        self.assertLess(abs(data['loop']['net_J']),1e-3)
        q=data['ramp']
        self.assertEqual(q['impulse_Ns']+q['opposite_Ns'],0)
        self.assertGreater(q['peak_W'],data['headroom_W'])
        self.assertAlmostEqual(q['empty_start_J'],data['reference']['energy_J']+20*data['reference']['hold_W'])

    def test_volume(self):
        for b in range(15,61,5):
            dr=b/20000
            total=0
            for i in range(20000):
                r=(i+.5)*dr
                f,d=api['taper'](r,b)
                total+=4*math.pi*r*r*dr*(f*f+(2*f*r*d+r*r*d*d)/3)
            self.assertAlmostEqual(total/api['trial'](b,1,60)['energy_J'],1,places=6)

    def test_display(self):
        page=api['MODEL'].read_text()
        js=page[page.index('function force('):page.index('function fieldReadout')]
        cases=[[s[k] for k in ('radius','density','tau')] for s in data['sweep']]
        rows=json.loads(subprocess.check_output(['node','-e',js+'console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>fieldCase(...c))))']))
        for s,row in zip(data['sweep'],rows):
            self.assertAlmostEqual(row['peak'],s['reverse_g'],delta=.00003)
            self.assertAlmostEqual(row['hold']/s['hold_W'],1)

    @unittest.skipUnless(os.getenv('ORION_7S_BROWSER'),'browser')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7S_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(api['MODEL'].as_uri())
            self.assertIn('36.45 kW',p.inner_text('#fieldSummary'))
            p.select_option('#extent','15')
            self.assertIn('4.23 kW',p.inner_text('#fieldSummary'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
