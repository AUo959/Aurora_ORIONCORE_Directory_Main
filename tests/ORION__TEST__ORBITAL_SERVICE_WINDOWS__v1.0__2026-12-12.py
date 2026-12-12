import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__ORBITAL_SERVICE_WINDOWS__v1.0__2026-12-12.py"))


class ServiceTests(unittest.TestCase):
    def test_geometry(self):
        self.assertTrue(326380 < m["radius"]("EM-L1") < 326382)
        self.assertGreater(m["radius"]("EM-L2"), m["R"])
        self.assertAlmostEqual(m["norm"](m["cross"](m["unit"](1))), 1)

    def test_local_unknown(self):
        with self.assertRaises(ValueError):
            m["budget"]("EM", "EM-L5", 0, 72)
        with self.assertRaises(ValueError):
            m["budget"]("SE", "EM-L5", 0, 73)

    def test_grid_and_caps(self):
        rows = list(m["sweep"]())
        self.assertEqual(len(rows), 33)
        self.assertEqual(rows, list(m["sweep"](1024)))
        for source, target, hours, count, lo, mid, hi, small, medium, large in rows:
            self.assertTrue(0 <= small <= medium <= large <= count <= 24)
            if source == "SE":
                self.assertEqual(large, 0)
            elif target.startswith("SE"):
                self.assertEqual(medium, 7 if hours == 72 else 0)
            elif target in ("EM-L1", "EM-L2"):
                self.assertEqual(medium, 24)


if __name__ == "__main__":
    unittest.main()
