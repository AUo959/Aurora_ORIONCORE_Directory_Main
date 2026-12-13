"""Regression checks for the 7C working section."""
import json
import runpy
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
DATA = runpy.run_path(str(ROOT / 'tools/ORION__ANALYSIS__STATION_ARCHITECTURE__v1.0__2026-12-13.py'))['section']()


class Section(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(DATA, json.loads((ROOT / 'catalog/ORION__RESULTS__STATION_ARCHITECTURE__v1.0__2026-12-13.json').read_text()))

    def test_chamber(self):
        self.assertGreater(DATA['sphere_multiple'], 48)
        self.assertEqual(DATA['ring_to_sphere_m'], 26)
        self.assertGreater(DATA['gallery_corner_margin_m'], 50)

    def test_habitation(self):
        rings = DATA['rings']
        self.assertAlmostEqual(rings['readout']['remaining_m3'], 673.24, places=2)
        self.assertLess(rings['wide']['remaining_m3'], 0)
        self.assertAlmostEqual(rings['fast']['radius_m'], rings['readout']['radius_m'])
        self.assertAlmostEqual(rings['fast']['rpm'], 3.464, places=3)

    def test_walk(self):
        near, far = DATA['rings']['readout']['max_walk_m']
        self.assertAlmostEqual(near, 105.35, places=2)
        self.assertEqual(far, 2*near)

    def test_heat(self):
        nominal, lost = DATA['ideal_MW']['300']
        self.assertTrue(18 <= nominal < 18.01)
        self.assertLess(lost, 9.01)
        self.assertGreater(DATA['ideal_MW']['350'][1], 18)

    def test_split(self):
        self.assertEqual(DATA['hours']['shared'], dict(clear=4,total=84,worst=7))
        self.assertEqual(DATA['hours']['split'], dict(clear=24,total=0,worst=0))

    def test_drawing(self):
        svg = ElementTree.parse(ROOT / 'docs/ORION__DIAGRAM__STATION_ARCHITECTURE__v1.0__2026-12-13.svg')
        self.assertEqual(svg.find('.//{*}circle').get('r'), '60')


if __name__ == '__main__':
    unittest.main()
