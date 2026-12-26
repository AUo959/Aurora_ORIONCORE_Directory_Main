"""Offline acceptance checks for the entry protocol."""
import json
import tempfile
import unittest
from pathlib import Path

from tools import ocp


class EntryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.registry, self.validator, self.templates = ocp.inputs(ocp.ROOT)
        self.name = "AUo959/aurora-cloudbank-symbolic"
        self.entry = json.loads(ocp.read(ocp.ROOT, ocp.DISCOVERY))
        self.entry["repository"] = self.name
        self.write(ocp.DISCOVERY, json.dumps(self.entry))
        self.write(ocp.MANIFEST, json.dumps({"node": {
            "repo": self.name.split("/")[1], "role": "hub"}}))
        for file, block in self.templates.items():
            self.write(file, "Local instructions\n" + block)

    def write(self, file, content):
        path = self.base / file
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(content, encoding="utf-8")

    def findings(self):
        return ocp.inspect(self.base, self.name, self.registry[self.name],
                           self.validator, self.templates)

    def test_hub_can_route_to_spoke(self):
        self.assertEqual(self.findings(), [])
        self.assertEqual(ocp.inspect(ocp.ROOT, ocp.CONTROL, self.registry[ocp.CONTROL],
                                     self.validator, self.templates), [])

    def test_non_node_needs_discovery_only_while_hub_needs_manifest(self):
        (self.base / ocp.MANIFEST).unlink()
        self.assertIn("missing:" + ocp.MANIFEST, self.findings())
        self.registry[self.name]["constellation"]["topology_role"] = (
            "outside_constellation_topology"
        )
        self.assertEqual(self.findings(), [])
        (self.base / ocp.DISCOVERY).unlink()
        self.assertIn("missing:" + ocp.DISCOVERY, self.findings())

    def test_route_and_identity(self):
        self.entry["repository"] = ocp.CONTROL
        self.write(ocp.DISCOVERY, json.dumps(self.entry))
        self.assertIn("identity:" + ocp.DISCOVERY, self.findings())
        self.entry["control_plane"]["repository"] = self.name
        self.write(ocp.DISCOVERY, json.dumps(self.entry))
        self.assertIn("invalid:" + ocp.DISCOVERY, self.findings())

    def test_bad_files_do_not_abort_report(self):
        self.write(ocp.DISCOVERY, "{")
        self.write(ocp.MANIFEST, "null")
        (self.base / "README.md").unlink()
        self.write("AGENTS.md", self.templates["AGENTS.md"] * 2)
        self.write("CLAUDE.md", "old")
        self.assertEqual(len(self.findings()), 5)

    def test_missing_checkout_is_not_missing_file(self):
        report = ocp.audit(ocp.ROOT, {self.name: self.base / "absent"})
        row = next(r for r in report["repositories"] if r["repository"] == self.name)
        self.assertEqual(row["status"], "unverified")

    def test_scope(self):
        for name in ("unregistered/repo", ocp.CONTROL):
            with self.assertRaises(ValueError):
                ocp.audit(ocp.ROOT, {name: self.base})

    def test_read_only_and_deterministic(self):
        def snapshot():
            return {p: p.read_bytes() for p in self.base.rglob("*") if p.is_file()}

        before = snapshot()
        self.assertEqual(self.findings(), self.findings())
        self.assertEqual(before, snapshot())
