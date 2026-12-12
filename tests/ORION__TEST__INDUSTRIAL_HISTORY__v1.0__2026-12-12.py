"""Direct execution, with CANONREC and CLOUDBANK for full replay."""
import json
import os
import random
import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__INDUSTRIAL_HISTORY__v1.0__2026-12-12.py"))


class IndustrialTests(unittest.TestCase):
    def test_conservation(self):
        for origin, prior in api["HISTORIES"].values():
            for efficiency in (1, .92):
                row = api["ledger"](84000, origin, prior, efficiency, 45, 15000)
                self.assertAlmostEqual(row["prior_t"] + row["earth_t"] + row["orbital_t"],
                                       84000 + row["residual_t"])
        with self.assertRaises(ValueError):
            api["ledger"](84000, 1, .5, 1.1, 45, 15000)

    def test_mass_bounds(self):
        self.assertEqual(api["ledger"](84000, 1, 0, 1, 45, 15000)["earth_loads"], 1867)
        self.assertEqual(api["ledger"](84000, 0, 0, 1, 45, 15000)["bulk_loads"], 6)

    def test_delivery_edges(self):
        f = api["campaign"]
        self.assertEqual(f(100, 50, 10, 5, 11, 7), 0)
        self.assertEqual(f(100, 50, 10, 5, 12, 7), 50)
        self.assertEqual(f(100, 50, 2, 5, 18, 7), 50)
        self.assertEqual(f(90, 50, 2, 5, 19, 7), 90)
        self.assertEqual(f(84000, 15000, 90, 45, 385, 7), 60000)

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "requires checkouts")
    def test_replay(self):
        args = (Path(os.environ["CANONREC"]), Path(os.environ["CLOUDBANK"]))
        state = random.getstate()
        x = api["experiment"](*args)
        self.assertEqual(json.dumps(x), json.dumps(api["experiment"](*args)))
        self.assertEqual(state, random.getstate())
        self.assertFalse(x["canon_change"])
        self.assertEqual((x["days"], x["supply_lag_days"]), (385, 14))
        self.assertEqual(len(x["sites"]), 5)
        self.assertEqual(x["site"]["status"], "unresolved")
        cases = {(r["interval_days"], r["existing_share"]): r["met"] for r in x["bulk_stress"]}
        self.assertEqual(cases[90, 0], 0)
        self.assertGreater(cases[45, 0], 0)
        self.assertEqual(cases[90, .5], cases[180, .75])
        self.assertEqual(cases[90, .75], 1)


if __name__ == "__main__":
    unittest.main()
