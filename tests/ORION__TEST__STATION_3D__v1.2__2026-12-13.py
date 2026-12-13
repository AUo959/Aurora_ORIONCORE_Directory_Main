"""7H offline geometry and optional real-browser interaction checks."""
import json
import os
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT/'docs/ORION__MODEL__STATION_3D__v1.2__2026-12-13.html'
SCRIPT = PAGE.read_text().split('<script>')[1].split('</script>')[0]


def reference(topic):
    path, = (ROOT/'catalog').glob('ORION__RESULTS__'+topic+'__*.json')
    return json.loads(path.read_text())


class Station(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Exercise the exact calculation functions embedded in the standalone file.
        body = SCRIPT[SCRIPT.index('const pi='):SCRIPT.index('const views=')]
        body += SCRIPT[SCRIPT.index('const history808'):SCRIPT.index('function update')]
        body = re.sub(r"^\$\('layout'\).*", '', body, flags=re.M)
        body += """
const s=Object.fromEntries(params.map(p=>[p[0],p[5]]));
let baseline=checks(s),initial=conflicts(s);
let changed=conflicts({...s,pad:3});
slots=[225,45,90,180,0,270];
let alternate=conflicts({...s,pad:3});
let a=envelope(s,0), b={...a,x:s.dock+2*a.half};
console.log(JSON.stringify({history808,reference:mission('Reference'),full:mission('All compute'),
 row:mission('Row A offline'),loop:mission('One loop'),dark:mission('Both links lost'),budget:structure(s),old:structure({...s,bore:7}),
  bigger:structure({...s,shield:17}),ships,decks,baseline,initial,changed,alternate,
 axial:[overlaps(a,a),overlaps(a,b)],clash:checks({...s,plant:210,diam:180,bands:3})}));
"""
        cls.data = json.loads(subprocess.check_output(['node','-e',body]))

    def test_evidence(self):
        import hashlib
        result=reference('CORE_OBSERVATORY')
        self.assertEqual(result['repeat_matches'],[True]*6)
        self.assertEqual(self.data['history808'],[x['records'] for x in result['runs'][0]['windows']])
        self.assertEqual([r['seed'] for r in result['runs']],[808,808,42])
        self.assertEqual(result['engine_sha256'],hashlib.sha256(
            (ROOT/'GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine_advanced.py').read_bytes()).hexdigest())
        for a,b in zip(result['runs'][0]['windows'],result['runs'][1]['windows']):
            for k in ('state_sha256','ledger_sha256'):
                self.assertEqual(a[k],b[k])
        self.assertNotEqual(result['runs'][0]['windows'][-1]['ledger_sha256'],
                            result['runs'][2]['windows'][-1]['ledger_sha256'])

    def test_power(self):
        self.assertEqual(self.data['reference']['power'],4100)
        self.assertEqual(self.data['full']['margin'],-250)
        self.assertEqual(self.data['loop']['cooling'],240)
        self.assertEqual(self.data['loop']['flow'],56.5)

    def test_isolation(self):
        self.assertEqual(self.data['row']['shortfall'],6)
        self.assertEqual(self.data['row']['copies'],1)
        self.assertFalse(self.data['dark']['visible'])
        self.assertEqual(self.data['dark']['active'],14)
        self.assertEqual(self.data['reference']['ram'],112)

    def test_mass(self):
        m = self.data['budget']
        self.assertEqual(m,reference('STRUCTURAL_BUDGET'))
        self.assertEqual(m['n'],20)
        for k in range(3):
            self.assertAlmostEqual(m['tonnes'][k],sum(r[1]*r[k+2] for r in m['items'])/1000)
        self.assertAlmostEqual(m['tonnes'][1],7448.43,places=2)

    def test_bearing(self):
        self.assertAlmostEqual(self.data['old']['deckGap'],-1.116,places=3)
        self.assertAlmostEqual(self.data['budget']['deckGap'],.384,places=3)

    def test_shield(self):
        self.assertLess(self.data['budget']['shieldMargin'],0)
        self.assertGreater(self.data['bigger']['shieldMargin'],0)
        self.assertGreater(self.data['bigger']['tonnes'][1],self.data['budget']['tonnes'][1])

    def test_loads(self):
        m=self.data['budget']
        self.assertEqual(m['cell'],[56.6,22.4,15.2])
        self.assertAlmostEqual(m['doorMN'],34.49,places=2)
        self.assertAlmostEqual(m['sphereMN'],1145.68,places=2)
        self.assertAlmostEqual(m['tensionMN'],.875,places=3)

    def test_ships(self):
        expected = reference('SHUTTLE_COMPLEX')['shuttles']
        self.assertEqual(self.data['ships'],[[v['name'],*v['hull']] for v in expected.values()])

    def test_decks(self):
        decks = reference('PHYSICAL_STATION')['decks']
        rows = [[(n.lower().replace('service ',''),w) for n,w in deck] for deck in decks.values()]
        self.assertEqual([[(n.lower().replace('orion ',''),w) for n,w in deck]
                          for deck in self.data['decks']],rows)

    def test_reference(self):
        self.assertEqual(self.data['initial'],[])
        self.assertAlmostEqual(self.data['baseline']['Sector corner'],.684,places=3)
        self.assertEqual(self.data['baseline']['Wheel → ship'],24.8)
        self.assertEqual(self.data['baseline']['Trunk → sphere'],0)

    def test_trial(self):
        self.assertEqual(self.data['changed'],[['Pioneer','Lacewing'],['Lacewing','Hangar']])
        self.assertEqual(self.data['alternate'],[])
        self.assertEqual(self.data['axial'],[True,False])

    def test_interference(self):
        for name in ('Wheel → sphere','Bank → ship','Trunk → sphere'):
            self.assertLess(self.data['clash'][name],0)

    @unittest.skipUnless(os.getenv('ORION_7H_BROWSER'), 'set ORION_7H_BROWSER to Chromium executable')
    def test_browser(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ['ORION_7H_BROWSER'])
            page=browser.new_page(viewport=dict(width=1366,height=820))
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto(PAGE.as_uri())
            for view in ('Core','Gallery','Bearing','Spine','Side','Aft','Arena','Wheel','Decks','Docks','Overview'):
                page.get_by_role('button',name=view,exact=True).click()
                self.assertGreater(page.evaluate('renderList.length'),10)
            page.evaluate("preset('Core')")
            page.select_option('#case',label='Row A offline')
            self.assertIn('Short by 6',page.inner_text('#compute'))
            self.assertEqual(page.evaluate("Object.keys(info).filter(n=>n.includes(' / ')).length"),20)
            page.evaluate("preset('Gallery')")
            page.select_option('#case',label='Both links lost')
            self.assertEqual(page.evaluate("faces.filter(f=>f.part==='Local scene').length"),0)
            page.click('#reset')
            page.click('#doors')
            page.locator('#shield').fill('17')
            self.assertGreater(page.evaluate('structure(state).shieldMargin'),0)
            page.locator('#bands').fill('3')
            self.assertIn('38,816',page.inner_text('#budget'))
            page.locator('#pad').fill('3')
            self.assertIn('Pioneer + Lacewing',page.inner_text('#verdict'))
            page.select_option('#layout',label='Trial B')
            self.assertEqual(page.evaluate('conflicts(state).length'),0)
            page.select_option('#shell',label='Transparent')
            page.select_option('#parts',label='Observatory')
            self.assertIn('120 m',page.inner_text('#readout'))
            page.click('#spin')
            page.wait_for_timeout(200)
            self.assertGreater(page.evaluate('angle'),0)
            page.click('#reset')
            page.wait_for_timeout(120)
            self.assertEqual(page.evaluate('[angle,playing,state.bands]'),[0,False,1])
            page.set_viewport_size(dict(width=390,height=844))
            page.click('#lThermal')
            self.assertFalse(page.evaluate('visible.Thermal'))
            self.assertEqual(page.evaluate('document.documentElement.scrollWidth'),390)
            self.assertFalse(errors)
            browser.close()


if __name__ == '__main__':
    unittest.main()
