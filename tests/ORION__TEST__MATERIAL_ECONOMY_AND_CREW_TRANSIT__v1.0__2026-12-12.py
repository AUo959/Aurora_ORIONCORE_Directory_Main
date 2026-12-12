"""Direct P4 tests with optional CANONREC and CLOUDBANK for verified replay."""
import json
import os
import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.py"))


class Accounting(unittest.TestCase):
    def test_late_receipt_does_not_erase_deficit(self):
        x = api["stock"](2)
        api["debit"](x, 0, 0, 3)
        api["debit"](x, 1, 4, 1)
        self.assertEqual((x["first_gap"], x["unmet"], x["remaining"]), (0, 1, 3))
        with self.assertRaises(ValueError):
            api["debit"](x, 2, -1, 3)

    def test_bidirectional_places(self):
        plan = api["seats_per_year"](48, 360, 4)
        self.assertEqual(plan["departures_per_tour"], 12)
        self.assertEqual(plan["max_interval_days"], 30)


@unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "needs pinned inputs")
class Verified(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.args = (Path(os.environ["CANONREC"]), Path(os.environ["CLOUDBANK"]))
        cls.v = api["inputs"](*cls.args)
        cls.result = api["report"](*cls.args)

    def test_water_and_food(self):
        c = self.result["cases"]
        self.assertEqual(c["protected"]["accounts"]["water_l"]["first_gap"], 86)
        self.assertEqual(c["reference_food"]["accounts"]["food_kg"]["first_gap"], 89)
        self.assertGreater(c["limited_water"]["accounts"]["water_l"]["unmet"], 21000)
        self.assertGreater(c["severe_loss"]["infeasible_manifest_kg"], 0)
        self.assertFalse(c["cancelled"]["modeled_stocks_cover"])
        self.assertFalse(c["late"]["modeled_stocks_cover"])
        self.assertTrue(c["buffered"]["modeled_stocks_cover"])
        self.assertFalse(c["capacity_stress"]["fits_reference_capacity"])
        for name, case in c.items():
            for account in case.get("accounts", {}).values():
                self.assertAlmostEqual(account["opening"] + account["received"],
                                       account["used"] + account["remaining"], places=6, msg=name)

    def test_handover(self):
        base = self.result["cases"]["buffered"]
        active = self.result["cases"]["monthly_exchange"]
        self.assertEqual(base["person_days"], 48*1825+10*4*3)
        self.assertEqual(active["person_days"], 48*1825+59*4*3)
        self.assertEqual(self.result["annual_example"]["concurrent_hulls"], 5)
        self.assertEqual(active["peak"], 52)
        self.assertGreater(active["manifest"]["food_kg"], base["manifest"]["food_kg"])

    def test_delayed_return(self):
        rotate = api["rotation"]
        trip = rotate(self.v, 70, 30)
        self.assertEqual((trip["margin_days"], trip["next_slot_slack"]), (5, -9))
        self.assertFalse(trip["schedule_fits"])
        self.assertLess(rotate(self.v, 70, 40)["margin_days"], 0)
        with self.assertRaises(ValueError):
            rotate(self.v, seats=5)
        with self.assertRaises(ValueError):
            api["watch"](self.v, rotation_delay=50)

    def test_no_direct_pioneer(self):
        p = self.result["local"]["pioneer"]
        self.assertEqual(p["max_days_full_food"], 30)
        self.assertEqual(len(self.result["sites"]), 5)
        for site in self.result["sites"].values():
            self.assertGreater(site["radial_floor_km"], p["range_km"])

    def test_replay_and_boundaries(self):
        self.assertEqual(json.dumps(self.result), json.dumps(api["report"](*self.args)))
        for key in ("self_sufficiency", "station_survival"):
            self.assertIsNone(self.result[key])
        self.assertFalse(self.result["canon_change"])


if __name__ == "__main__":
    unittest.main()
