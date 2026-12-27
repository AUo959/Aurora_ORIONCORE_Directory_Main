import json
import os
from pathlib import Path
import re
import runpy
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__INTEGRATED_STATION__v1.0__2026-12-13.py"))
DATA = json.loads((ROOT / "catalog/ORION__REFERENCE__INTEGRATED_STATION__v1.0__2026-12-13.json").read_text())


class Station(unittest.TestCase):
    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "source checkouts")
    def test_replay(self):
        self.assertEqual(json.loads(json.dumps(M["build"]())), DATA)

    def test_routes(self):
        self.assertEqual(M["routes"](False)["shared"], ["watch_lobby"])
        self.assertEqual(M["routes"](True)["shared"], [])
        for split in (False, True):
            s = M["screen"](split, ["transfer"], cooling=18)
            self.assertEqual(s["watch_gaps"], ["handover"])
            self.assertTrue(s["routes"]["available"]["replacement"])
        with self.assertRaises(ValueError):
            M["routes"](True, ["imaginary"])

    def test_power(self):
        self.assertEqual(M["screen"]()["margin_MW"], 0)
        self.assertEqual(M["screen"](cooling=18, extra=1)["watch_gaps"], ["supply", "heat_capacity"])
        self.assertEqual(M["screen"](closed=["heat_loop"], cooling=20)["watch_gaps"], ["cooling"])
        self.assertFalse(M["screen"](cooling=20)["release"])
        with self.assertRaises(ValueError):
            M["screen"](supply=float("nan"))

    def test_windows(self):
        cases = DATA["service_windows"]
        self.assertEqual(len(cases), 16)
        for r in cases:
            self.assertEqual(r["stock"]["peak"], 48+r["booked_fixture"])
            self.assertEqual(r["overdue"]+r["booked_fixture"], 8)
            self.assertEqual(r["handover_path"], not r["closed"] or r["layout"] == "split")
            self.assertEqual(r["equipment_path"], not r["closed"])
            self.assertFalse(r["authorized"] or r["has_verified_passage"])
            self.assertEqual(r["stock"]["short_t"] > 0, not r["stock"]["prior_returns"])

    def test_aggregate(self):
        self.assertEqual(len(DATA["fleet"]), 15)
        self.assertEqual(len(M["population"]()), 24)
        for r in M["population"]():
            self.assertEqual(r["on_shift"]+r["sleeping"]+r["off_awake"], 48)
            self.assertEqual(set(r), {"hour", "on_shift", "sleeping", "off_awake"})
        self.assertNotIn("fixture-", json.dumps(DATA))

    def test_registers(self):
        self.assertEqual(M["registers"](), DATA["registers"])
        for prefix, n in (("OR", 36), ("PD", 33)):
            row = DATA["registers"][prefix]
            self.assertEqual(row["ids"], [f"{prefix}-{i:03}" for i in range(1, n+1)])
            path = ROOT / row["path"]
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((path.parent/link).is_file(), link)
        ElementTree.parse(ROOT / "docs/ORION__DIAGRAM__INTEGRATED_STATION__v1.0__2026-12-13.svg")

    def test_open_evidence(self):
        self.assertIsNone(DATA["selected_site"])
        self.assertEqual(len(DATA["sites_km"]), 5)
        self.assertFalse(DATA["radiation"]["panel_fixture"]["release"])
        self.assertIsNone(DATA["geometry"]["chamber_envelope"])
        self.assertEqual(DATA["operations"]["engine"]["turns_executed"], 0)
        self.assertFalse(DATA["live_writes"])


if __name__ == "__main__":
    unittest.main()
