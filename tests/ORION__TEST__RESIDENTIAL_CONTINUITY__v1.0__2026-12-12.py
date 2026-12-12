"""Direct P4B checks. Set CANONREC and CLOUDBANK for the pinned integration run."""
import os
import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__RESIDENTIAL_CONTINUITY__v1.0__2026-12-12.py"))


class Continuity(unittest.TestCase):
    def test_duty_mix(self):
        self.assertEqual(api["demand"](24, 24), [8]*12)
        self.assertEqual(api["demand"](0, 48, 12, 2), [24]*12)
        self.assertEqual(api["demand"](24, 24, 20, 6, windows=60).count(6), 12)

    def test_unavailable_and_invalid(self):
        self.assertEqual(api["schedule"]([4, 1], 0)["open_at_end"], 5)
        with self.assertRaises(ValueError):
            api["schedule"]([4], 4, neighbor=3, protected=2)

    def test_cancellation(self):
        x = api["schedule"]([8]*5, 20, 4, 2, 2, cancel=(2,))
        self.assertEqual([w["overdue"] for w in x["log"]], [0, 0, 8, 4, 0])
        self.assertEqual(x["late_requests"], 12)
        self.assertEqual(x["log"][2]["missed_other_pairs"], 6)
        self.assertEqual(x["log"][2]["shared_trunk_each_way"], 0)
        for w in x["log"]:
            self.assertLessEqual(w["shared_trunk_each_way"], 18)
        self.assertEqual(sum(w["rotations"] for w in x["log"]), 40)


@unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "requires sibling checkouts")
class Fleet(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.args = Path(os.environ["CANONREC"]), Path(os.environ["CLOUDBANK"])
        cls.x = api["run"](*cls.args)

    def test_inventory(self):
        assets = self.x["fleet"]["assets"]
        self.assertEqual(len(assets), 15)
        self.assertTrue(all(not v["confirmed_earth_service_places"] for v in assets.values()))
        self.assertEqual({k for k, v in assets.items() if v.get("design_guest_places")},
                         {"ORF-01", "ORS-04", "ORS-05"})
        self.assertNotIn("SHUTTLE_FLEET", assets)
        self.assertFalse(self.x["canon_change"])

    def test_parallel(self):
        link = self.x["interchange"][10000]
        self.assertFalse(link["pioneer"]["within_two_day_slot"])
        self.assertFalse(link["lace"]["within_two_day_slot"])
        self.assertTrue(link["parallel"]["within_two_day_slot"])
        self.assertEqual(link["parallel"]["pioneer_places"], 6)
        self.assertNotIn("parallel", self.x["interchange"][200000])
        self.assertEqual(len(self.x["em_l5_separation_floor_km"]), 5)

    def test_full_leave(self):
        links = self.x["expanded_links"]
        self.assertTrue(links[12]["parallel"]["within_two_day_slot"])
        self.assertFalse(links[18]["parallel"]["within_two_day_slot"])
        log = self.x["scenarios"]["full_leave"]["log"]
        self.assertEqual([w["overdue"] for w in log[2:5]], [8, 2, 0])

    def test_replay(self):
        self.assertEqual(self.x, api["run"](*self.args))
        self.assertEqual(self.x["loads"]["peak_residents"], 58)
        self.assertEqual(self.x["scenarios"]["shared_loss"]["open_at_end"], 8)


if __name__ == "__main__":
    unittest.main()
