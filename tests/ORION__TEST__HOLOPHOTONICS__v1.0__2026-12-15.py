import json
import math
import os
from pathlib import Path
import runpy
import unittest

m=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__HOLOPHOTONICS__v1.0__2026-12-15.py'))
q=m['study']()


class Optics(unittest.TestCase):
    def test_records(self):
        self.assertEqual(q,json.loads(m['RESULT'].read_text()))
        self.assertEqual(q,json.loads(m['VIEW'].read_text().split('const data = ')[1].split(';')[0]))

    def test_registration(self):
        self.assertEqual(m['X']['read'](m['X']['REV'],tuple(m['TARGET'][::2]))[-1],'arch')
        self.assertTrue(m['X']['visible'](15))
        for pair in q['stereo']:
            self.assertNotEqual(pair[0]['source'],pair[1]['source'])
            for r in pair:
                s=r['source']
                e=r['eye']
                ratio=r['metres']/math.dist(s,e)
                self.assertLess(ratio,1)
                self.assertLess(math.dist(m['line'](e,s,ratio),m['TARGET']),1e-10)
                if r['surface']=='shell':
                    self.assertAlmostEqual(math.hypot(*s),60)
                else:
                    self.assertAlmostEqual(s[1],-52)
                    self.assertLess(math.hypot(s[0],s[2]),22)

    def test_occlusion(self):
        self.assertEqual([r['occluded'] for r in q['rays']],[True,False,False])
        self.assertEqual(q['split'],dict(count=62,floor=0,blocked=5))
        self.assertEqual(q['shadow'],[True,False])
        self.assertEqual(m['render'](q['rays'][0],valid=False),'unknown')

    def test_floor(self):
        self.assertEqual(q['endpoints'][2]['outputs'],['occluded','visible','unavailable'])
        self.assertEqual(q['below']['surface'],'floor')
        self.assertLess(math.dist(q['below']['eye'],q['below']['source']),q['below']['metres'])
        self.assertAlmostEqual(q['rays'][2]['source'][0],15+51.2*1.6/52)

    def test_reflection(self):
        for e,v in zip(m['EYES'],q['mirror']):
            self.assertFalse(v['occluded'])
            self.assertAlmostEqual(v['point'][2],6)
            self.assertAlmostEqual(v['length'],math.dist(e,[15,-50.4,12]))
            self.assertAlmostEqual((6-e[2])/math.dist(e,v['point']),6/math.dist(v['point'],m['TARGET']))

    def test_budget(self):
        self.assertEqual(len(q['scenarios']),54)
        for row in q['scenarios']:
            self.assertAlmostEqual(row['station_MW'],17.154+row['synthesis_MW']+row['surface_MW'])
            self.assertEqual(row['thermal'],min(row['cold_margin_MW'],row['hot_margin_MW'])>=0)
        self.assertEqual(sum(r['thermal'] for r in q['scenarios']),22)
        self.assertEqual(sum(r['allocation'] for r in q['scenarios']),21)
        self.assertAlmostEqual(m['budget'](6,1,5,1)['raw_Tbps'],4*m['budget'](6,2,5,1)['raw_Tbps'])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            m['trace']([60,0,0],m['TARGET'])
        with self.assertRaises(ValueError):
            m['budget'](6,0,5,1)

    @unittest.skipUnless(os.getenv('ORION_7Y_BROWSER'),'chromium')
    def test_view(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['ORION_7Y_BROWSER'])
            p=b.new_page()
            errors=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.goto(m['VIEW'].as_uri())
            self.assertIn('occluded',p.inner_text('#walkers'))
            p.uncheck('#block')
            self.assertNotIn('occluded',p.inner_text('#walkers'))
            p.uncheck('#online')
            self.assertIn('unavailable',p.inner_text('#bridge'))
            self.assertIn('17.936',p.inner_text('#ledger'))
            p.select_option('#views','6000000')
            self.assertIn('Cooling exceeded',p.inner_text('#ledger'))
            p.set_viewport_size(dict(width=390,height=844))
            self.assertTrue(p.evaluate('document.documentElement.scrollWidth<=390'))
            self.assertFalse(errors)
            b.close()


if __name__=='__main__':
    unittest.main()
