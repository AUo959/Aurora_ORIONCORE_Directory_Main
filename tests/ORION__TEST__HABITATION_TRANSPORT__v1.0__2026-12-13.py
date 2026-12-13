import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/ORION__ANALYSIS__HABITATION_TRANSPORT__v1.0__2026-12-13.py"
M = runpy.run_path(str(SCRIPT))
DATA = json.loads((ROOT / "catalog/ORION__RESULTS__HABITATION_TRANSPORT__v1.0__2026-12-13.json").read_text())


class Habitation(unittest.TestCase):
    def test_source(self):
        self.assertAlmostEqual(M["solar"](0), 30)
        self.assertAlmostEqual(M["solar"](1), 200)
        self.assertLess(M["solar"](.5), 50)
        self.assertEqual(M["BEAMS"][4], (26, 56, 600))

    def test_history(self):
        h = M["history"]()
        self.assertEqual(sum(h.values()), 2160*24)
        self.assertEqual(h["transfer", "carrier", False], 6*108)
        self.assertEqual(h["handback", "keel", False], 3*72)
        self.assertEqual(h["ground", None, False], 90*24)
        self.assertEqual(M["history"](180*24, 1, True)["transfer", "carrier", True], 24)

    def test_event(self):
        def energy(delay, vest):
            return M["response"](DATA["solar"], M["history"](48, delay, True), 6, "lung", vest)
        self.assertLess(energy(2, False), energy(24, True))
        self.assertLess(energy(24, True), energy(24, False))
        self.assertAlmostEqual(energy(12, True), (energy(0, True)+energy(24, True))/2)
        with self.assertRaises(ValueError):
            M["response"]([], M["history"](), 0, "lung")

    def test_grid(self):
        for key, count, channels in (("grid", 10, 7), ("solar", 8, 1)):
            rows = DATA[key]
            self.assertEqual(len({(r["case"], r["seed"], r["wear"]) for r in rows}), count)
            for r in rows:
                self.assertEqual(len(r["response"]), channels)
                for channel in r["response"].values():
                    self.assertEqual(set(channel), set(M["ORGANS"]))
                    for mean, se, hits in channel.values():
                        self.assertTrue(mean >= 0 and se >= 0 and 0 <= hits <= r["events_per_beam"])

    def test_overhead(self):
        panel, = DATA["overhead"]
        self.assertTrue(panel["overhead"])
        vest, = [r for r in DATA["solar"] if r["case"] == "end" and r["wear"]]
        self.assertLess(panel["response"]["6"]["brain"][0], vest["response"]["6"]["brain"][0])

    def test_range(self):
        curve = DATA["depth"]["MeV_per_primary"]
        self.assertEqual(len(curve), 80)
        self.assertEqual(140.25 + .5*curve.index(max(curve)), DATA["depth"]["peak_mm"])
        counts = [r["primary"]["count"] for r in DATA["range_check"]]
        self.assertGreater(counts[1], 500)
        self.assertLess(counts[-1], 50)

    @unittest.skipUnless(os.getenv("ORION_GEANT4_TESTS"), "requires Geant4 data")
    def test_live(self):
        out = subprocess.check_output([sys.executable, SCRIPT, "breach", "500", "42",
                                       "--solar", "--vest"], text=True)
        r = json.loads(out.split("RESULT ")[-1])
        self.assertTrue(r["wear"])
        self.assertGreater(r["response"]["6"]["lung"][2], 0)


if __name__ == "__main__":
    unittest.main()
