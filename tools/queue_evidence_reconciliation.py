#!/usr/bin/env python3
"""Advisory queue reconciliation from exact, timestamped GitHub observations."""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

REF = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)/(issues|pull)/([1-9][0-9]*)/?\Z")
MAX_AGE = timedelta(minutes=30)
STATES = {"issue_open", "issue_closed", "pr_open", "pr_draft",
          "pr_merged", "pr_closed_unmerged", "unavailable"}


def timestamp(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timezone required")
    return parsed.astimezone(timezone.utc)


def ref_key(value):
    if not isinstance(value, str):
        return None
    match = REF.fullmatch(value)
    if not match:
        return None
    repo, kind, number = match.groups()
    return f"https://github.com/{repo.lower()}/{kind}/{number}"


def task_refs(task):
    refs = task.get("evidence_refs", [])
    if not isinstance(refs, list):
        raise ValueError("evidence_refs must be a list")
    return sorted({key for value in [*refs, task.get("evidence")] if (key := ref_key(value))})


def evidence_row(row):
    """Validate one observed reference; return its key and normalized record."""
    key = ref_key(row["url"])
    state = row["state"]
    if key is None or state not in STATES:
        raise ValueError("invalid or duplicate evidence reference")
    kind = "issue_" if "/issues/" in key else "pr_"
    if state != "unavailable" and not state.startswith(kind):
        raise ValueError("evidence type mismatch")
    return key, {"state": state, "observed_at": timestamp(row["observed_at"])}


def evidence_index(snapshot):
    """Index a schema-1 evidence snapshot by normalized reference."""
    if snapshot["schema_version"] != 1:
        raise ValueError("unsupported evidence snapshot")
    result = {}
    for row in snapshot["observations"]:
        key, record = evidence_row(row)
        if key in result:
            raise ValueError("invalid or duplicate evidence reference")
        result[key] = record
    return result


def assess_refs(refs, evidence, now):
    rows = []
    for ref in refs:
        item = evidence.get(ref)
        if item is None:
            rows.append({"url": ref, "state": "not_observed", "freshness": "unknown"})
            continue
        moment = item["observed_at"]
        freshness = "future" if moment > now else ("stale" if now - moment > MAX_AGE else "fresh")
        rows.append({"url": ref, "state": item["state"], "freshness": freshness,
                     "observed_at": moment.isoformat()})
    return rows


def gated(task):
    """True when the queue row is held by status, owner, approval or decision."""
    return (task.get("status") != "ready" or task.get("assigned_to") == "owner"
            or task.get("approval_required") is True or task.get("kind") == "decision")


def needs_refresh(evidence):
    """True when any reference is missing, stale, future or unavailable."""
    return any(row["freshness"] != "fresh" or row["state"] == "unavailable" for row in evidence)


def evidence_recommendation(evidence):
    """Recommend a review from the explicit references alone."""
    fresh = {row["state"] for row in evidence if row["freshness"] == "fresh"}
    if fresh & {"pr_open", "pr_draft"}:
        return "inspect_existing_pr_before_work"
    if not evidence:
        return "no_explicit_github_reference"
    if needs_refresh(evidence):
        return "refresh_missing_or_stale_evidence"
    if "pr_merged" in fresh:
        return "review_landed_scope_against_acceptance"
    if fresh & {"issue_closed", "pr_closed_unmerged"}:
        return "review_closed_reference_not_completion"
    return "open_reference_requires_scope_review"


def recommendation(task, evidence, excluded, active):
    """Protect in-flight and gated work before reading any evidence."""
    if task["id"] in excluded or active:
        return "protected_in_flight"
    if gated(task):
        return "preserve_existing_gate_or_state"
    return evidence_recommendation(evidence)


def reconcile(state, snapshot, now, excluded=()):
    if state.get("schema_version") != 3:
        raise ValueError("unsupported queue schema")
    evidence = evidence_index(snapshot)
    queue = state["task_queue"]
    active = state.get("active_task")
    tasks = [(task, False) for task in queue]
    if active is not None:
        tasks.append((active, True))
    seen = set()
    rows = []
    for task, is_active in tasks:
        identity = task["id"]
        if identity in seen:
            raise ValueError("duplicate task identity")
        seen.add(identity)
        observed = assess_refs(task_refs(task), evidence, now)
        rows.append({"task_id": identity, "queue_status": task.get("status"),
                     "recommendation": recommendation(task, observed, excluded, is_active),
                     "evidence": observed})
    return {
        "schema_version": 1, "evaluated_at": now.isoformat(),
        "queue_last_updated": state.get("last_updated"),
        "authority": "advisory_only_no_queue_transition",
        "local_claim_coverage": "not_checked",
        "scope": "explicit_github_refs_only_no_task_completion_inference",
        "summary": dict(sorted(Counter(row["recommendation"] for row in rows).items())),
        "items": sorted(rows, key=lambda row: row["task_id"]),
    }


def attach_observation(report, receipt, now, verifier):
    """Receipt is context only: aggregate counts cannot identify task ownership."""
    inspected = verifier(receipt, now)
    payload = receipt["payload"]
    return {
        **report,
        "coordination_context": {
            "observer_alias": payload["observer_alias"],
            "worktree_freshness": inspected["worktree_freshness"],
            "claim_freshness": inspected["claim_freshness"],
            "receipt_freshness": inspected["receipt_freshness"],
            "repositories": payload["repositories"],
            "reported_claims": payload["claims"],
            "task_mapping": "not_established",
            "authority": "none_observation_only",
        },
    }


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", required=True)
    parser.add_argument("--evidence", required=True)
    parser.add_argument("--protect", action="append", default=[], help="Explicit in-flight task ID")
    parser.add_argument("--receipt", help="Optional portable receipt; requires receipt tool from PR #192")
    args = parser.parse_args()
    try:
        report = reconcile(load(args.state), load(args.evidence),
                           datetime.now(timezone.utc), set(args.protect))
        if args.receipt:
            from coordination_observation_receipt import inspect
            report = attach_observation(report, load(args.receipt),
                                        datetime.now(timezone.utc), inspect)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError) as exc:
        parser.exit(2, f"Invalid input: {type(exc).__name__}\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
