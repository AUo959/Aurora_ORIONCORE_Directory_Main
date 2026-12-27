"""Unit checks plus optional pinned-source integration."""
import copy
import json
import os
import random
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
api = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.py"))
data = json.loads(api["REGISTER"].read_text())
posterior = api["posterior"]
prior = {"a": .5, "b": .5}
like = {"a": .8, "b": .2}
measured = {"authority": "measurement", "family": "clock", "depends_on": [], "target": "site"}


class Checks(unittest.TestCase):
    def test_no_inference(self):
        rows = {r["id"]: r for r in data["records"]}
        self.assertEqual(api["site_screen"](rows)["status"], "unresolved")
        self.assertEqual(posterior(rows, prior, {})["status"], "unresolved")
        for key in ("old_l4", "delay", "delay_copy", "support", "site"):
            with self.assertRaises(ValueError):
                posterior(rows, prior, {key: like})

    def test_synthetic_update(self):
        rows = {"x": measured}
        self.assertEqual(api["site_screen"](rows)["status"], "needs_likelihood_review")
        self.assertAlmostEqual(posterior(rows, prior, {"x": like})["weights"]["a"], .8)
        self.assertEqual(posterior(rows, prior, {"x": dict(a=0, b=0)})["status"], "incompatible")
        self.assertEqual(posterior(rows, prior, {"x": prior})["status"], "unresolved")

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            posterior(dict(x=measured, y=measured), prior, dict(x=like, y=like))
        with self.assertRaises(ValueError):
            posterior(dict(x=dict(measured, depends_on=["y"])), prior, dict(x=like))

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "needs pinned sources")
    def test_replay(self):
        roots = {"CanonRec": Path(os.environ["CANONREC"]),
                 "aurora-cloudbank-symbolic": Path(os.environ["CLOUDBANK"]),
                 "Aurora_ORIONCORE_Directory_Main": ROOT}
        state = random.getstate()
        result = api["trial"](data, roots)
        self.assertEqual(result, api["trial"](data, roots))
        self.assertEqual(state, random.getstate())
        cases = result["shuttle_only_leg"]
        self.assertEqual([c["trips"] for c in cases[::3]], [4, 11, 684])
        self.assertEqual(cases[-3]["min_days"], 342)
        for case in cases:
            self.assertAlmostEqual(case["within_interval"], case["analytic_uniform"], delta=.01)
        bad = copy.deepcopy(data)
        bad["sources"]["life"]["sha256"] = "bad"
        with self.assertRaises(ValueError):
            api["trial"](bad, roots)


if __name__ == "__main__":
    unittest.main()
