import json
import os
from pathlib import Path
import runpy
import subprocess
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ENERGY_DEMAND__v1.0__2026-12-14.py'))
data=api['study']()
model=api['MODEL']


class Demand(unittest.TestCase):
    def test_ledger(self):
        self.assertAlmostEqual(sum(data['computing'].values()),4.094)
        self.assertAlmostEqual(data['load'],17.994)
        self.assertAlmostEqual(sum(data['shuttles'].values()),5.44)
        self.assertEqual(json.loads(api['RESULT'].read_text()),{k:v for k,v in data.items() if k!='comparison'})

    def test_limits(self):
        for v in data['comparison']:
            y=v['result']
            self.assertLessEqual(y['headroom'],y['charge_input'])
            self.assertLessEqual(y['charge_input'],y['ideal_export'])
            if not y['base_pass']:
                self.assertEqual(y['headroom'],0)
        self.assertFalse(data['limits']['1']['base_pass'])

    def test_partial_step(self):
        pulse=data['cases']['rating_one_minute']['2']
        self.assertAlmostEqual(pulse['extra_MWh'],1182.006/60)
        self.assertAlmostEqual(pulse['peak_hot_MWh'],(1.35*1182.006-data['limits']['2']['hot_margin'])/60)
        self.assertFalse(pulse['thermal_pass'])
        self.assertGreater(pulse['end_MWh'][0],0)

    def test_combined(self):
        self.assertFalse(data['combined']['2']['thermal_pass'])
        self.assertTrue(data['combined']['3']['thermal_pass'])
        self.assertAlmostEqual(data['combined']['2']['day_MWh'],
            17.994*22.1+sum(data['cases'][k]['2']['extra_MWh'] for k in
                            ('full_shell_proxy','sixteen_compute','double_industry','fleet_recharge')))
        self.assertAlmostEqual(data['cases']['fleet_recharge']['2']['stored_MWh'],5.44)
        self.assertFalse(data['cases']['rating_export']['3']['thermal_pass'])

    def test_bridge(self):
        b=data['bridge']
        self.assertAlmostEqual(b['start']-b['withdrawn'],b['remaining_fraction']*12.8)
        self.assertAlmostEqual(b['refill_bus']*.81,b['trip_bus'])
        self.assertLess(b['ideal_gap_seconds'],60)

    def test_viewer(self):
        html=model.read_text()
        js=html[html.index('function bankView'):html.index('function demandReadout')]
        args=[[v[k] for k in ['n','eta','low','width','temp']] for v in data['comparison']]
        results=json.loads(subprocess.check_output(['node','-e',js+
            'console.log(JSON.stringify('+json.dumps(args)+'.map(v=>demandTrial(...v))))']))
        for row,case in zip(results,data['comparison'],strict=True):
            for x,k in zip(row,['headroom','charge_input','ideal_export'],strict=True):
                self.assertAlmostEqual(x,case['result'][k])

    @unittest.skipUnless(os.getenv('ORION_7Q_BROWSER'),'Chromium optional')
    def test_controls(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7Q_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(model.as_uri())
            self.assertFalse(errors)
            for i,case in enumerate(data['cases'].values()):
                p.select_option('#demand',index=i)
                for n in (2,3):
                    p.select_option('#pairs',str(n))
                    shown=p.inner_text('#loads')
                    for k in ('peak_cold_MWh','peak_hot_MWh'):
                        self.assertIn(format(case[str(n)][k],'.3f')+' MWh',shown)
            p.click('#reset')
            self.assertIn('397.67',p.inner_text('#loads'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
