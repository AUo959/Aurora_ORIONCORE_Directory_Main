"""9T geometry and recovery regression checks."""
import json
import math
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__SPOKE_RESCUE__v1.0__2026-12-19.py'))
D = M['study']()
C = D['cases']


class Spoke(unittest.TestCase):
    def test_landing(self):
        for mode in C:
            for sign in (-1,1):
                a,b = [M['point'](mode,i,sign) for i in (0,1)]
                self.assertEqual(a[0],-.6)
                self.assertAlmostEqual(math.hypot(*a[1:]),D['rim'])
                self.assertAlmostEqual(math.hypot(*b[1:]),D['hub'])
        self.assertAlmostEqual(C['Parallel']['minimum'],M['S']['section'](14,14.8,2.4,.6)['cylinder_gap'])

    def test_clearance(self):
        for mode in ('Parallel','Diverging','Service passage'):
            self.assertGreater(C[mode]['lower_bound'],0)
        self.assertGreater(D['side_gap'],1.9)
        self.assertLess(D['maintenance_cross'],2)
        self.assertGreater(C['Axial split']['stations'][-1]['gap'],0)
        self.assertGreater(C['Axial split']['stations'][-1]['approach'],0)
        self.assertLess(C['Axial split']['stations'][100]['approach'],0)

    def test_radial(self):
        radius = M['S']['study']()['convergence_radius']
        u = (D['rim']-radius)/(D['rim']-D['hub'])
        self.assertAlmostEqual(M['gap'](*(M['point']('Radial control',u,s) for s in (-1,1))),0)

    def test_ring(self):
        self.assertAlmostEqual(D['ring_limit'],17.4)
        self.assertLess(C['Parallel']['stations'][-1]['ring'],0)
        self.assertGreater(C['Parallel']['stations'][100]['ring'],0)

    def test_recovery(self):
        t = D['timing']
        self.assertEqual(t['retry']['finish']-t['nominal']['finish'],180)
        self.assertLess(t['late']['margin'],0)
        for k in ('seal','common'):
            self.assertIsNone(t[k]['finish'])
            self.assertEqual(t[k]['remaining'],6)

    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))
        with self.assertRaises(ValueError):
            M['point']('Parallel',-1,1)


if __name__ == '__main__':
    unittest.main()
