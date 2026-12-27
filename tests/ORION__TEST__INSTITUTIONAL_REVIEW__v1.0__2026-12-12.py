"""Phase 5 isolation, cancellation accounting and replay checks."""
import json
import os
import runpy
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
api = runpy.run_path(str(root / "tools/ORION__ANALYSIS__INSTITUTIONAL_REVIEW__v1.0__2026-12-12.py"))
record = json.loads((root / "reports/ORION__RESULTS__INSTITUTIONAL_REVIEW__v1.0__2026-12-12.json").read_text())


class Review(unittest.TestCase):
    def test_order_independent_and_scoped(self):
        views = dict(engineering=dict(target=100, prior=0, working_peak=50, lot=10, arrivals={"90": 4}),
                     logistics=dict(reserve=5, working_peak=50, gap=1, snapshot=40),
                     personnel=dict(peak95=4, leave=1, protected=1, neighbor=2),
                     flight=dict(planned=3, confirmed=0, seat_screens={"1000": {}, "10000": {}}),
                     science_command=dict(heliotrope="test", peer="peer", supplier="supplier",
                                          purpose="simulation", documented_passenger_edges=[]))
        forward = api["deliberate"](views)
        self.assertEqual(forward, api["deliberate"](views, tuple(reversed(api["ROLES"]))))
        views["personnel"]["peak95"] = 9
        changed = api["deliberate"](views)
        self.assertEqual(changed["first"]["flight"], forward["first"]["flight"])
        self.assertNotEqual(changed["second"]["flight"], forward["second"]["flight"])
        self.assertEqual(changed["second"]["engineering"], forward["second"]["engineering"])

    def test_reject_early_or_missing(self):
        with self.assertRaises(ValueError):
            api["worker"](dict(role="flight", phase=1, inputs={}, inbox={}))
        with self.assertRaises(ValueError):
            api["review"]("flight", {}, {})

    def test_seal_and_scope(self):
        rounds = record["rounds"]
        self.assertEqual(rounds["first_sha256"], api["digest"](rounds["first"]))
        self.assertEqual(set(rounds["first"]), set(api["ROLES"]))
        self.assertEqual(rounds["first"]["science_command"]["passenger_edges"], [])
        self.assertEqual(rounds["second"]["science_command"]["release"], "withhold")
        self.assertFalse(record["canon_change"])

    def test_pair_conservation(self):
        for capacity in (0, 8, 12, 16, 25):
            trace = api["recovery"]([8]*12, 23, capacity, 4, 4)
            before = [0, 0]
            for i, (local, other) in enumerate(trace):
                moves = before[0]+12-local
                partners = before[1]+4-other
                self.assertTrue(0 <= moves <= capacity)
                self.assertGreaterEqual(partners, 0)
                self.assertLessEqual(moves+partners, 0 if i == 2 else 23)
                before = [local, other]

    def test_bottleneck(self):
        near = record["joint_screen"]["1000_parallel"]
        far = record["joint_screen"]["10000_parallel"]
        self.assertEqual(near["rotation_limit"], 15)
        self.assertEqual(far["rotation_limit"], 8)
        self.assertEqual(near["all_pending_local_partner"][2:6], [[12, 4], [5, 4], [0, 2], [0, 0]])
        self.assertEqual(far["all_pending_local_partner"][-1], [12, 0])
        self.assertEqual(record["single_sortie_limit"][-1], [12, 0])

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "requires pinned sources")
    def test_replay(self):
        self.assertEqual(record, api["run"](Path(os.environ["CANONREC"]), Path(os.environ["CLOUDBANK"])))


if __name__ == "__main__":
    unittest.main()
