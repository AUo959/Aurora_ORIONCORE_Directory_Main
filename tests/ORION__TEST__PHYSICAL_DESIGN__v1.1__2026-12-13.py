import math
import os
from pathlib import Path
import re
import runpy
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "docs/ORION__REGISTER__PHYSICAL_DESIGN__v1.1__2026-12-13.md"
DOC = REG.read_text()
SVG = ROOT / "docs/ORION__DIAGRAM__PHYSICAL_SCALE__v1.0__2026-12-13.svg"
MODEL = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__PHYSICAL_SCALE__v1.0__2026-12-13.py"))


class PhysicalDesign(unittest.TestCase):
    def test_ids_and_status(self):
        rows = re.findall(r"^\| PD-(\d+) \| (\w+) \|", DOC, re.M)
        self.assertEqual([int(n) for n, _ in rows], list(range(28, 32)) + list(range(1, 28)))
        self.assertEqual({status for _, status in rows}, {"Record", "Derived", "Open", "Proposal"})

    def test_priority_and_continuity(self):
        self.assertLess(DOC.index("Orion Station exists to operate the Observatory"),
                        DOC.index("## Reference appearance"))
        self.assertIn("| CL-001 | Established by the Pilot |", DOC)
        self.assertIn("creating Orion’s canonical physical layout", DOC)
        previous = REG.with_name(REG.name.replace("v1.1", "v1.0"))
        for line in previous.read_text().splitlines():
            if line.startswith("| PD-"):
                self.assertIn(line, DOC)

    def test_dimensions(self):
        r = MODEL["radius"](.3, 2)
        self.assertAlmostEqual(r, 67.06944, places=4)
        self.assertAlmostEqual(MODEL["radius"](.9, 2), 3*r)
        self.assertAlmostEqual(MODEL["radius"](.9, 2*math.sqrt(3)), r)
        with self.assertRaises(ValueError):
            MODEL["radius"](.3, 0)

    def test_scale_drawing(self):
        self.assertEqual(SVG.read_text(), MODEL["diagram"]()+"\n")
        circles = ElementTree.parse(SVG).findall(".//{http://www.w3.org/2000/svg}circle")
        large, small, chamber, equivalent = [float(c.attrib["r"]) for c in circles]
        self.assertAlmostEqual(large/small, 3, places=5)
        self.assertAlmostEqual((chamber/equivalent)**3, 4*math.pi*60**3/3/18500, places=3)

    def test_local_links(self):
        for url in re.findall(r"\]\(([^)]+)\)", DOC):
            if not url.startswith("https:"):
                self.assertTrue((REG.parent / url).is_file(), url)

    @unittest.skipUnless(os.getenv("CANONREC") and os.getenv("CLOUDBANK"), "source checkouts")
    def test_pinned_lines(self):
        roots = {"CanonRec": Path(os.environ["CANONREC"]),
                 "aurora-cloudbank-symbolic": Path(os.environ["CLOUDBANK"])}
        refs = re.findall(r"github.com/AUo959/([^/]+)/blob/([a-f0-9]{40})/([^#]+)#L(\d+)-L(\d+)", DOC)
        self.assertEqual(len(refs), DOC.count("https://github.com/"))
        for repo, pin, path, start, end in refs:
            self.assertIn(pin, {"8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36",
                                 "2b0a7a2dfac44d4bcb33328d814efdaea6488e08"})
            self.assertTrue(0 < int(start) <= int(end) <= len((roots[repo]/path).read_text().splitlines()), path)


if __name__ == "__main__":
    unittest.main()
