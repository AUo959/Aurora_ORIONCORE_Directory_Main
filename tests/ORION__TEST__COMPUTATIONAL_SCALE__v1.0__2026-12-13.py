"""Validate recorded interruption, live arithmetic, and optional 7I UI."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__COMPUTATIONAL_SCALE__v1.0__2026-12-13.py'))
DATA = json.loads((ROOT/'catalog/ORION__RESULTS__COMPUTATIONAL_SCALE__v1.0__2026-12-13.json').read_text())
PAGE = ROOT/'docs/ORION__MODEL__STATION_3D__v1.3__2026-12-13.html'


class Scale(unittest.TestCase):
    def test_interruption(self):
        self.assertEqual(DATA['interrupt']['exit'],-9)
        self.assertEqual(DATA['interrupt']['windows'][-1]['turn'],720)
        self.assertEqual(DATA['recover']['projection_sha256'], DATA['continuous']['projection_sha256'])
        expected=M['REFERENCE']['runs'][0]['windows']
        for name in ['interrupt','recover','continuous']:
            rows=DATA[name]['windows']
            self.assertEqual(len(rows),3 if name=='interrupt' else 6)
            count=0
            for row,ref in zip(rows,expected):
                M['check'](row,ref)
                count+=row['new_bytes']
                self.assertEqual(count,ref['ledger_bytes'])

    def test_reject_divergence(self):
        row=DATA['interrupt']['windows'][-1]
        for key in M['FIELDS']:
            with self.assertRaises(ValueError):
                M['check']({**row,key:None},row)

    def test_cost(self):
        for case in DATA['cases']+DATA['branches']:
            self.assertEqual(case,M['cost'](case['entities'],case['detail'],case['branches']))
        with self.assertRaises(ValueError):
            M['cost'](10,1.01)
        self.assertGreater(M['cost'](10**9,0)['ledger_TB_day'],0)
        self.assertTrue(M['cost'](10**9,.001)['fits_180_days'])
        self.assertFalse(M['cost'](10**9,.01)['fits_180_days'])
        self.assertFalse(M['cost'](10**9,1)['fits_memory'])

    def test_viewer_parity(self):
        script=PAGE.read_text()
        js=script[script.index('function workload'):script.index('function scaleReadout')]
        args=[[r['entities'],r['detail'],r['branches'],180] for r in DATA['cases']]
        rows=json.loads(subprocess.check_output(['node','-e',js+
            'console.log(JSON.stringify('+json.dumps(args)+'.map(a=>workload(...a))))']))
        for row,case in zip(rows,DATA['cases']):
            self.assertAlmostEqual(row['memory'],case['working_TB'])
            self.assertAlmostEqual(row['daily'],case['ledger_TB_day'])
            self.assertAlmostEqual(row['workers'],case['worker_equivalents'])
        self.assertEqual(rows[12]['extra'],6)

    @unittest.skipUnless(os.getenv('ORION_7I_BROWSER'),'set Chromium path for UI checks')
    def test_interactive(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7I_BROWSER'])
            page=b.new_page()
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto(PAGE.as_uri())
            self.assertIn('14.27 PB',page.inner_text('#scaleView'))
            page.select_option('#hot',value='.001')
            self.assertIn('1.526 PB',page.inner_text('#scaleView'))
            page.select_option('#forks',value='16')
            self.assertIn('24.42 PB',page.inner_text('#scaleView'))
            page.select_option('#case',label='Row A offline')
            self.assertIn('One mirror unavailable',page.inner_text('#scaleView'))
            page.click('#reset')
            self.assertEqual(page.input_value('#forks'),'1')
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
