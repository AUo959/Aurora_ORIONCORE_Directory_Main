import json
import os
from pathlib import Path
import runpy
import unittest

app = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ORDINARY_DAY__v1.0__2026-12-15.py'))
data = json.loads(app['RESULT'].read_text())
rows = data['projection']


class Day(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(app['study'](), data)
        self.assertIn(json.dumps(data, sort_keys=True), app['VIEW'].read_text())

    def test_clocks(self):
        for key, ticks in [('hourly', 24), ('quarter_hour', 96)]:
            x = data[key]
            self.assertEqual(sum(x['counts'].values()), ticks)
            self.assertEqual((x['cycle_end'], x['actions'], x['complement']), (114, 0, None))
        self.assertNotEqual(data['hourly']['counts'], data['quarter_hour']['counts'])

    def test_duty(self):
        self.assertEqual([sum(x['activities'].values()) for x in rows], [35]*24)
        self.assertEqual([(x['hour'], x['overlap']) for x in rows if x['boundary']],
                         [(2, 0), (6, 0), (14, 0), (22, 0)])
        self.assertEqual(sum(x['portions'] for x in rows), 85)
        self.assertIsNone(data['routes']['verified_bridge_arrivals'])
        self.assertEqual(data['routes']['minutes_with_ten_minute_relief'], 14)

    def test_no_boards(self):
        alt = app['study'](())
        for x in alt['projection']:
            self.assertFalse(x['games'])
        self.assertEqual(alt, dict(data, projection=[dict(x, games={}) for x in rows]))

    def test_session_boundaries(self):
        self.assertEqual(app['lounge']([], [], {'go': (1, 2)}), {})
        self.assertEqual(app['lounge']([0], [app['random'].Random(1)], {}), {})
        for i, x in enumerate(rows):
            self.assertLessEqual(2*len(x['games']), x['activities'].get('recreation', 0))
            for k, v in x['games'].items():
                if v == 'continued':
                    self.assertIn(k, rows[i-1]['games'])

    @unittest.skipUnless(os.getenv('ORION_8A_BROWSER'), 'set ORION_8A_BROWSER')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=os.environ['ORION_8A_BROWSER'], args=['--no-sandbox'])
            page = browser.new_page(viewport={'width': 390, 'height': 800})
            page.goto(app['VIEW'].as_uri())
            for i in range(24):
                page.locator('button').nth(i).click(timeout=2000)
                self.assertIn(f'{i:02}:00 crew', page.inner_text('main'))
            self.assertIn('00:54 station', page.inner_text('main'))
            self.assertTrue(page.evaluate('document.body.scrollWidth<=innerWidth'))
            browser.close()


if __name__ == '__main__':
    unittest.main()
