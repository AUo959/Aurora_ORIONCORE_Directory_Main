"""Run directly from ORIONCORE. No runtime writes or synthetic site observations."""
import json
import math
import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py"))
sites = ("EM-L4", "EM-L5", "EM-L2", "SE-L1", "SE-L2")


class OrbitTests(unittest.TestCase):
    def test_equilibria(self):
        for name, distance in zip(sites, (384400, 384400, 449000, 1492000, 1502000), strict=True):
            r, _, tau = api["site"](name)
            self.assertAlmostEqual(r, distance, delta=1000)
            if name in sites[:2]:
                self.assertIsNone(tau)
            else:
                self.assertGreater(tau, 0)
        with self.assertRaises(ValueError):
            api["site"]("unknown")

    def test_endpoint_and_convergence(self):
        for name in sites:
            r, _, _ = api["site"](name)
            for days in (45, 57.5, 70):
                coarse, fine = (api["transfer"](name, days, n) for n in (8192, 16384))
                self.assertEqual(coarse["turns"], fine["turns"])
                self.assertEqual(coarse["phases_kept"], 12)
                self.assertEqual(fine["phases_kept"], 12)
                self.assertAlmostEqual(coarse["median_kms"], fine["median_kms"], delta=.001)
                a, e, u, _ = api["ellipse"](r, days, len(coarse["rejected_turn_counts"]))
                self.assertAlmostEqual(a*(1-e*math.cos(u)), r, delta=.001)
                seconds = (u-e*math.sin(u))*math.sqrt(a**3/api["EARTH"])
                self.assertAlmostEqual(seconds, days*86400, delta=.01)

    def test_delivery_frames(self):
        self.assertEqual(api["support"]("EM-L5", 72)["EM"], [0., 0.])
        for name in sites:
            self.assertGreater(api["support"](name, 72)["SE"][0], 570)
        self.assertGreater(api["support"]("SE-L1", 72)["EM"][0], 4)

    def test_mass_ratio(self):
        fuel = api["propellant"]
        self.assertAlmostEqual(fuel(9.80665*.45*math.log(2), 45, 450), 45)
        self.assertGreater(fuel(4, 45, 350), fuel(4, 45, 450))

    def test_proxy_isolation(self):
        # Change only the held-out assumption at the P1 boundary in a test double.
        from unittest.mock import patch
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "rate").write_text("\n"*42 + "2 RPM")
            register = root / "fixture"
            register.write_text(json.dumps({"sources": {"tech": {"path": "rate"}}}))
            rows = {"earth": {"value": {"transit_days": [45, 70], "typical_t": 45}},
                    "support": {"value": 72}}
            base = dict(candidates=sites, pins={}, register_sha256="fixture", site="unresolved")
            with patch.dict(api["P1"], REGISTER=register, verify=lambda *_: rows,
                            trial=lambda *_: base):
                outputs = []
                for proxy in (1, 5):
                    base["withheld_seconds"] = proxy
                    outputs.append(api["experiment"](root, root))
            self.assertNotEqual(*(x.pop("proxy_only_absolute_error_seconds") for x in outputs))
            self.assertEqual(*outputs)
            self.assertIsNone(outputs[0]["hypothetical_sites"]["EM-L2"]["central_crossing_s_at_2rpm"])


if __name__ == "__main__":
    unittest.main()
