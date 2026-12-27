import os
from pathlib import Path
import runpy
import tempfile
import unittest

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.py"))


class Service(unittest.TestCase):
    def test_calendar(self):
        self.assertEqual(m["calendar"]("short"), (30, 192, 192))
        self.assertEqual(m["calendar"]("two", (3,)), (12, 12, 0))
        self.assertEqual(m["split_short"](), (0, 0))
        self.assertEqual(m["split_short"](15), (12, 0))
        self.assertEqual(m["split_short"](14, (2,)), (14, 0))

    def test_supply(self):
        drives = m["drives"]()
        self.assertGreater(drives["chemical"][1], 5000)
        self.assertLess(drives["fusion"][1], drives["fission"][1])
        self.assertGreater(drives["fusion"][2], 31000)

    def test_untrusted_revision(self):
        with tempfile.NamedTemporaryFile() as f, self.assertRaises(ValueError):
            m["control"](f.name)

    def test_overlap(self):
        with self.assertRaises(ValueError):
            m["pattern"](720, ((1, 39), (30, 39)), 24, (3, 15))


@unittest.skipUnless(os.getenv("ORION_SHIELD_ARCHIVE"), "requires pinned external control")
class Control(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c, cls.design = m["control"](os.environ["ORION_SHIELD_ARCHIVE"])

    def state(self, arch="keel", stress="normal", plant="fission", yard="fusion"):
        return m["station"](self.c, type(self).design, yard, plant, arch, stress)

    def test_station(self):
        self.assertEqual(self.state()["lifecycle_ready_month"], 75)
        self.assertGreater(self.state(yard="fission")["lifecycle_ready_month"], 84)
        self.assertFalse(self.state("breakwater", "hot_orbit")["field_ready"])
        self.assertIn("station_power_or_heat", self.state(stress="hot_orbit", plant="distributed")["blockers"]["long"])

    def test_release(self):
        for stress, reason in (("detached_unknown", "detached_refuge_unverified"),
                               ("single_refuge_loss", "storm_refuge_single_fault")):
            self.assertIn(reason, m["blockers"](self.c, self.state(stress=stress), "two", 100, "reference", 100))
        self.assertIn("extended_review_missing", m["blockers"](self.c, self.state(), "resident", 0, "reference", 0))

    def test_trip(self):
        for arch in self.c["designs"]:
            s = self.state(arch)
            args = self.c, s, arch, "fission", "normal"
            self.assertAlmostEqual(m["exposure"](*args, 730), s["tours"]["long"]["dose_msv"])
            self.assertGreater(m["exposure"](*args, 900), 360)
        self.assertAlmostEqual(m["exposure"](*args, 720, ((180, 39),)), 330.92, places=2)

    def test_grid(self):
        rows = m["sweep"](self.c, type(self).design)
        self.assertEqual(rows["total"], 69984)
        self.assertEqual(rows["conditional"], 868)
        self.assertGreater(rows["short_rephased"], 0)


if __name__ == "__main__":
    unittest.main()
