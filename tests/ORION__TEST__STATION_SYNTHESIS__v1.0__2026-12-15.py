import json
import math
import os
from pathlib import Path
import runpy
import unittest

m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__STATION_SYNTHESIS__v1.0__2026-12-15.py'))
q=m['study']()


class Station(unittest.TestCase):
    def test_serialization(self):
        self.assertEqual(q,json.loads(m['RESULT'].read_text()))
        self.assertEqual(q,json.loads(m['MODEL'].read_text().split('const integrated = ')[1].split(';')[0]))

    def test_boundaries(self):
        self.assertAlmostEqual(q['rooms_m3']+q['retired_m3'],19300.530953046054)
        self.assertAlmostEqual(q['arena_m3'],4*math.pi*60**3/3)
        self.assertTrue(q['deck']['fits'])
        self.assertAlmostEqual(q['floor_source'][1],-52)
        self.assertLess(math.hypot(*q['floor_source'][::2]),22)
        self.assertAlmostEqual(q['routes']['floor'],math.sqrt(3600-52**2))

    def test_mass(self):
        a=q['mass']
        self.assertAlmostEqual(a['subtotal_t'],sum(a['parts'].values()))
        self.assertAlmostEqual(a['skin_t']+a['unverified_balance_t'],a['parts']['Arena skin and ribs allowance'])
        self.assertAlmostEqual(a['subtotal_t']+a['gap_to_early_t'],84000)
        self.assertAlmostEqual(a['parts']['Chamber dry air'],q['air']['tonnes'])

    def test_power(self):
        for x in q['power']:
            self.assertAlmostEqual(x['thermal_input_MW'],x['hot_MW']+x['cold_MW'])
            self.assertAlmostEqual(18-x['bus_MW'],x['allocation_margin_MW'])
        self.assertEqual([i for i,x in enumerate(q['power']) if x['passes']],[1,2])
        self.assertAlmostEqual(q['power'][1]['bus_MW'],17.935588,places=5)

    def test_supply(self):
        a=q['supply'][1]
        self.assertAlmostEqual(a['gap_t'],379.5144+a['gas_t'])
        self.assertAlmostEqual(m['supply'](a['break_even_rate'],.001)['gap_t'],0)
        self.assertLess(q['supply'][4]['gap_t'],0)
        self.assertGreater(q['supply'][5]['gap_t'],0)
        self.assertEqual(q['receipt']['late']['first_food_gap'],210)

    @unittest.skipUnless(os.getenv('ORION_7Z_BROWSER'),'chromium')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7Z_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(m['MODEL'].as_uri())
            self.assertIn('17.936',p.inner_text('#energy'))
            self.assertIn('380.60',p.inner_text('#cargo'))
            self.assertEqual(p.evaluate('conflicts(state).length'),0)
            self.assertAlmostEqual(p.evaluate('Math.max(...faces.flatMap(f=>f.points.map(v=>v[0])))-Math.min(...faces.flatMap(f=>f.points.map(v=>v[0])))'),485.35)
            self.assertFalse(p.evaluate("Object.keys(info).some(x=>/gallery|Local scene/i.test(x))"))
            for button in p.locator('nav button').all():
                button.click(timeout=3000)
                self.assertTrue(p.evaluate('renderList.length>0'))
            p.get_by_role('button',name='Arena',exact=True).click()
            self.assertTrue(p.evaluate("faces.some(f=>f.part==='Bridge optical path')"))
            p.uncheck('#patch')
            self.assertFalse(p.evaluate("faces.some(f=>f.part==='Bridge optical path')"))
            p.select_option('#pairs','1')
            self.assertIn('Exceeded',p.inner_text('#energy'))
            p.select_option('#rate',index=1)
            self.assertIn('Balance',p.inner_text('#cargo'))
            p.click('#reset')
            self.assertTrue(p.is_checked('#patch'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
