import runpy
import unittest
from pathlib import Path

api = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/ORION__ANALYSIS__PASSENGER_SERVICE__v1.0__2026-12-12.py"))
limits, fleet = api["D"]["service"]()
refuge = api["refuge"]


def run(**kw):
    return api["exchange"](limits, **kw)


class PassengerService(unittest.TestCase):
    def test_identity_and_scope(self):
        self.assertEqual(api["identity"](), "ORION.ENTITY.0039")
        self.assertEqual(len(fleet), 15)
        self.assertEqual(limits["pioneer"], 8)
        self.assertEqual(run(mode="pioneer")["status"], "local seat shortfall")

    def test_handover(self):
        r = run()
        self.assertEqual((r["earth_days"], r["resume"], r["relief_days"]), (30, 49.5, 42))
        stamps = dict(r["events"])
        self.assertEqual(stamps["cover_on_post"], stamps["released"])
        self.assertEqual(stamps["cover_released"], stamps["duty_resumed"])
        self.assertEqual(stamps["cover_recovered"], 54)
        self.assertEqual(run(mode="parallel")["earth_days"], 25)
        self.assertEqual(run(interval=180)["earth_days"], 168)

    def test_no_automatic_leave_or_return(self):
        for key in ("consent", "cover", "return_booked", "recovery_ready", "ports", "rescue_ready"):
            self.assertFalse(run(**{key: False})["events"])
        for r in (run(cancelled=True), run(fit=False)):
            self.assertNotIn("duty_resumed", dict(r["events"]))
            self.assertNotIn("cover_released", dict(r["events"]))
        with self.assertRaises(ValueError):
            run(interval=25)

    def test_disruptions(self):
        self.assertEqual(run(cancelled=True, alternate=49)["resume"], 56.5)
        r = run(missed_descent=True)
        self.assertEqual(r["earth_days"], 28)
        self.assertEqual(dict(r["events"])["cover_recovered"], 54)

    def test_refuge(self):
        self.assertFalse(refuge()["fits"])
        self.assertEqual(refuge(intercept=96)["margin_h"], 54)
        self.assertTrue(refuge(intercept=126)["fits"])
        self.assertFalse(refuge(intercept=127)["fits"])
        for args in (dict(lost=2), dict(routes=False), dict(rescue_places=29), dict(power_kw=7)):
            self.assertFalse(refuge(intercept=96, **args)["fits"])

    def test_mass(self):
        sizes = api["sizing"]()
        self.assertAlmostEqual(sizes["oxygen_kg"], 88.2)
        self.assertGreater(sizes["no_refill_t"], 1000)
        self.assertAlmostEqual(sizes["refueled_t"]-sizes["propellant_t"], 150)


if __name__ == "__main__":
    unittest.main()
