import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/ORION__ANALYSIS__ADVANCED_MATERIALS__v1.0__2026-12-13.py"
M = runpy.run_path(str(SCRIPT))
DATA = json.loads((ROOT / "catalog/ORION__RESULTS__ADVANCED_MATERIALS__v1.0__2026-12-13.json").read_text())


class Materials(unittest.TestCase):
    def test_mass(self):
        for stack in M["STACKS"].values():
            self.assertEqual(sum(x for _, x in stack), 10)
        with self.assertRaises(ValueError):
            M["SLAB"]["simulate"]("bad", 10, 2, 20, 1, layers=[("BPE5", 2)])

    def test_grid(self):
        for (name, source, seed, bound), r in zip(M["grid"](), DATA["transport"], strict=True):
            self.assertEqual((name, seed, bound), (r["material"], r["seed"], r["bound"]))
            self.assertEqual(M["SOURCES"][source], (r["particle"], r["energy"]))
            self.assertEqual([tuple(x) for x in r["layers"]], M["STACKS"][name])
            for k in ("n", "gamma", "p", "primary", "n_MeV", "gamma_MeV", "p_MeV"):
                self.assertAlmostEqual(r[k]["mean"]*2000, r[k]["count"])
                self.assertGreaterEqual(r[k]["se"], 0)

    def test_neutron_photon_trade(self):
        for bound in (True, False):
            def total(name, k):
                return sum(r[k]["count"] for r in DATA["transport"]
                           if r["bound"] == bound and r["energy"] == 2 and r["material"] == name)
            self.assertLess(total("inner", "n"), total("plain", "n"))
            self.assertGreater(total("inner", "gamma"), total("plain", "gamma"))

    def test_portfolio(self):
        self.assertEqual(M["sweep"](), DATA["development"])
        r = M["portfolio"](list(M["COST"]), 26, {"yarn", "boron"}, "fabric", 26)
        self.assertEqual(r["spent"], dict(fabric=10, capture=7, thermal=0))
        self.assertFalse(r["approved"])
        for budget in range(27):
            r = M["portfolio"](list(M["COST"]), budget, set(M["NEEDS"].values()))
            self.assertLessEqual(sum(r["spent"].values()), min(budget, 12))

    def test_conduction(self):
        self.assertAlmostEqual(M["heat_path"](16, .1, .4, .001, 5), 800)
        with self.assertRaises(ValueError):
            M["heat_path"](16, .1, .4, .001, 0)

    @unittest.skipUnless(os.getenv("ORION_GEANT4_TESTS"), "requires Geant4 data")
    def test_bound(self):
        out = subprocess.check_output([sys.executable, SCRIPT, "inner", "fast", "111", "--bound"],
                                      text=True)
        self.assertIn("TS_H_of_Polyethylene", out)
        r = json.loads(out.split("RESULT ")[-1])
        self.assertIn(r, DATA["transport"])


if __name__ == "__main__":
    unittest.main()
