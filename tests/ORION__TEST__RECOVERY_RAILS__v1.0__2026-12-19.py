import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__RECOVERY_RAILS__v1.0__2026-12-19.py'))
D = M['study']()
OK = dict(joints=True,brakes=True,backup=True,isolated=True,aligned=True,latch=True)


def test_run(fault='Drive A seized', target='Original', **kw):
    return M['response']('Gap insert',fault,50,target,**{**OK,**kw})


class Rails(unittest.TestCase):
    def test_bounds(self):
        a,b,c = D['packages'].values()
        self.assertFalse(a['fit'])
        self.assertTrue(b['fit'] and c['fit'])
        self.assertLess(b['old_margin'],0)
        self.assertGreater(b['park_margin'],0)
        self.assertGreater(b['transient_over'],0)
        self.assertLess(b['joint_fraction'],c['joint_fraction'])

    def test_proofs(self):
        for proof in OK:
            for value in (None, False, 1):
                self.assertNotIn('handback',test_run(**{proof:value})['status'])
        for fault in ['Shoe jam','Support lost','Brake unproved']:
            self.assertIsNone(test_run(fault)['travel_s'])

    def test_directions(self):
        for fault in ('Power lost','Drive A seized','Drive B seized'):
            for target in ('Original','Rescue'):
                self.assertEqual(test_run(fault,target)['status'],'Conditional handback to '+target)
        self.assertGreater(test_run()['travel_s'],test_run(target='Rescue')['travel_s'])

    def test_stopping(self):
        self.assertAlmostEqual(test_run()['skew'],.00375)
        self.assertAlmostEqual(test_run(speed=.05)['skew'],.01)
        self.assertEqual(test_run(speed=.05)['status'],'Skew limit exceeded')
        self.assertEqual(test_run(delay=.4)['status'],'Skew limit exceeded')
        self.assertEqual(test_run('Power lost',backup=False)['status'],'Await independent drive')
        self.assertEqual(M['response']('Gap insert','Power lost',100,'Rescue',**OK)['status'],
                         'End stop required')

    def test_clock(self):
        self.assertEqual(D['clocks'],[1139,1037])
        self.assertGreater(1800-D['clocks'][0]-test_run()['travel_s'],0)

    def test_snapshot(self):
        self.assertEqual(len(D['trials']),144)
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))


if __name__ == '__main__':
    unittest.main()
