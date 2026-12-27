import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__WAYFARER_ENERGY__v1.0__2026-12-12.py"))


class EnergyTests(unittest.TestCase):
    def test_inventory(self):
        rows = m["audit"]()
        self.assertEqual(len(rows), 15)
        self.assertEqual(sum(bool(x) for x in rows.values()), 8)
        self.assertAlmostEqual(rows["ORS-04"][0]/1000, m["R"]["engineering"]()["jet_mw"])

    def test_capture(self):
        self.assertLess(m["capture"](2)["radius"], 6378)
        for step in (20, 5):
            r = m["capture"](4, step, True)
            self.assertLess(r["residual"], 1e-6)
            self.assertAlmostEqual(r["radius"], 6678, places=3)
            self.assertAlmostEqual(r["dv"], 3.14284, places=4)

    def test_delay(self):
        for target in (6678, 7400):
            plan = m["capture"](4, retarget=True, target=target)
            self.assertAlmostEqual(m["interruption"](plan, 0), target, places=3)
            worst = min(m["interruption"](plan, 120, f) for f in (0, .5, .9))
            self.assertEqual(worst > 6678, target == 7400)
        self.assertGreater(plan["dv"]+m["buffer"](7400)[0], 3.3)

    def test_no_double_credit(self):
        shared = m["habitat"]()
        separate = m["habitat"](shared=False)
        self.assertAlmostEqual(sum(separate.values())-sum(shared.values()), 1.26)
        self.assertEqual(shared["shield"], 12)
        self.assertGreater(m["habitat"](absorbed=150)["panels"], shared["panels"])

    def test_nominal(self):
        reference = m["ship"](lost=0, tank=0)
        self.assertAlmostEqual(reference["inbound"],
                               m["R"]["W"]["sizing"](reference["dry"])["refueled_t"])
        self.assertAlmostEqual(reference["orion_load"], reference["earth_load"])

    def test_mass(self):
        for flag in (False, True):
            s = m["ship"](flag, arrival=3.4)
            self.assertAlmostEqual(s["tankage"], .08*(s["inbound"]-s["dry"]))
            self.assertGreater(s["orion_load"], s["earth_load"])
            self.assertGreater(s["dry"], m["ship"](flag)["dry"])
        for case in (dict(tank=.4), dict(banks=2), dict(isp=0)):
            with self.assertRaises(ValueError):
                m["ship"](**case)

    def test_industry(self):
        pair = [m["ship"](flag, arrival=3.4) for flag in (False, True)]
        self.assertGreater(m["annual"](*pair)[1], 5000)
        self.assertLess(m["annual"](pair[0])[1], 5000)


if __name__ == "__main__":
    unittest.main()
