import json
import os
from pathlib import Path
import runpy
import unittest

T = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.py'))
run = T['simulate']
data = json.loads(T['OUT'].read_text())
mixed = data['runs']['mixed']


class Adaptation(unittest.TestCase):
    def test_reproduce(self):
        self.assertEqual(T['study'](),data)
        self.assertEqual(T['VIEW'].read_text(),T['review'](data))

    def test_prior_rule(self):
        for at in (12,13,None):
            s = T['S']
            old = s['simulate'](s['messages'](at),power=12)['frames'][22]
            new = run('baseline',[at])['history'][0]
            self.assertEqual(new['aboard'],old['aboard'])
            self.assertEqual(new['missed']+10,old['missed'])
            self.assertEqual(new['ashore'],old['disembarked'])

    def test_balance(self):
        for group in [*data['runs'].values(),data['thresholds']]:
            for case in group.values():
                bank = used = 0
                for i,r in enumerate(case['history'],1):
                    self.assertEqual(12+bank+r['extra'],r['handling']+r['stored']+r['unused']+r['capital'])
                    bank = r['stored']
                    used += 24-r['missed']
                    self.assertEqual(i*24,r['aboard']['supplies']+used+r['stock'])
                    self.assertEqual(r['handling']*3,sum(r['delivered'].values()))
                    for slot in r['slots']:
                        self.assertEqual(len(set(slot)),len(slot))
                        self.assertLessEqual(len(slot),2)
                manifests = list(case['manifests'].values())
                self.assertEqual(sum(m['riders'] for m in manifests)+r['ashore'],144)
                self.assertEqual(sum(m['aboard'] for m in manifests)+case['handling']*3,576)
                for m in manifests:
                    self.assertGreaterEqual(m['remaining_energy'],4)
                    if m['status']=='withdrawn':
                        self.assertEqual(m['riders'],6)
                        self.assertGreater(m['aboard'],0)

    def test_change_only_after_review(self):
        self.assertEqual(mixed['baseline'],mixed['review'])
        self.assertEqual(mixed['adaptive']['history'][:2],mixed['baseline']['history'][:2])
        self.assertEqual(mixed['adaptive']['change_from'],3)
        self.assertEqual([r['extra'] for r in mixed['adaptive']['history'][:5]],[0,0,0,0,4])
        self.assertEqual(mixed['rules']['extra'],0)
        self.assertEqual(mixed['rules']['missed'],76)
        self.assertEqual(mixed['adaptive']['missed'],56)

    def test_no_trigger_without_stress(self):
        abundant = run('adaptive',[12]*12,power=16)
        self.assertIsNone(abundant['review_after'])
        self.assertIsNone(abundant['change_from'])
        self.assertEqual(abundant['history'][-1]['pressure'],0)
        self.assertEqual(run('adaptive',[12]*3,arrivals=[('supplies',)]*3)['missed'],0)

    def test_no_foresight(self):
        self.assertEqual(run('adaptive',[13,None,12])['history'],
                         run('adaptive',[13,None,12,13])['history'][:3])
        for p in T['POLICIES']:
            self.assertEqual(run(p,[13,None,12]),run(p,[13,None,12],arrivals=[('supplies','equipment')]*3))

    def test_resource_ceiling(self):
        self.assertEqual(mixed['lots']['handling'],mixed['parallel']['handling'])
        self.assertEqual(mixed['lots']['handling'],144)
        self.assertEqual([sum(r['missed']>0 for r in mixed[k]['history'])
                          for k in ('baseline','lots')],[4,9])
        self.assertEqual(mixed['bank']['handling'],144)
        self.assertGreater(mixed['parallel']['history'][-1]['withdrawn'],mixed['lots']['history'][-1]['withdrawn'])
        self.assertEqual(data['thresholds']['5']['missed'],80)

    @unittest.skipUnless(os.getenv('ORION_7X_BROWSER'),'Chromium')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as w:
            browser=w.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'],args=['--no-sandbox'])
            for width in (390,1280):
                page=browser.new_page(viewport={'width':width,'height':900},offline=True)
                page.goto(T['VIEW'].as_uri())
                self.assertIn('56',page.locator('.chosen').inner_text())
                page.select_option('#timing','threshold')
                page.select_option('#policy','5')
                self.assertIn('80',page.locator('.chosen').inner_text())
                page.locator('#chart button').last.click()
                self.assertIn('Period 12',page.locator('#detail').inner_text())
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                page.close()
            browser.close()


if __name__=='__main__':
    unittest.main()
