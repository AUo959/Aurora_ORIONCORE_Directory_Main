import json
from itertools import permutations
import os
from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__BERTH_ALLOCATION__v1.0__2026-12-17.py'))
run, messages = M['simulate'], M['messages']


class Berth(unittest.TestCase):
    def test_receipt_order(self):
        expected = run(messages())
        for order in permutations(messages()):
            self.assertEqual(run(order+order),expected)
        with self.assertRaises(ValueError):
            run(messages()+messages(13))

    def test_local_cut(self):
        late = run(messages(13))['frames']
        unseen = run(messages(None))['frames']
        self.assertEqual(late[:12],unseen[:12])
        self.assertTrue(late[12]['verified'])
        self.assertEqual(late[12]['berth'],'equipment')
        self.assertEqual(run(messages())['frames'][11]['berth'],'supplies')

    def test_tie(self):
        for order in permutations(messages(None,True)):
            result = run(order)
            self.assertEqual(result['done'],{})
            self.assertEqual(result['frames'][-1]['reason'],'precedence unresolved')
        self.assertEqual(run(messages(13,True))['frames'][12]['berth'],'supplies')

    def test_reserve(self):
        for power,count in ((0,0),(7,0),(8,1),(12,1),(15,1),(16,2)):
            result = run(messages(),power=power)
            self.assertEqual(len(result['done']),count)
            row = result['frames'][-1]
            self.assertEqual(row['port_left'],power-8*count)
            self.assertEqual(row['disembarked'],6*count)

    def test_resource_balance(self):
        for method in ('queue','verified','grace'):
            for delay in range(11):
                last = [24,24]
                for x in run(messages(13),method,delays=(0,delay))['frames']:
                    now = list(x['aboard'].values())
                    self.assertIn(sum(last)-sum(now),(0,6))
                    self.assertTrue(all(a>=b>=0 for a,b in zip(last,now)))
                    self.assertEqual(x['used']+x['missed'],2*x['t'])
                    self.assertEqual(x['stock']+x['used']+now[1],36)
                    self.assertGreaterEqual(min(x['ship_energy'].values()),0)
                    last = now

    def test_review_cost(self):
        def costs(t,policy):
            x = run(messages(t),policy)['frames'][-1]
            return x['missed'],x['idle_ticks']
        self.assertEqual(costs(13,'verified'),(18,3))
        self.assertEqual(costs(13,'grace'),(12,8))
        self.assertEqual(costs(None,'grace'),(20,4))
        self.assertEqual(run(messages(),delays=(0,1))['frames'][11]['berth'],'equipment')

    def test_artifacts(self):
        d = M['study']()
        self.assertEqual(d,json.loads(M['OUT'].read_text()))
        self.assertEqual(M['VIEW'].read_text(),M['review'](d))
        self.assertEqual(len(d['cases']),36)

    @unittest.skipUnless(os.getenv('ORION_7X_BROWSER'),'Chromium')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as w:
            browser=w.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'],args=['--no-sandbox'])
            for width in (390,1280):
                page=browser.new_page(viewport={'width':width,'height':900},offline=True)
                page.goto(M['VIEW'].as_uri())
                self.assertIn('equipment',page.locator('#status h2').inner_text())
                page.select_option('#policy','grace')
                self.assertIn('supplies',page.locator('#status h2').inner_text())
                page.select_option('#power','7')
                self.assertIn('insufficient',page.locator('#status h2').inner_text())
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                page.close()
            browser.close()


if __name__=='__main__':
    unittest.main()
