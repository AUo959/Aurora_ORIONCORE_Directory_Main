import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__WAYFARER_RESCUE__v1.0__2026-12-12.py"))


class RescueTests(unittest.TestCase):
    def test_endpoints(self):
        for t, target in ((0, m["L1"]), (m["LEG"], m["PARK"]), (-m["LEG"], m["PARK"])):
            self.assertAlmostEqual(m["norm"](m["reference"](t)[0]), target, places=5)

    def test_coast(self):
        for back in (False, True):
            for hour in (0, 48, 82):
                r = m["rescue"](back, hour)
                self.assertEqual(r["status"], "within budget")
                self.assertAlmostEqual(r["dv"], m["rescue"](back, hour, steps=1024)["dv"], places=4)
        self.assertEqual(m["rescue"](True, 0, budget=3.8)["status"], "over budget")

    def test_approach(self):
        self.assertEqual(m["rescue"](True, 86)["status"], "terminal gap")
        self.assertEqual(m["rescue"](True, 86, transfer=2)["status"], "within budget")
        self.assertEqual(m["rescue"](True, 92, transfer=2)["status"], "terminal gap")
        self.assertFalse(m["attached"](2))
        self.assertFalse(m["attached"](8, braking=False))
        self.assertTrue(m["attached"](8))

    def test_coupled(self):
        self.assertFalse(m["coupled"](True, False)["fits"])
        for back in (False, True):
            self.assertTrue(m["coupled"](back, True)["fits"])

    def test_redundancy(self):
        self.assertFalse(m["fleet"](outage=1, hulls=3))
        self.assertTrue(m["fleet"](outage=1, hulls=2))
        self.assertTrue(m["fleet"](extra_days=20, hulls=3))
        self.assertFalse(m["fleet"](extra_days=20, hulls=4))
        self.assertTrue(m["fleet"](extra_days=20, hulls=4, outage=1))
        self.assertFalse(m["fleet"](extra_days=20, hulls=5, outage=1))

    def test_thermal(self):
        self.assertGreater(m["engineering"]()["jet_mw"], 18000)
        self.assertAlmostEqual(m["battery"](7), 1470)
        self.assertGreater(m["area"](8.5), 25)
        with self.assertRaises(ValueError):
            m["area"](8.5, absorbed=500)

    def test_refuge(self):
        r = m["W"]["refuge"]
        self.assertFalse(r(people=36, intercept=1)["fits"])
        self.assertTrue(r(people=30, dispatch=0, intercept=1)["fits"])


if __name__ == "__main__":
    unittest.main()
