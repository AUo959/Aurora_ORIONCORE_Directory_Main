import json
import os
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.py"))
DATA = json.loads((ROOT / "catalog/ORION__RESULTS__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.json").read_text())
B = DATA["basis"]


class Ecosystem(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(M["report"](B), DATA)

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "external pins required")
    def test_pins(self):
        self.assertEqual(M["basis"](), B)

    def test_flows(self):
        count = 0
        for params, r in M["cases"](B):
            count += 1
            previous = 0
            for i, h in enumerate(r["history"]):
                self.assertAlmostEqual(h["scrap_in"], previous)
                self.assertAlmostEqual(h["retired"]+h["reused"], previous)
                self.assertLessEqual(h["reused"], previous*params["recovery"]+1e-8)
                self.assertLessEqual(h["lunar"]+h["reused"], h["cap"]+1e-8)
                self.assertLessEqual(sum(h["earth"].values()), params["lots"]*B["lot"]+1e-8)
                if i == 4:
                    if params["shock"] == "earth":
                        self.assertEqual(sum(h["earth"].values()), 0)
                    if params["shock"] == "cert":
                        self.assertEqual(h["reused"], 0)
                previous = h["general_issued"]
            for k, a in r["accounts"].items():
                self.assertAlmostEqual(a["opening"]+a["received"], a["remaining"]+a["used"])
                self.assertAlmostEqual(a["used"]+a["unmet"], 10*r["needs"][k])
        self.assertEqual(count, 1920)

    def test_constraints(self):
        run = M["run"]
        self.assertTrue(run(B)["covered"])
        for kwargs in (dict(shared_limit=8), dict(other_t=15), dict(lunar=False),
                       dict(special=.25), dict(lines=1)):
            self.assertFalse(run(B, **kwargs)["covered"])
        self.assertTrue(run(B, lines=0, lots=6)["covered"])
        self.assertFalse(run(B, reserve=1, shock="yard")["restored"])
        self.assertEqual(run(B, shock="earth")["accounts"]["routine"]["first_gap"], 4)

    def test_register(self):
        body = (ROOT / "docs/ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.0__2026-12-13.md").read_text()
        ids = re.findall(r"^\| (OR-[0-9]+) \|", body, re.M)
        self.assertGreaterEqual(len(ids), 20)
        self.assertEqual(len(ids), len(set(ids)))
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if not link.startswith("https://"):
                self.assertTrue((ROOT / "docs" / link).is_file(), link)


if __name__ == "__main__":
    unittest.main()
