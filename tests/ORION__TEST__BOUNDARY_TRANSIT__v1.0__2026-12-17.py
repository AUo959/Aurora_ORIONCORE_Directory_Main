from dataclasses import replace
from itertools import permutations
import json
import os
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__BOUNDARY_TRANSIT__v1.0__2026-12-17.py'))
BOOK = R['ledger'](5)
PIN = R['pin']
DATA = json.loads(R['OUT'].read_text())


class Transit(unittest.TestCase):
    def test_all_arrival_orders(self):
        cut = 17
        ref = list(R['continuous'](BOOK))[cut]
        for order in permutations(BOOK):
            self.assertEqual(R['recover'](order+order,cut,PIN(BOOK,cut)),ref)

    def test_missing_or_altered(self):
        for i,row in enumerate(BOOK):
            with self.assertRaises(ValueError):
                R['recover'](BOOK[:i]+BOOK[i+1:],24,PIN(BOOK,24))
            with self.assertRaises(ValueError):
                R['recover'](BOOK+(replace(row,units=99),),24,PIN(BOOK,24))
        with self.assertRaises(ValueError):
            R['recover'](BOOK,24,PIN(R['ledger'](),24))
        self.assertIsNone(R['local_view'](BOOK[:-1],17,PIN(R['inbox'](BOOK,17),17)))
        self.assertIsNone(R['local_view']([],17,None))

    def test_no_early_knowledge(self):
        normal = R['ledger']()
        for t in range(10):
            self.assertEqual(R['inbox'](BOOK,t),R['inbox'](normal,t))
        self.assertNotEqual(R['inbox'](BOOK,10),R['inbox'](normal,10))
        self.assertEqual(PIN(BOOK,6),PIN(normal,6))
        self.assertNotEqual(PIN(BOOK,7),PIN(normal,7))
        delayed = DATA['cases']['delayed']['states']
        self.assertEqual(delayed[9]['destination']['eta'],12)
        self.assertEqual(delayed[10]['destination']['eta'],17)
        self.assertFalse(delayed[16]['destination']['received'])
        self.assertEqual(delayed[17]['destination']['arrived'],6)

    def test_no_dispatch(self):
        for x in R['continuous'](()):
            self.assertEqual(x['people'],[6,0,0])
            self.assertEqual(x['spent'],0)
            self.assertEqual(x['source'],48+x['tick'])

    def test_balances_and_clock(self):
        for delay in range(11):
            for r in R['trial'](R['ledger'](delay))['states']:
                t = r['tick']
                self.assertEqual(r['spent'],2*min(10+delay,max(t-2,0)))
                self.assertEqual(r['energy_left']+r['spent'],40)
                self.assertEqual(sum(r['people']),6)
                self.assertEqual(r['aboard'],24 if 2<=t<12+delay else 0)
                d = r['destination']
                self.assertEqual(r['source']+r['aboard']+d['stock']+d['used'],60+t)
        with self.assertRaises(ValueError):
            R['ledger'](11)

    def test_scarcity(self):
        self.assertEqual([x['unserved'] for x in DATA['sweep']],[12,12,14,16,18,20,22,24,26,28,30])
        self.assertEqual(DATA['cases']['delayed']['states'][-1]['destination']['stock'],8)

    def test_report(self):
        self.assertEqual(R['study'](),DATA)
        self.assertEqual(R['VIEW'].read_text(),R['review'](DATA))
        self.assertIsNone(DATA['references']['route'])

    @unittest.skipUnless(os.getenv('ORION_7X_BROWSER'),'Chromium')
    def test_review(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as w:
            browser=w.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'],args=['--no-sandbox'])
            for width in (390,1280):
                page=browser.new_page(viewport={'width':width,'height':900},offline=True)
                page.goto(R['VIEW'].as_uri())
                self.assertIn('12',page.locator('#local').inner_text())
                page.get_by_text('10 · Update').click()
                self.assertIn('17',page.locator('#local').inner_text())
                page.get_by_text('12 · Due').click()
                page.locator('[data-k=scheduled]').click()
                self.assertIn('confirmed',page.locator('#local').inner_text())
                page.locator('[data-k=cancelled]').click()
                self.assertIn('No notice',page.locator('#local').inner_text())
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                page.close()
            browser.close()


if __name__=='__main__':
    unittest.main()
