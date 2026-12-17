import json
import os
from pathlib import Path
import runpy
import unittest

P = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__EXPEDITION__v1.0__2026-12-17.py'))
DATA = json.loads(P['OUT'].read_text())


class Expedition(unittest.TestCase):
    def test_repeat(self):
        self.assertEqual(P['study'](), DATA)
        self.assertEqual(P['VIEW'].read_text(), P['review'](DATA))

    def test_source_filter(self):
        event = DATA['events'][0]
        self.assertTrue(P['relevant'](event))
        self.assertFalse(P['relevant'](dict(event,category='energy')))
        self.assertFalse(P['relevant'](dict(event,destination_faction='galactic_union')))
        self.assertFalse(P['relevant'](dict(DATA['events'][-1],faction_id='another')))

    def test_reference_sources_are_not_replay_state(self):
        trial = DATA['reference_trial']
        self.assertEqual(len(trial['sources']),11)
        self.assertEqual(trial['missing'],0)
        self.assertEqual(trial['counts']['locations'],40)
        self.assertEqual(len(trial['name_hits']['polity_prime_construct']),2)
        self.assertTrue(all(not hits for k,hits in trial['name_hits'].items() if k.startswith('loc_')))
        self.assertNotIn('archives/recovered_prototypes',P['VIEW'].read_text())

    def test_progress(self):
        self.assertEqual(DATA['first'],173)
        self.assertEqual(DATA['prior_diffusion'],{'prime_construct':19,'ai_warlord':27})
        rows = DATA['track']
        self.assertEqual(rows[139]['galaxy'],48)
        for i,r in enumerate(rows):
            before = rows[i-1]['progress'] if i else 0
            self.assertAlmostEqual(before+r['rate']-(5 if r['turn']==173 else 0),
                                   r['progress'],places=5)
        self.assertEqual(len({e['event_id'] for e in DATA['events']}),47)

    def test_no_inferred_descent(self):
        sites = [x for x in DATA['context'] if x['kind']=='locations']
        self.assertEqual(len(sites),3)
        self.assertTrue(all(x['placement']=='unplaced' for x in sites))
        self.assertEqual(DATA['runtime']['locations'],0)
        self.assertEqual(DATA['runtime']['missing_sources'],11)
        for field in ('event_location','event_participants','local_geometry'):
            self.assertIsNone(DATA[field])

    @unittest.skipUnless(os.environ.get('ORION_7X_BROWSER'),'Chromium fixture')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as w:
            browser = w.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'],
                                        args=['--no-sandbox'])
            for width in (390,1280):
                page = browser.new_page(viewport={'width':width,'height':900},offline=True)
                errors = []
                page.on('pageerror',lambda exc:errors.append(str(exc)))
                page.goto(P['VIEW'].as_uri())
                self.assertIn('2.4',page.locator('#events').inner_text())
                page.get_by_text('First transfers',exact=True).click()
                self.assertEqual(page.locator('#events code').count(),2)
                page.locator('#seek').press('ArrowRight')
                self.assertEqual(page.locator('#turn').inner_text(),'Turn 4')
                page.get_by_text('People · affiliation only').click()
                self.assertIn('Selia Trask',page.locator('#context').inner_text())
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                self.assertFalse(errors)
                page.close()
            browser.close()


if __name__=='__main__':
    unittest.main()
