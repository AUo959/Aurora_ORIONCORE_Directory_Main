"""Run directly from the repository root."""
import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__STATION_INTEGRATION__v1.0__2026-12-18.py'))


class Integration(unittest.TestCase):
    def test_stay(self):
        data = M['results']()
        self.assertLess(data['original']['sample_min'], .001)
        self.assertGreater(data['revised']['polyline_margin'], 3.24)
        self.assertAlmostEqual(data['revised']['landing'][1]*60/66, -52)
        self.assertAlmostEqual(data['original']['landing'][1], -59.4)
        self.assertLess(M['screen'](list(M['rail'](0)))['polyline_margin'], 0)

    def test_separation(self):
        service = M['service']
        self.assertEqual(service(), {'Engineering': None, 'Core threshold': None})
        self.assertEqual(service(['Engineering']), {'Engineering': 35.5, 'Core threshold': None})
        self.assertEqual(service(['Core threshold']), {'Engineering': None, 'Core threshold': 25.5})
        self.assertEqual(service()['Engineering'], None)

    def test_snapshot(self):
        data = M['results']()
        self.assertEqual(json.loads(M['OUT'].read_text()), data)
        self.assertEqual(M['VIEW'].read_text(), M['render'](data))


if __name__ == '__main__':
    unittest.main()
