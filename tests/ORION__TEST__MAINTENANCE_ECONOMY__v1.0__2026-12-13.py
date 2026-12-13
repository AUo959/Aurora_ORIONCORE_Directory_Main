import json
import os
from pathlib import Path
import re
import runpy
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__MAINTENANCE_ECONOMY__v1.0__2026-12-13.py"))
DATA = json.loads((ROOT / "catalog/ORION__RESULTS__MAINTENANCE_ECONOMY__v1.0__2026-12-13.json").read_text())
B = DATA["basis"]


class Maintenance(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(json.loads(json.dumps(M["report"](B))), DATA)

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "external pins")
    def test_pinned(self):
        self.assertEqual(M["E"]["basis"](), B)

    def test_conservation(self):
        for seed in range(12):
            rows = M["ledger"](B, M["renewals"](seed), monthly=1)
            bank = 0
            for r in rows:
                self.assertAlmostEqual(bank, r["opening"])
                self.assertAlmostEqual(r["gross"], r["repaired"]+r["recovered"]+r["rejected"])
                self.assertAlmostEqual(r["gross"], r["repaired"]+r["imports"].sum()+r["used"])
                self.assertLessEqual(r["used"], min(bank, 6)+1e-8)
                self.assertGreaterEqual(r["imports"].sum(), r["specialist"]-1e-8)
                bank += r["recovered"]-r["used"]

    def test_no_cross_credit(self):
        gross = np.eye(len(M["POOLS"]))
        for row in M["ledger"](B, gross):
            self.assertEqual(row["used"], 0)

    def test_clocks(self):
        self.assertEqual(M["clocks"](100)["suit_review"], 15)
        self.assertEqual(M["clocks"](500)["suit_service"], 1)
        self.assertEqual(M["clocks"](500)["suit_review"], 5)
        with self.assertRaises(ValueError):
            M["clocks"](0)

    def test_register(self):
        new = ROOT / "docs/ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.1__2026-12-13.md"
        old = ROOT / "docs/ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.0__2026-12-13.md"
        body = new.read_text()
        for line in old.read_text().splitlines():
            if line.startswith("| OR-"):
                self.assertIn(line, body)
        ids = re.findall(r"^\| (OR-\d+) \|", body, re.M)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn("OR-034", ids)
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if not link.startswith("https://"):
                self.assertTrue((new.parent / link).is_file(), link)


if __name__ == "__main__":
    unittest.main()
