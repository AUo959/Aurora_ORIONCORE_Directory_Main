import json
import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_CAPSULE__v1.0__2026-12-17.py'))
r=M['study']()


class Capsule(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),r)
        self.assertEqual(M['VIEW'].read_text(),M['render'](r)+'\n')

    def test_geometry(self):
        self.assertGreater(r['width'],2.2)
        self.assertGreater(r['aisle'],.8)
        self.assertGreater(r['diagonal'],1.2)

    def test_reference(self):
        self.assertEqual(r['reference'],1904)

    def test_sensitivity(self):
        for mode in r['modes'].values():
            self.assertLess(mode['Elevated']['margin'],mode['Nominal']['margin'])

    def test_rescue(self):
        self.assertLess(min(M['budget'](8,1.5).values()),3600)
        self.assertGreater(min(M['budget'](6,1.5).values()),3600)


if __name__=='__main__':
    unittest.main()
