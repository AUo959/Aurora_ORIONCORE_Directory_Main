import json
import os
from pathlib import Path
import runpy
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ARCHIVE_INTEGRATION__v1.0__2026-12-14.py'))
data=api['study']()


class Integration(unittest.TestCase):
    def test_files(self):
        self.assertEqual(json.loads(api['RESULT'].read_text()),data)
        self.assertIn('const vaultData='+json.dumps(data['sites'])+';',api['MODEL'].read_text())

    def test_fit(self):
        for site in data['sites'].values():
            x=site['x']
            self.assertLess(x+4.5,-5)
            self.assertGreater(x-4.5,-40+11.2)
            self.assertLess(11.5**2+6**2,20**2)
            self.assertEqual(len(site['routes']),3)
            for start,bend,end in site['routes'].values():
                self.assertEqual(start[1:],bend[1:])
                self.assertEqual(bend[0],x)
                self.assertTrue(2<end[2]<3)
                self.assertGreater(start[1]*site['sign'],3)
                self.assertLess(start[1]**2+start[2]**2,8**2)
        self.assertEqual(data['additional_m3'],260)

    def test_failures(self):
        for fault,result in data['failures'].items():
            self.assertEqual(result['observation_screen'],fault not in ('gallery','core','trunk'))
        for f in ('A','B'):
            self.assertEqual(data['watch'][f],dict(held=0,accepted=240,peak_missing=60,synchronized=True))
        self.assertEqual(data['watch']['trunk']['held'],60)

    def test_limits(self):
        self.assertEqual(data['normal']['kw'],4090)
        self.assertTrue(data['normal']['observation_screen'])
        self.assertLess(data['normal']['rebuild_days'],30)
        self.assertGreater(data['slow_link']['rebuild_days'],700)
        for key in ('short_banks','original_dispatch'):
            self.assertFalse(data[key]['observation_screen'])
        self.assertFalse(api['trial'](['busA','loopB'])['observation_screen'])
        self.assertFalse(api['trial'](link=7)['observation_screen'])

    @unittest.skipUnless(os.getenv('ORION_7K_BROWSER'),'set Chromium path')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7K_BROWSER'])
            page=b.new_page()
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto(api['MODEL'].as_uri())
            self.assertFalse(errors)
            self.assertIn('Fits trial',page.inner_text('#continuity'))
            for fault in ('A','B','trunk'):
                page.select_option('#fault',fault)
                self.assertIn('Hold' if fault=='trunk' else 'Single copy',page.inner_text('#continuity'))
            page.click('#reset')
            page.select_option('#case','Original 14')
            self.assertIn('Hold',page.inner_text('#continuity'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
