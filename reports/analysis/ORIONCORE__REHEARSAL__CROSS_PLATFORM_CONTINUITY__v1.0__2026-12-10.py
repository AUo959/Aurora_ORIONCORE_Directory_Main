"""Synthetic two-process rehearsal; requires composed PRs 191–194.

Run from repository root: python3 reports/analysis/ORIONCORE__REHEARSAL__CROSS_PLATFORM_CONTINUITY__v1.0__2026-12-10.py
No network, canonical workspace, or active claim store is contacted.
"""
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
import types
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from worktree_continuity_audit import audit
from coordination_observation_receipt import build, inspect
from queue_evidence_reconciliation import reconcile, attach_observation
from mission_control_continuity import integrate, SOURCE


def git(path, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(["git", "-C", str(path), *args], env=env, check=True,
                          capture_output=True).stdout


def producer():
    root = Path.cwd() / "private-fixture"
    root.mkdir()
    git(root, "init", "-b", "main")
    git(root, "config", "user.name", "Fixture")
    git(root, "config", "user.email", "fixture@example.invalid")
    (root / "tracked").write_text("baseline")
    git(root, "add", "tracked")
    git(root, "commit", "-m", "baseline")
    linked = Path.cwd() / "private-linked"
    git(root, "worktree", "add", "-b", "private-feature", str(linked))
    registry = {"repos": [{"name": "remote-spoke", "path": "~remote~", "remote_status": "remote_only"}]}
    clean = audit(root, registry)
    (linked / "tracked").write_text("uncommitted change")
    (linked / "private-untracked").write_text("private content")
    before = git(linked, "status", "--porcelain")
    dirty = audit(root, registry)
    now = datetime.now(timezone.utc)
    claims = {"schema_version": 2, "listed_at": now.isoformat(), "claims": [
        {"valid": True, "repo": "root", "status": "active", "platform": "claude-code",
         "mutation_posture": "editing", "expires_at": (now + timedelta(minutes=5)).isoformat(),
         "paths": ["private-untracked"], "task_id": "private-task", "claim_id": "private-claim"}]}
    receipts = {"clean": build(clean, claims, "station-a", now),
                "dirty": build(dirty, claims, "station-a", now)}
    assert git(linked, "status", "--porcelain") == before
    assert dirty["summary"]["fragile_worktrees"] == 1
    assert clean["summary"]["dirty_worktrees"] == 0
    for value in ("private-fixture", "private-linked", "private-feature", "private-untracked",
                  "private-task", "private-claim"):
        assert value not in json.dumps(receipts)
    return receipts


def native_mission_helpers():
    # Execute the actual native inbox functions, not substitutes. Avoid invoking
    # unrelated collectors, which need the canonical workspace.
    source = ast.parse((ROOT / "tools/aurora_mission_control.py").read_text())
    names = {"sort_and_limit_inbox", "summarize_inbox", "report_status"}
    nodes = [node for node in source.body if isinstance(node, ast.FunctionDef) and node.name in names]
    assert {node.name for node in nodes} == names
    module = types.SimpleNamespace()
    scope = {"Counter": Counter, "Any": Any}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "mission-native", "exec"), scope)
    for name in names:
        setattr(module, name, scope[name])
    return module


def consumer(receipts):
    mission = native_mission_helpers()
    now = datetime.now(timezone.utc)
    url = "https://github.com/fixture/example/pull/7"
    state = {"schema_version": 3, "last_updated": now.isoformat(), "active_task": None,
             "task_queue": [{"id": "fixture-in-flight", "status": "ready", "evidence_refs": [url]},
                            {"id": "fixture-landed", "status": "ready", "evidence_refs": [url]}]}
    evidence = {"schema_version": 1, "observations": [
        {"url": url, "state": "pr_merged", "observed_at": now.isoformat()}]}
    initial_state = json.dumps(state, sort_keys=True)
    base = {"schema_version": 1, "generated_at": now.isoformat(), "root": ".",
            "tool": "aurora_mission_control", "run_mode": "read_only",
            "mutation_posture": "advisory_only", "nested_repo_mutation": False,
            "manifest_path": "catalog/mission_control_manifest.json", "status": "ready",
            "summary": {"source_count": 0, "source_error_count": 0, **mission.summarize_inbox([]),
                        "build_lanes": {"ready": 0, "attention": 0, "blocked": 0}},
            "source_reports": {}, "build_lanes": [], "operator_inbox": [], "validation_commands": []}
    manifests = {"max_inbox_items": 12}
    cases = {}
    for label, receipt in receipts.items():
        inspected = inspect(receipt, now)
        assert inspected["authorization"] == "not_granted"
        assert inspected["ownership"] == "not_established"
        q = reconcile(state, evidence, now, {"fixture-in-flight"})
        q = attach_observation(q, receipt, now, inspect)
        result = integrate(base, q, manifests, state, now, mission, receipt, inspect)
        import jsonschema
        jsonschema.validate(result, json.loads((ROOT / "catalog/schemas/aurora_mission_control_report.schema.json").read_text()))
        rows = {x["task_id"]: x["recommendation"] for x in q["items"]}
        assert rows["fixture-in-flight"] == "protected_in_flight"
        assert rows["fixture-landed"] == "review_landed_scope_against_acceptance"
        assert result["source_reports"][SOURCE]["local_claim_coverage"] == "not_checked"
        root = next(x for x in q["coordination_context"]["repositories"] if x["repo"] == "root")
        cases[label] = {"dirty": root["dirty"], "temporary_dirty": root["temporary_dirty"],
                        "dirty_zero_unique": root["dirty_zero_unique"],
                        "remote_unknown": next(x["observation"] for x in q["coordination_context"]["repositories"] if x["repo"] == "remote-spoke"),
                        "recommendations": rows,
                        "authorization": inspected["authorization"], "ownership": inspected["ownership"],
                        "inbox_titles": [x["title"] for x in result["operator_inbox"]]}
    assert cases["clean"]["dirty"] == 0 and cases["dirty"]["dirty"] == 1
    assert not any("Fragile work observed" in title for title in cases["clean"]["inbox_titles"])
    assert any("Fragile work observed" in title for title in cases["dirty"]["inbox_titles"])
    assert json.dumps(state, sort_keys=True) == initial_state
    late = now + timedelta(minutes=31)
    stale = inspect(receipts["dirty"], late)
    assert stale["worktree_freshness"] == "stale"
    q = attach_observation(reconcile(state, evidence, now, {"fixture-in-flight"}), receipts["dirty"], late, inspect)
    result = integrate(base, q, manifests, state, late, mission, receipts["dirty"], inspect)
    assert any(x["item_id"] == "mission-p2-continuity-refresh" for x in result["operator_inbox"])
    assert any(x["item_id"] == "mission-p2-continuity-receipt-refresh" for x in result["operator_inbox"])
    assert not any(x["item_id"] == "mission-p2-continuity-fragile-work" for x in result["operator_inbox"])
    tampered = json.loads(json.dumps(receipts["dirty"]))
    tampered["payload"]["repositories"][0]["dirty"] = 99
    try:
        inspect(tampered, now)
    except ValueError:
        rejected = True
    else:
        rejected = False
    assert rejected
    return {"cases": cases, "stale_receipt_detected": True, "stale_queue_refresh_advice": True,
            "tampered_receipt_rejected": rejected, "queue_unchanged": True,
            "dirty_event_visible_in_mission_inbox": cases["clean"]["inbox_titles"] != cases["dirty"]["inbox_titles"]}


def run():
    with tempfile.TemporaryDirectory() as parent:
        a, b = Path(parent) / "producer", Path(parent) / "consumer"
        a.mkdir()
        b.mkdir()
        script = str(Path(__file__).resolve())
        # Independent subprocesses and working directories; the sole input from
        # the producer to the consumer is the projected receipt JSON via stdin.
        p = subprocess.run([sys.executable, script, "producer"], cwd=a, check=True,
                           capture_output=True, text=True)
        c = subprocess.run([sys.executable, script, "consumer"], cwd=b, input=p.stdout,
                           check=True, capture_output=True, text=True)
        return json.loads(c.stdout)


if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else "run"
    output = producer() if role == "producer" else consumer(json.load(sys.stdin)) if role == "consumer" else run()
    print(json.dumps(output, indent=2, sort_keys=True))
