import runpy
import unittest
from pathlib import Path

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.py"))
repair = m["repair"]


class ArchitectureTests(unittest.TestCase):
    def test_shared_vehicle_unavailable_until_return(self):
        events = [(0, "plant", .9), (1, "yard", .9)]
        sites = ["plant", "yard"]
        self.assertEqual(repair(events, sites, [], .8), (2, 1, 2))
        self.assertEqual(repair(events, sites, [], .8, 2), (2, 0, 2))
        self.assertEqual(repair(events, sites, ["yard"], .8), (2, 0, 1))
        self.assertEqual(repair(events, sites, [], 1), (0, 0, 0))

    def test_delay(self):
        args = ([(0, "terminal", .9)], ["terminal"], [], .8)
        self.assertEqual(repair(*args, delay=34)[1], 0)
        self.assertEqual(repair(*args, delay=35)[1], 1)

    def test_replay(self):
        self.assertEqual(m["history"](42), m["history"](42))
        self.assertNotEqual(m["history"](42), m["history"](43))

    def test_staff_and_capacity(self):
        work = m["workloads"]()
        rows = list(m["alternatives"]("research", "mixed", work, trials=10))
        self.assertTrue(all("lab" in r["staff"] and "yard" in r["staff"] for r in rows))
        full = next(r for r in rows if r["residents"] == 32)
        self.assertEqual((full["seats"], full["queue16"], full["queue_after_loss"]), (16, 0, 16))
        self.assertIsNone(m["choose"](rows, 11))

    def test_two_teams(self):
        rows = list(m["alternatives"]("depots", "mixed", m["workloads"](), teams=2))
        self.assertEqual(m["choose"](rows)["staff"], ["yard"])
        self.assertEqual(rows[0]["clean"], 997)


if __name__ == "__main__":
    unittest.main()
