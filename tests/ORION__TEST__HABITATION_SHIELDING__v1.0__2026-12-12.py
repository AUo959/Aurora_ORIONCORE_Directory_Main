import math
import os
from pathlib import Path
import runpy
import unittest

import numpy as np

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__HABITATION_SHIELDING__v1.0__2026-12-12.py"))


class Geometry(unittest.TestCase):
    def test_normal_rays(self):
        for gap, answer in (("closed", [50, 50, 50]), ("hatch", [50, 50, 0]),
                            ("sector", [0, 50, 50]), ("half", [25, 50, 50])):
            np.testing.assert_allclose(m["columns"]((0, 0, 0), np.eye(3), 3, 8, .5, gap), answer)

    def test_aperture(self):
        rows = list(m["geometry"]())
        actual = next(x[2] for x in rows if x[:2] == ("passage", "hatch"))
        self.assertAlmostEqual(actual, 50*(1-1/math.sqrt(1+.6**2)), delta=.01)
        for low, high in zip(rows, m["geometry"](131072)):
            self.assertAlmostEqual(low[2], high[2], delta=.02)
            self.assertAlmostEqual(low[3], high[3], delta=.02)

    def test_refuge(self):
        self.assertGreater(m["refuge"](4.5)["no_band_pct"], 90)
        self.assertEqual(m["refuge"](0)["seats"], 30)
        self.assertIn("places", m["refuge"](0, lost=2)["review"]["blockers"])
        self.assertIn("path", m["refuge"](0, reachable=False)["review"]["blockers"])
        self.assertFalse(m["gates"](True, True, 30, True, True)["release"])

    def test_mass(self):
        o = m["options"]()
        self.assertAlmostEqual(m["volume"](o["radius"], 2, .1), 4)
        self.assertGreater(o["expanded"], o["original"])


@unittest.skipUnless(os.getenv("ORION_SHIELD_ARCHIVE"), "requires pinned control")
class Continuity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c, cls.design = m["I"]["control"](os.environ["ORION_SHIELD_ARCHIVE"])

    def test_delay(self):
        args = self.c, type(self).design, "keel"
        self.assertEqual(m["package"](*args)["month"], 78)
        self.assertEqual(m["package"](*args, stress="yard_stop")["month"], 86)
        self.assertAlmostEqual(m["package"](*args, mass_cap=120)["mass"], 120)

    def test_stocks(self):
        for spare, months in ((False, 8), (True, 1)):
            self.assertEqual(m["maintenance"](self.c, spare=spare, halt=range(6))["review_month"], months)

    def test_outage(self):
        run = m["rolling"]
        args = self.c, type(self).design
        self.assertEqual(run(*args, "keel"), run(*args, "keel", "active_trial_fails"))
        self.assertGreater(run(*args, "hybrid", "active_trial_fails")[0], run(*args, "hybrid")[0])
        self.assertEqual(run(*args, "hybrid", leave=False)[1], 920.11)


if __name__ == "__main__":
    unittest.main()
