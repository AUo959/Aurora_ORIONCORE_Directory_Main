import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__CREW_PASSAGE__v1.0__2026-12-12.py"))
limits, assets = m["service"]()


def trip(**kwargs):
    return m["simulate"]("parallel", limits, **kwargs)


class PassageTests(unittest.TestCase):
    def test_fleet(self):
        self.assertEqual(len(assets), 15)
        self.assertEqual((limits["pioneer"], limits["parallel"]), (8, 12))
        self.assertFalse(any(x["confirmed_earth_service_places"] for x in assets.values()))

    def test_arc(self):
        for back in (True, False):
            a = m["arc"](back)
            self.assertTrue(93 < a["hours"] < 95)
            self.assertAlmostEqual(a["maximum"], m["arc"](back, 8192)["maximum"], places=6)

    def test_identity(self):
        run = trip(windows=13)
        self.assertEqual(run["recovered"], 104)
        for person, slot in (("w0-post0", 12), ("w0-post24", 4)):
            self.assertEqual(run["planned_return"][person], slot)
            self.assertEqual(run["history"][person][-1], ("recovered", slot*180+17))
        self.assertEqual(len(run["posts"]), 48)
        self.assertEqual(len(run["history"]), 48+104)

    def test_missed(self):
        run = trip(missed=(4,), alternate_places=6)
        self.assertEqual(run["held"], 2)
        self.assertEqual(run["log"][5]["boarded"], 0)
        self.assertEqual(run["history"]["w0-post24"][-1], ("recovered", 739))
        self.assertFalse(trip(recovery=False)["history"])
        self.assertEqual(trip(shelter_places=4)["log"][0]["boarded"], 4)

    def test_standby(self):
        self.assertEqual(trip(cancel=(3,), extra={4: 6})["log"][8]["waiting"], 4)
        for other in (5, 6, 8):
            plan = m["standby"](limits, other)
            run = trip(neighbors=other, windows=24, cancel=(3,), extra=plan)
            self.assertEqual([r["slot"] for r in run["log"] if r["waiting"]], [3])

    def test_protected(self):
        log = trip(medical=(0, 1), cancel=(1,))["log"]
        self.assertTrue(log[0]["medical_pair_held"])
        self.assertFalse(log[1]["medical_pair_held"])
        self.assertEqual(log[0]["boarded"], 8)


if __name__ == "__main__":
    unittest.main()
