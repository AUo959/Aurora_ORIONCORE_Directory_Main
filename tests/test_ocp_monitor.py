"""Offline tests for the remote snapshot adapter."""
import unittest

from tools import ocp, ocp_monitor


class MonitorTests(unittest.TestCase):
    def setUp(self):
        rows, self.validator, self.templates = ocp.inputs(ocp.ROOT)
        self.row = rows[ocp.CONTROL]

    def check(self, revisions, fetch):
        seq = iter(revisions)
        return ocp_monitor.observe(ocp.CONTROL, self.row, self.validator, self.templates,
                                   lambda *_: next(seq), fetch)

    def test_pinned_read(self):
        def read(name, revision, path):
            self.assertEqual(revision, "a")
            target = ocp.ROOT / path
            return target.read_bytes() if target.is_file() else None

        self.assertEqual(self.check("aa", read)["status"], "aligned")
        self.assertEqual(self.check("ab", read)["status"], "unverified")

    def test_missing_or_inaccessible(self):
        def blocked(*args):
            raise PermissionError()

        self.assertEqual(self.check("aa", lambda *_: None)["status"], "gaps")
        self.assertEqual(self.check("a", blocked)["status"], "unverified")

    def test_pin_difference_is_separate_from_coverage(self):
        row = dict(self.row, head_sha="b" * 40)
        result = ocp_monitor.observe("AUo959/CanonRec", row, self.validator,
                                     self.templates, lambda *_: "a" * 40, lambda *_: None)
        self.assertEqual(result["pin"], "different")
        self.assertEqual(result["status"], "gaps")
