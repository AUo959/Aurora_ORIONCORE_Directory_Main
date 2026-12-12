import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.py"))
early = {k: v[0] for k, v in api["CONFIG"]["ranges"].items()}
early.update(retention=1, assembly_t_per_year=12000)
finish = api["timeline"]


class TemporalTests(unittest.TestCase):
    def test_bounds(self):
        self.assertEqual(finish(early, 12000, False), (2043, "compute"))
        self.assertEqual(finish(early, 12000, True)[0], 2046)
        self.assertEqual(finish(early, 3000, False)[0], 2062)

    def test_constraints(self):
        for key, value, reason in [("crew_and_return_years", 40, "crew"),
                                   ("power_and_cooling_years", 40, "power"),
                                   ("assembly_t_per_year", 3000, "assembly")]:
            self.assertEqual(finish(dict(early, **{key: value}), 12000, False)[1], reason)
        self.assertGreater(finish(dict(early, retention=.9), 6000, False)[0],
                           finish(early, 6000, False)[0])
        with self.assertRaises(ValueError):
            finish(early, 0, False)

    def test_replay(self):
        rows = api["experiment"](100)
        self.assertEqual(rows, api["experiment"](100))
        for free, gated in zip(rows[::2], rows[1::2]):
            self.assertEqual(sum(free[-1].values()), 100)
            self.assertGreaterEqual(free[5], gated[5])
            self.assertLessEqual(free[3], gated[3])


if __name__ == "__main__":
    unittest.main()
