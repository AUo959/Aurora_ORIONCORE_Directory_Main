import json
import os
from pathlib import Path
import runpy
import subprocess
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__TECHNOLOGY_FRONTIER__v1.0__2026-12-14.py'))
data=api['study']()
model=api['MODEL']


class Frontier(unittest.TestCase):
    def test_results(self):
        saved=json.loads(api['RESULT'].read_text())
        sources=saved.pop('sources')
        self.assertEqual(saved,data)
        self.assertEqual(len(sources),len(api['SOURCES']))
        self.assertEqual({s['repo']:s['revision'] for s in sources},api['PINS'])

    @unittest.skipUnless(os.getenv('ORION_7O_SOURCES'),'set for pinned sibling checkouts')
    def test_pins(self):
        self.assertEqual(api['evidence'](),json.loads(api['RESULT'].read_text())['sources'])

    def test_energy(self):
        for c in data['power']+data['thermal_rating']:
            self.assertAlmostEqual(c['electric_MW']+c['waste_MW'],c['plant_MW'])
        for c in data['thermal_rating']:
            self.assertAlmostEqual(c['plant_MW'],1200)
        case=data['power'][0]
        self.assertGreater(case['load_margin_MW'],0)
        self.assertLess(case['combined_margin_MW'],0)
        self.assertAlmostEqual(case['minimum_efficiency'],.952,places=3)
        self.assertLess(api['budget'](17.994,.4,800)['hot_installed_m2'],case['hot_installed_m2'])
        with self.assertRaises(ValueError):
            api['budget'](18,1.1)

    def test_scales(self):
        ring=data['ring']
        self.assertAlmostEqual(ring['radius_09_m']/ring['reference_m'],3)
        self.assertAlmostEqual((ring['rpm_09']/2)**2,3)
        self.assertLess(ring['day_spin_g'],1e-7)
        self.assertEqual(data['ideal_cell_kg'],50)
        self.assertGreater(data['payload']['full_frame_Gbps']/data['payload']['reference_link_Gbps'],4800)

    def test_viewer(self):
        html=model.read_text()
        js=html[html.index('function plantTrial'):html.index('function frontier')]
        args=[[e,eta,temp,bank] for e in [17.994,18,24,480,720,1080,1200]
              for eta in [.4,.6,.9,1] for temp in [400,600,800] for bank in [90,105]]
        records=json.loads(subprocess.check_output(['node','-e',js+
             'console.log(JSON.stringify('+json.dumps(args)+'.map(a=>plantTrial(...a))))']))
        for params,r in zip(args,records,strict=True):
            x=api['budget'](*params)
            self.assertAlmostEqual(x['combined_margin_MW'],r['margin'])
            self.assertAlmostEqual(x['hot_installed_m2'],r['area'])

    @unittest.skipUnless(os.getenv('ORION_7O_BROWSER'),'Chromium optional')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7O_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(model.as_uri())
            self.assertFalse(errors)
            self.assertIn('-26.083 MW',p.inner_text('#balance'))
            p.select_option('#basis','1.2 GW thermal')
            self.assertIn('480.000 MW',p.inner_text('#balance'))
            p.select_option('#basis','1.2 GW electric')
            self.assertIn('1800.000 MW',p.inner_text('#balance'))
            p.click('#reset')
            self.assertEqual(p.input_value('#basis'),'Current loads')
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
