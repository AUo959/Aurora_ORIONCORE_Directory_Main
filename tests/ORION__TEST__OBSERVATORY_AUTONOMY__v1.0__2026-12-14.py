import json
import os
from pathlib import Path
import runpy
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.py'))
status=api['status']
data=api['study']()


class Autonomy(unittest.TestCase):
    def test_record(self):
        self.assertEqual(json.loads(api['RESULT'].read_text()),data)
        self.assertIn('const autonomy='+json.dumps(data)+';',api['MODEL'].read_text())
        self.assertTrue(api['verified'](data['history'],data['checksum']))
        self.assertFalse(api['verified'](data['history'][:-1],data['checksum']))

    def test_feed(self):
        for lost in ('upper','lower'):
            self.assertEqual(status([lost],0)['mode'],'Live eligible')
            self.assertEqual(status([lost],0,64)['mode'],'Historical only')

    def test_roles(self):
        self.assertFalse(api['coverage']([{'watch','engineering'}]))
        self.assertFalse(api['coverage']([{'watch'},{'watch'}]))
        self.assertTrue(api['coverage']([{'engineering'},{'watch'}]))

    def test_authority(self):
        for faults in (['core'],['fiber'],['upper','lower']):
            self.assertEqual(status(faults,0)['mode'],'Historical only')
            self.assertEqual(status(faults+['cache'],0)['mode'],'Closed')
        for fault in ('room','watch'):
            self.assertEqual(status([fault],0)['mode'],'Closed')

    def test_exhaustion(self):
        for faults,minutes in ((['power'],180),(['cooling'],1000/9),(['upper','lower'],100)):
            self.assertEqual(status(faults,minutes-.01)['mode'],'Historical only')
            self.assertEqual(status(faults,minutes+.01)['mode'],'Closed')

    def test_journal(self):
        j=api['journal'](60)
        self.assertEqual(j['delivered'],list(range(1,20)))
        self.assertEqual(j['held'],list(range(20,61)))
        self.assertEqual(j['drain_steps'],3)
        self.assertEqual(api['journal'](20,link=8)['pending'],list(range(1,20)))
        self.assertFalse(api['journal'](19)['held'])

    @unittest.skipUnless(os.getenv('ORION_7L_BROWSER'),'set Chromium path')
    def test_ui(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7L_BROWSER'])
            page=b.new_page()
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(api['MODEL'].as_uri())
            self.assertFalse(errors)
            for name,scenario in data['cases'].items():
                page.select_option('#failure',name)
                self.assertIn(scenario['mode'],page.inner_text('#service'))
            page.select_option('#failure','Both tubes lost')
            page.fill('#elapsed','100')
            self.assertIn('Closed',page.inner_text('#service'))
            page.click('#reset')
            page.select_option('#fault','trunk')
            self.assertIn('Historical only',page.inner_text('#service'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
