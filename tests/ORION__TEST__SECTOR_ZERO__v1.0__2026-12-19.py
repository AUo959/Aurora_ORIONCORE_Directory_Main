import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__SECTOR_ZERO__v1.0__2026-12-19.py'))
D = M['study']()
section = M['section']


class Sector(unittest.TestCase):
    def test_routes(self):
        self.assertEqual(section(14,12,2.4,.6)['routes'],0)
        self.assertEqual(section(12,14.8,2.4,.6)['routes'],1)
        self.assertEqual(section(14,14.8,2.4)['routes'],1)
        self.assertEqual(section(14,14.8,2.4,.6)['routes'],2)
        self.assertAlmostEqual(section(14,14.8,2)['near'],2)

    def test_partition(self):
        for t in D['trials']:
            for side in 'AB':
                pos = -D['arc']/2
                for r in t['rooms']:
                    if r['side']!=side:
                        continue
                    if abs(pos+t['bay']/2)<1e-6:
                        pos += t['bay']
                    self.assertAlmostEqual(r['start'],pos)
                    self.assertGreater(r['length'],0)
                    pos += r['length']
                self.assertAlmostEqual(pos,D['arc']/2)

    def test_envelopes(self):
        for t in D['trials']:
            self.assertGreater(t['slot_margin'],0)
            self.assertGreater(t['cylinder_gap'],0)
            self.assertAlmostEqual(t['below'],1)
            self.assertAlmostEqual(t['above'],.9)
            self.assertAlmostEqual(t['near']+t['far']+t['lock']+.4+2*D['half'],t['width']-1)

    def test_equipment(self):
        for t in D['trials']:
            lengths={r['name']:r['length'] for r in t['rooms']}
            for k in ('Clean water','Waste hold'):
                self.assertGreaterEqual(lengths[k],5.7)
            self.assertGreaterEqual(lengths['Removal'],2.5)
            self.assertEqual(lengths['Shelter'],12)
            self.assertEqual(lengths['W plant'],12)

    def test_fixed_angle_conflict(self):
        self.assertLess(D['hub_spacing'],2*D['rad'])
        self.assertAlmostEqual(D['convergence_radius'],56.77,delta=.03)

    def test_rebuild(self):
        self.assertEqual(len(D['trials']),16)
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))
        with self.assertRaises(ValueError):
            section(11,12,2)


if __name__ == '__main__':
    unittest.main()
