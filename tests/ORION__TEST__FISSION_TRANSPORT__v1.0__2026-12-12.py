import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__FISSION_TRANSPORT__v1.0__2026-12-12.py"))


class FissionTests(unittest.TestCase):
    def test_baseline(self):
        for flag in (False, True):
            ref = m["E"]["ship"](flag, arrival=3.4)
            case = m["thermal"](flag, 450, 0, .08)
            for key in ref:
                self.assertAlmostEqual(ref[key], case[key])

    def test_closure(self):
        for flag in (False, True):
            ship = m["thermal"](flag)
            fuel = ship["inbound"]-ship["dry"]
            self.assertAlmostEqual(ship["volume_m3"]*.0708, fuel)
            self.assertAlmostEqual(ship["tankage"], .16*fuel)
            self.assertAlmostEqual(ship["dry"]-ship["tankage"],
                                   sum(m["E"]["habitat"](flag).values())+30)

    def test_envelope(self):
        gross = m["math"].pi*5**2*36
        cabins = 3*m["math"].pi*1.8**2*11
        self.assertGreater(m["thermal"](False)["volume_m3"]+cabins, gross)

    def test_grid(self):
        rows = list(m["cases"]())
        self.assertEqual(len(rows), 18)
        self.assertTrue(all(earth+orion < 7154 for _, _, _, earth, orion, _ in rows))
        self.assertGreater(m["thermal"](False, extra=60)["inbound"], m["thermal"](False)["inbound"])

    def test_electric(self):
        case = m["electric"]()
        self.assertAlmostEqual(case["mw_at_four"]*case["acceleration"], 4*20)
        with self.assertRaises(ValueError):
            m["electric"](efficiency=2)


if __name__ == "__main__":
    unittest.main()
