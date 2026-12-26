"""Offline integration tests using two independent writers and one bare remote."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from tools import ocp, orion
from tools.orion_claims import Ledger, transition


class ClaimTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        remote = str(base / "ledger.git")
        Ledger(base).git("init", "--bare", remote)
        self.clients = []
        for label in ("alice", "bob"):
            path = base / label
            path.mkdir()
            cli = Ledger(path, remote)
            cli.git("init")
            cli.git("config", "user.name", label)
            cli.git("config", "user.email", label + "@example.invalid")
            self.clients.append(cli)
        self.a, self.b = self.clients
        self.repo = "AUo959/CanonRec"
        self.options = dict(task="test", paths=["docs"], revision="a" * 40)

    def test_concurrent_initial_and_later_writes(self):
        for number in range(2):
            head, before = self.a.read()
            self.assertEqual(self.b.read(), (head, before))
            opts = dict(self.options, paths=[f"scope{number}"])
            candidates = [transition(before, "claim", self.repo, actor,
                                     actor + str(number), 100, **opts)
                          for actor in ("alice", "bob")]
            winner = self.a.publish(head, candidates[0], "first")
            with self.assertRaises(ValueError):
                self.b.publish(head, candidates[1], "stale")
            self.assertEqual(self.b.read(), (winner, candidates[0]))
            self.assertEqual(self.a.git("status", "--porcelain"), "")

    def test_handoff_and_reclaim(self):
        lease = self.a.change("claim", self.repo, "alice", **self.options)
        key = lease["claim_id"]
        with self.assertRaises(ValueError):
            self.b.change("claim", self.repo, "bob", **self.options)
        with self.assertRaises(ValueError):
            self.b.change("handoff", self.repo, "bob", key, note="wrong")
        self.a.change("renew", self.repo, "alice", key, minutes=120)
        self.a.change("handoff", self.repo, "alice", key, note="PR 1, rerun tests")
        self.b.change("claim", self.repo, "bob", **self.options)
        record = self.b.read()[1]["records"][key]
        self.assertEqual(record["handoff"], "PR 1, rerun tests")
        self.assertTrue(record["closed"])

    def test_path_boundaries_and_expiry(self):
        state = transition(self.a.read()[1], "claim", self.repo, "a", "1", 10,
                           **self.options)
        for path in ("docs/foo", "docs", ".", "../foo", "/tmp", "docs/../x"):
            with self.assertRaises(ValueError):
                transition(state, "claim", self.repo, "b", "2", 11,
                           **dict(self.options, paths=[path]))
        for repo, path, now in [(self.repo, "docs2", 11), ("other", "docs", 11),
                                (self.repo, "docs", 3610)]:
            transition(state, "claim", repo, "b", "2", now,
                       **dict(self.options, paths=[path]))
        with self.assertRaises(ValueError):
            transition(state, "renew", self.repo, "a", "1", 3610)

    def test_unavailable_does_not_mean_unclaimed(self):
        remote = Mock()
        remote.read.side_effect = ValueError("offline")
        for offline, expected in [(True, "offline"), (False, "unavailable")]:
            report = orion.orient(ocp.ROOT, ocp.ROOT, offline, remote)
            self.assertEqual(report["claims_status"], expected)
            self.assertIsNone(report["claims"])
        remote.read.assert_called_once()

    def test_orientation_from_nested_directory(self):
        base = self.b.root
        doc = json.loads(ocp.read(ocp.ROOT, ocp.DISCOVERY))
        doc["repository"] = self.repo
        (base / ".aurora").mkdir()
        (base / ocp.DISCOVERY).write_text(json.dumps(doc), encoding="utf-8")
        self.assertEqual(orion.discover(base / ".aurora"), base)
        self.a.change("claim", self.repo, "alice", **self.options)
        report = orion.orient(ocp.ROOT, base, False, self.b)
        self.assertEqual(report["repository"], self.repo)
        self.assertEqual(next(iter(report["claims"].values()))["status"], "active")
