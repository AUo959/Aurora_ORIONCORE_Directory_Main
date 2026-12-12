import json
import runpy
import unittest

m = runpy.run_path("tools/ORION__ANALYSIS__CONSTELLATION_ARCHAEOLOGY__v1.0__2026-12-12.py")


class Archaeology(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(m["FILE"].read_text())

    def test_sources(self):
        rows = m["audit"](self.data)
        self.assertEqual(rows[5], "6. **[Link Reserved]**")
        self.assertEqual(rows[7], "8. **[Retired]**")
        self.assertIn("Heliotrope", rows[8])

    def test_digest(self):
        self.data["appendix"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "appendix"):
            m["audit"](self.data)

    def test_missing_slot(self):
        self.data["august"]["ranges"] = [[418, 425]]
        with self.assertRaisesRegex(ValueError, "roster mismatch"):
            m["audit"](self.data)


if __name__ == "__main__":
    unittest.main()
