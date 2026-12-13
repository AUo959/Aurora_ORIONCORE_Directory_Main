import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/ORION__ANALYSIS__CREW_PROTECTIVE_EQUIPMENT__v1.0__2026-12-13.py"
R = runpy.run_path(str(SCRIPT))
ROWS = json.loads((ROOT / "catalog/ORION__RESULTS__CREW_PROTECTIVE_EQUIPMENT__v1.0__2026-12-13.json").read_text())


class Equipment(unittest.TestCase):
    def test_inventory(self):
        for d in R["DESIGNS"]:
            self.assertEqual(R["mass"](d), {"light": 1.504, "none": 0}.get(d, 6.016))

    def test_replay_grid(self):
        self.assertEqual(len(ROWS), 24)
        for d in R["DESIGNS"]:
            for axis in R["AREA"]:
                row, = [x for x in ROWS if x["design"] == d and x["axis"] == axis]
                self.assertEqual((row["n"], row["kg"]), (30000, R["mass"](d)))
                for mean, se, hits in row["MeV"].values():
                    self.assertTrue(mean >= 0 and se >= 0 and 0 <= hits <= row["n"])

    def test_tradeoff(self):
        f = R["projected"]
        self.assertLess(f(ROWS, "vest", "lung"), f(ROWS, "seat", "lung"))
        self.assertLess(f(ROWS, "seat", "brain"), f(ROWS, "vest", "brain"))
        with self.assertRaises(ValueError):
            f(ROWS[:-1], "light", "lung")

    def test_supply(self):
        c = {"grid": {"logistics": {"reference": {"freight_t_per_month": 8}}}}
        b = R["burden"]("hybrid", c)
        self.assertAlmostEqual(b["water_kg"], 78.208)
        self.assertAlmostEqual(b["freight_fraction"], .019552)
        self.assertAlmostEqual(b["displaced_heat_kJ"], 115.2)
        c["grid"]["logistics"]["reference"]["freight_t_per_month"] = 0
        self.assertIsNone(R["burden"]("seat", c)["freight_fraction"])

    @unittest.skipUnless(os.getenv("ORION_GEANT4_TESTS"), "requires Geant4")
    def test_live(self):
        out = subprocess.check_output([sys.executable, SCRIPT, "seat", "z"], text=True)
        result = json.loads(out.split("RESULT ")[-1])
        row, = [x for x in ROWS if x["design"] == "seat" and x["axis"] == "z"]
        self.assertAlmostEqual(result["MeV"]["brain"][0], row["MeV"]["brain"][0], places=5)


if __name__ == "__main__":
    unittest.main()
