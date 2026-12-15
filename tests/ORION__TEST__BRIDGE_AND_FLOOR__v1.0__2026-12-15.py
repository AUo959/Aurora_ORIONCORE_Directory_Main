import json
import math
import os
from pathlib import Path
import runpy
import unittest

m = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.py'))
rows = m['study']()


class Observatory(unittest.TestCase):
    def test_records(self):
        self.assertEqual(rows, json.loads(m['RESULT'].read_text()))
        js = m['MODEL'].read_text().split('const cases = ')[1].split(';')[0]
        self.assertEqual(rows, json.loads(js))

    def test_floor(self):
        self.assertEqual(len(rows), 12)
        for q in rows:
            self.assertEqual(q['fits'], q['floor'] != -56)
            self.assertAlmostEqual(math.hypot(q['lower_run']+21, q['floor']), 60)
            self.assertAlmostEqual(math.hypot(q['upper_run']-q['x']+6, q['y']), 60)

    def test_corner(self):
        for q in rows:
            corners = [math.dist((x,y,z),(0,0,0)) for x in (q['x']-6,q['x']+6)
                       for y in (q['y']-1,q['y']+4) for z in (-8,8)]
            self.assertAlmostEqual(max(corners), 60-q['bridge_margin'])

    def test_gravity(self):
        for q in rows:
            self.assertGreater(q['floor_g'][1], 0)
        self.assertAlmostEqual(rows[1]['floor_g'][1], .5800896)
        self.assertEqual(rows[10]['bridge_g'][1], -.9)

    def test_views(self):
        for q in rows[:9]:
            near, centre, far = q['rays']
            self.assertLess(near['edge'], 0)
            self.assertGreater(centre['edge'], 0)
            self.assertLess(far['command'], 0)
        self.assertAlmostEqual(rows[1]['rays'][1]['edge'], .5-54*.2/36.2)
        with self.assertRaises(ValueError):
            m['sight'](rows[10], (0,1.6), (0,-52.4))

    @unittest.skipUnless(os.getenv('ORION_7U_BROWSER'), 'chromium')
    def test_controls(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=os.environ['ORION_7U_BROWSER'])
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(m['MODEL'].as_uri())
            self.assertIn('Clear', page.inner_text('#result'))
            page.select_option('#eye', index=0)
            self.assertIn('Blocked', page.inner_text('#result'))
            page.select_option('#rise', index=0)
            self.assertIn('collision', page.inner_text('#metrics'))
            page.select_option('#deck', index=3)
            self.assertIn('Under deck', page.inner_text('#result'))
            page.select_option('#walker', index=2)
            self.assertIn('Blocked', page.inner_text('#result'))
            page.set_viewport_size(dict(width=390,height=844))
            self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=390'))
            self.assertFalse(errors)
            browser.close()


if __name__ == '__main__':
    unittest.main()
