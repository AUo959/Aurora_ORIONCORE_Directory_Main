import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.py"))
build, cfg = m["build"], m["CFG"]


class IndustrialCapacity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = m["sources"]()

    def test_scope(self):
        self.assertAlmostEqual(self.inputs[0], 19.5144)
        self.assertEqual(self.inputs[1], 15)

    def test_conservation(self):
        for name, (share, local) in cfg["strategies"].items():
            result = build(self.inputs, 120, name)
            self.assertEqual(result["status"], "complete")
            rows = result["history"]
            for key, fraction in (("earth", 1-share), ("moon", share)):
                self.assertAlmostEqual(sum(x[key] for x in rows)*cfg["retention"],
                                       m["TARGET"]*fraction)
            self.assertAlmostEqual(sum(x["plant"] for x in rows), 1500 if share else 0)
            for x in rows:
                self.assertLessEqual(x["lift"], 12000.00001)
                self.assertLessEqual(x["ore"], cfg["ore_t"])
                self.assertLessEqual(x["fuel"], cfg["tank_t"]*cfg["turns"])
                self.assertAlmostEqual(x["feed"]*.1, x["fuel"] if local else 0)
                self.assertLessEqual(x["workers"], 400.00001)
                if x["year"] < 2045:
                    self.assertEqual(x["moon"], 0)

    def test_outage(self):
        r = build(self.inputs, 120, "earth", outage=2073)
        self.assertEqual((r["status"], r["year"]), ("service gap", 2073))

    def test_no_free_resources(self):
        r = build(self.inputs, 120, "hybrid_local", dict(cfg, fuel_t=0))
        self.assertEqual(r["status"], "incomplete review")
        self.assertFalse(any(x["moon"] for x in r["history"]))

    def test_capacity_changes_order(self):
        def years(n):
            return [build(self.inputs, n, s)["year"] for s in cfg["strategies"]]
        self.assertEqual(years(120), [2071, 2078, 2058])
        self.assertEqual(years(240), [2057, 2060, 2058])


if __name__ == "__main__":
    unittest.main()
