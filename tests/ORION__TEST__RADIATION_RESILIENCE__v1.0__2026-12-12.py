import os
from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__RADIATION_RESILIENCE__v1.0__2026-12-12.py"))


class Resilience(unittest.TestCase):
    def test_reject_personal_content(self):
        args = dict(liner=True, field=True, access=True, refuge=True,
                    return_ready=True, medical=True, validated=True)
        self.assertFalse(R["project"](**args)["authorized"])
        with self.assertRaises(TypeError):
            R["project"](**args, history="PRIVATE-678")
        args["medical"] = "PRIVATE-678"
        with self.assertRaises(ValueError) as err:
            R["project"](**args)
        self.assertNotIn("PRIVATE-678", str(err.exception))

    def test_combined_loss(self):
        x = R["project"](liner=False, field=True, access=False, refuge=False,
                         return_ready=True, medical=True, validated=False)
        self.assertEqual(x["mode"], "relocate_review")
        self.assertEqual(x["missing"], ["liner", "path", "surviving_refuge", "transport"])

    def test_seams(self):
        f = R["uncollided"]
        self.assertLess(f("work", "half"), f("work", "sector"))
        self.assertGreater(f("passage", "hatch"), f("passage", "closed"))

    @unittest.skipUnless(os.getenv("ORION_SHIELD_ARCHIVE"), "control archive required")
    def test_logistics_and_medical_isolation(self):
        c, d = R["H"]["I"]["control"](os.environ["ORION_SHIELD_ARCHIVE"])
        for arch in c["designs"]:
            def case(spare, medical):
                return R["program"](c, d, arch, "yard_stop", spare, True, True, medical)
            a, b, z = case(True, False), case(True, True), case(False, True)
            self.assertEqual(a["prior_total"], b["prior_total"])
            self.assertIn("medical_readiness", a["checks"]["missing"])
            self.assertIn("transport", b["checks"]["missing"])
            self.assertFalse(b["field"])
            self.assertGreater(b["mass"], z["mass"])
            self.assertEqual((b["months"], z["months"]), (1, 8))

    @unittest.skipUnless(os.getenv("ORION_GEANT4_TESTS"), "optional Geant4 replay")
    def test_transport(self):
        thin, thick = [R["slab"]("G4_WATER", x, 200) for x in (20, 50)]
        self.assertAlmostEqual(thin["depth_cm"], 20)
        self.assertTrue(700 < thin["primary"]["count"] < 900)
        self.assertEqual(thick["primary"]["count"], 0)
        self.assertGreater(thick["neutron"]["count"], 0)
        self.assertGreater(thick["neutron"]["se"], 0)


if __name__ == "__main__":
    unittest.main()
