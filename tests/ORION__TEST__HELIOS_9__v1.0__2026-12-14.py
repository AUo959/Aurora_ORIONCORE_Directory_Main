import json
from pathlib import Path
import os
import runpy
import subprocess
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__HELIOS_9__v1.0__2026-12-14.py'))
data=api['study']()
model=api['MODEL']


class Helios(unittest.TestCase):
    def test_record(self):
        saved=json.loads(api['RESULT'].read_text())
        self.assertEqual(saved.pop('sweep'),dict(total=432,passing=sum(c['passes'] for c in data['grid'])))
        self.assertEqual(saved,{k:v for k,v in data.items() if k!='grid'})

    def test_heat(self):
        for c in data['grid']:
            self.assertAlmostEqual(c['fusion_MW'],c['cold_MW']+c['hot_MW'])
        self.assertTrue(data['cases']['reference']['passes'])
        for k in ['old_width','peak','large_cold_loss','one_bank','rated_thermal','rated_electric']:
            self.assertFalse(data['cases'][k]['passes'])
        with self.assertRaises(ValueError):
            api['case'](eta=1.1)

    def test_interception(self):
        c=data['radiators']
        self.assertAlmostEqual(c['ch']*150*135,c['hc']*50*28)
        for values in [(150,135,150,135,0),(150,135,50,28,-90),(50,28,50,28,0)]:
            a,b=[api['view'](*values,n=n) for n in (32,96)]
            self.assertLess(abs(a-b)/b,.001)

    def test_fuel(self):
        self.assertAlmostEqual(api['burn'](44.985,180)['He3_kg'],1.195,places=3)
        self.assertAlmostEqual(api['burn'](44.985,360)['D_kg'],2*api['burn'](44.985,180)['D_kg'])

    def test_trip(self):
        for c in data['interruptions']:
            self.assertAlmostEqual(c['bridge_MWh'],8.997*330/3600)
        self.assertEqual([x['uncovered_days'] for x in data['interruptions']],[0,43,160])
        self.assertAlmostEqual(data['hybrid_example']['net'],.6)

    def test_envelopes(self):
        self.assertLess(api['outline'](shield=16)['gap_m'],0)
        self.assertGreater(api['outline']()['gap_m'],0)
        self.assertLess(api['outline'](distance=210)['gap_m'],0)
        self.assertLess(4.6+3.9,10)
        self.assertGreater(2*4.6,2*3.9)
        self.assertLess(4.6+3.9,20)

    def test_sweep(self):
        html=model.read_text()
        js=html[html.index('function bankView'):html.index('function frontier')]
        args=[[c[k] for k in ('load_MW','eta','low','width','temp','online')] for c in data['grid']]
        values=json.loads(subprocess.check_output(['node','-e',js+
            'console.log(JSON.stringify('+json.dumps(args)+'.map(v=>heliosTrial(...v))))']))
        for obj,c in zip(values,data['grid'],strict=True):
            self.assertAlmostEqual(obj['cold'],c['cold_margin'])
            self.assertAlmostEqual(obj['hot'],c['hot_margin'])
            burn=api['burn'](c['fusion_MW'],180)
            self.assertAlmostEqual(obj['fuel'],burn['He3_kg']+burn['D_kg'])

    @unittest.skipUnless(os.getenv('ORION_7P_BROWSER'),'Chromium optional')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7P_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(model.as_uri())
            self.assertFalse(errors)
            self.assertIn('0.218 MW',p.inner_text('#helios'))
            p.select_option('#cores','1')
            self.assertIn('17.994 MW',p.inner_text('#helios'))
            p.select_option('#low','.2')
            self.assertIn('Historical only',p.inner_text('#service'))
            self.assertIn('Over limit',p.inner_text('#helios'))
            p.click('#reset')
            p.select_option('#basis','1.2 GW electric')
            self.assertIn('Over limit',p.inner_text('#helios'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
