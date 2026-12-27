import json
import os
from pathlib import Path
import runpy
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INHABITED_OBSERVATORY__v1.0__2026-12-14.py'))
data=api['study']()


class Gallery(unittest.TestCase):
    def test_files(self):
        self.assertEqual(json.loads(api['RESULT'].read_text()),data)
        self.assertIn('const galleryData='+json.dumps(data)+';',api['MODEL'].read_text())

    def test_routes(self):
        for k,values in data['clearance'].items():
            self.assertEqual([x>=.9 for x in values],[True,True,False,True,False,True,False,False])
            self.assertEqual(data["original"][k],[0,0])
            self.assertLess(min(values[:2]),1.25)
            for path in data['routes'][k]:
                self.assertEqual(path[0],data['posts'][k])
                self.assertEqual(abs(path[-1][1]),3)
                self.assertEqual(path[-1][0],85)

    def test_obstruction(self):
        with self.assertRaises(ValueError):
            api['gap']([0,0,0],[1,1,0],[1,1,0],[1,1,1])
        self.assertEqual(api['gap']([0,0,0],[1,0,0],[1,0,0],[1,1,1]),0)

    def test_view(self):
        # Entire screen clears the neighboring envelopes at the post front.
        for k in 'ABC':
            x,y,z=data['posts'][k]
            shift=max(abs(x-edge) for edge in (88.5,91.5))*.45/3.14
            for other in 'ABC':
                if other!=k:
                    self.assertLess(shift+.45,abs(x-data['posts'][other][0]))
            self.assertGreater(y-1,-.1)

    def test_turnover(self):
        self.assertTrue(data['on_time']['handoff'])
        self.assertTrue(data['late']['held_after_end'])
        self.assertEqual(data['on_time']['steps'],86)
        self.assertEqual(data['operator_break']['person_minutes'],1425)
        self.assertEqual(data['heat_kw'],[.81,.93])

    @unittest.skipUnless(os.getenv('ORION_7M_BROWSER'),'Chromium optional')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7M_BROWSER'])
            page=b.new_page()
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(api['MODEL'].as_uri())
            self.assertFalse(errors)
            page.select_option('#turnA','240')
            self.assertEqual(page.inner_text('#countA'),'8,332')
            self.assertEqual(page.inner_text('#countB'),'32,861')
            page.select_option('#post','Relief')
            page.select_option('#access','Upper maintenance')
            self.assertIn('Eligible',page.inner_text('#watch'))
            page.select_option('#arrival','07:55')
            self.assertIn('Hold',page.inner_text('#watch'))
            page.select_option('#access','Aft turn blocked')
            self.assertIn('Live eligible',page.inner_text('#service'))
            page.select_option('#access','Both mouths closed')
            self.assertIn('Closed',page.inner_text('#service'))
            self.assertEqual(page.inner_text('#countB'),'—')
            page.click('#reset')
            page.select_option('#failure','Core offline')
            self.assertIn('Historical only',page.inner_text('#service'))
            self.assertEqual(page.inner_text('#countA'),'49,244')
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
