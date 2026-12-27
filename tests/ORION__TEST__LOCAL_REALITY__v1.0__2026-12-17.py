import json
import os
from pathlib import Path
import runpy
import unittest

Q = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__LOCAL_REALITY__v1.0__2026-12-17.py'))
X = Q['X']
D = Q['Detail']
DATA = json.loads(Q['OUT'].read_text())


class LocalReality(unittest.TestCase):
    def test_replay_cut(self):
        trace = json.loads(Q['P']['OUT'].read_text())
        event = trace['events'][-1]['event_id']
        with self.assertRaises(LookupError):
            Q['inspect'](trace,172,event)
        detail = Q['inspect'](trace,173,event)
        self.assertEqual(detail['events'][0]['new_level'],2.4)
        self.assertIsNone(detail['site'])
        trace['events'][0]['turn'] = 1
        with self.assertRaises(ValueError):
            Q['inspect'](trace,173)

    def test_subdivision(self):
        def descend(k,x,y,n):
            count = Q['allocation'](k,x,y,n)
            if n>1:
                h=n//2
                self.assertEqual(count,sum(descend(k,x+i,y+j,h) for i in (0,h) for j in (0,h)))
            return count
        for seed in (42,43):
            self.assertEqual(descend(Q['branch'](seed),-32,-32,64),1024)
        self.assertNotEqual(D(42).view(0,(0,0)),D(43).view(0,(0,0)))

    def test_separate_readers(self):
        left,right = D(42),D(42)
        for t in (0,1,16,9,30,0):
            a,b = X['poses']('split',t)
            av,_ = left.view(t,a)
            bv,_ = right.view(t,b)
            for p in av.keys() & bv.keys():
                self.assertEqual(av[p],bv[p])
            self.assertEqual(left.view(t,b)[0],bv)
            self.assertEqual(right.view(t,a)[0],av)
            right.cell.cache_clear()

    def test_unseen_evolution(self):
        pose = X['poses']('loop',0)[0]
        old = D(42).view(0,pose)
        now = D(42).view(60,pose)
        self.assertNotEqual(old,now)
        self.assertEqual(now,D(42).view(60,pose))
        self.assertEqual(old,D(42).view(0,pose))

    def test_edge(self):
        view,missing = D(42).view(9,X['poses']('split',9)[1])
        self.assertEqual(missing,{X['HOLE']})
        self.assertNotIn(X['HOLE'],view)
        with self.assertRaises(ValueError):
            Q['run']('cross',2)
        with self.assertRaises(ValueError):
            D(42).region(1,[(32,0)])

    def test_checkpoint(self):
        state = list(Q['eager'](42,2))[-1]
        book = dict(branch=Q['branch'](42),tick=2,bits=''.join(str(state[p]) for p in sorted(state)))
        pin = Q['digest'](book)
        d = D(42,book,pin)
        with self.assertRaises(ValueError):
            d.view(1,(0,0))
        self.assertEqual(d.view(10,(0,0)),D(42).view(10,(0,0)))
        with self.assertRaises(ValueError):
            D(43,book,pin)
        with self.assertRaises(ValueError):
            D(42,dict(book,tick=3),pin)

    def test_reproduction(self):
        self.assertEqual(Q['study'](),DATA)
        self.assertEqual(Q['review'](DATA),Q['VIEW'].read_text())
        self.assertEqual(DATA['cold'][-1]['checksum'],DATA['checkpoint']['checksum'])
        self.assertEqual(DATA['split']['raw']-DATA['split']['unique'],DATA['split']['shared'])

    @unittest.skipUnless(os.getenv('ORION_7X_BROWSER'),'Chromium fixture')
    def test_model(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as w:
            browser=w.chromium.launch(executable_path=os.environ['ORION_7X_BROWSER'],args=['--no-sandbox'])
            for width in (390,1280):
                page=browser.new_page(viewport={'width':width,'height':900},offline=True)
                errors=[]
                page.on('pageerror',lambda e:errors.append(str(e)))
                page.goto(Q['VIEW'].as_uri())
                page.locator('#step').press('Home')
                for _ in range(9):
                    page.locator('#step').press('ArrowRight')
                self.assertTrue(page.locator('#gap').is_visible())
                for k in ('split','apart','loop'):
                    page.locator('[data-k='+k+']').click()
                    page.locator('#end').click()
                    self.assertIn(f"{100*DATA[k]['local']/DATA[k]['eager']:.1f}%",
                                  page.locator('#fraction').inner_text())
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                self.assertFalse(errors)
                page.close()
            browser.close()


if __name__=='__main__':
    unittest.main()
