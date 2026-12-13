import json
import os
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__STATION_INTERVAL__v1.0__2026-12-13.py"))
DATA = json.loads((ROOT / "catalog/ORION__RESULTS__STATION_INTERVAL__v1.0__2026-12-13.json").read_text())


class Interval(unittest.TestCase):
    def test_continuous_occupancy(self):
        self.assertEqual(sum(DATA["activity_hours"].values()), 48*4320)
        self.assertEqual(DATA["activity_hours"]["asleep"], 48*7*180)
        self.assertEqual(DATA["plans"]["reference"]["operations"]["hours"], 4320)

    def test_no_early_credit(self):
        rows = DATA["windows"]
        self.assertEqual(len(rows), 72)
        for r in rows:
            self.assertEqual(r["overdue"]+r["seats"], 8)
            self.assertEqual(r["receipt"], r["arrival"] < 180)
            if r["buffer"] == 180 and not r["receipt"]:
                self.assertEqual(r["first_gap"]["food_kg"], 179 if r["seats"] else None)
                self.assertAlmostEqual(r["unmet"]["food_kg"], r["seats"]*3*.62)
            if r["buffer"] == 90:
                self.assertGreater(r["unmet"]["food_kg"], 0)

    def test_access_and_holds(self):
        sweep = DATA["receipt_hour_sweep"]
        self.assertEqual(sweep["split"], [0]*24)
        self.assertGreater(max(sweep["shared"]), 1)
        self.assertEqual(DATA["plans"]["shared"]["operations"]["counts"]["held_hours"],
                         sweep["shared"][6])
        for name in ("derated", "unverified_cooling"):
            self.assertEqual(DATA["plans"][name]["operations"]["turns"], 0)

    def test_unresolved_preferences(self):
        self.assertEqual(M["proposals"](DATA["receipt_hour_sweep"]["shared"]),
                         dict(logistics=6, watch=7, agreement=False))
        self.assertTrue(DATA["proposals"]["split"]["agreement"])
        self.assertLess(DATA["plans"]["two_workers"]["operations"]["handling_elapsed_h"],
                        DATA["plans"]["reference"]["operations"]["handling_elapsed_h"])

    def test_register_continuity(self):
        for name in ("docs/ORION__REGISTER__PHYSICAL_DESIGN__v1.3__2026-12-13.md", "docs/ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.3__2026-12-13.md"):
            file = ROOT / name
            body = file.read_text()
            for line in (ROOT / name.replace("1.3", "1.2")).read_text().splitlines():
                if line.startswith(("| OR-", "| PD-", "| CL-")):
                    self.assertIn(line, body)

    def test_engine_boundary(self):
        self.assertEqual(DATA["engine"]["executed"], DATA["plans"]["reference"]["operations"]["turns"])
        self.assertEqual(DATA["engine"]["checkpoints"][-1], DATA["engine"]["executed"])
        self.assertFalse(DATA["live"])

    def test_no_personal_projection(self):
        self.assertEqual(DATA["no_display"], dict(proposed=0, delivered=0, events=[]))
        events = DATA["fixture"]["events"]
        self.assertTrue(any(not e["fresh_display"] for e in events))
        self.assertTrue(all(set(e) == {"hour", "activity", "fresh_display"} for e in events))
        self.assertNotIn("fixture-", json.dumps(DATA))
        self.assertNotIn("morale", json.dumps(DATA))

    @unittest.skipUnless(os.getenv("LIORA_PORT"), "optional pinned display study")
    def test_private_channel(self):
        p = M["optional_port"]()
        token = object()
        panel = p["Display"]("private", "fixture", frozenset({"screen"}), token,
                             frozenset({"talk"}), installed=True, powered=True, available=True)
        offer = p["liora_offer"]({"start_hour": 0, "hours": 1}, 0, panel,
                                lambda clock, options: options[0], session=token)
        panel.acknowledge(offer, True)
        self.assertIsNone(panel.view(room="Crew Lounge"))
        text = "synthetic-private-7b"
        replies = []
        panel.private_check_in(token, lambda _: replies.append(text))
        self.assertEqual(replies, [text])
        self.assertNotIn(text, repr(panel))
        self.assertFalse(panel.occupied)

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "external station pins")
    def test_replay(self):
        actual = M["report"](os.getenv("ORION_7B_ENGINE") == "1")
        for key, value in actual.items():
            if value is not None:
                self.assertEqual(value, DATA[key], key)


if __name__ == "__main__":
    unittest.main()
