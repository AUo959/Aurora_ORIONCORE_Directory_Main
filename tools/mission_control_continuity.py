#!/usr/bin/env python3
"""Opt-in continuity projection into an existing Mission Control report."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

SOURCE = "continuity_observations"
MAX_AGE = timedelta(minutes=30)
ADVISORIES = {
    "review_landed_scope_against_acceptance": ("P2", "Review landed scope against acceptance"),
    "review_closed_reference_not_completion": ("P3", "Review closed references; closure is not completion"),
    "refresh_missing_or_stale_evidence": ("P2", "Refresh missing or stale publication evidence"),
    "inspect_existing_pr_before_work": ("P2", "Inspect existing PRs before selecting work"),
}
OTHER = {"protected_in_flight", "preserve_existing_gate_or_state",
         "no_explicit_github_reference", "open_reference_requires_scope_review"}


def fresh(value, now):
    try:
        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return moment.tzinfo is not None and timedelta(0) <= now - moment <= MAX_AGE
    except (ValueError, AttributeError, TypeError):
        return False


def inbox_item(identity, title, priority, action):
    return {
        "item_id": f"mission-{priority.lower()}-continuity-{identity}",
        "title": title, "category": "continuity", "priority": priority,
        "source": SOURCE, "target_repo": "root", "owner_surface": "root control-plane repo",
        "evidence_refs": ["tools/queue_evidence_reconciliation.py", "catalog/session_state.json"],
        "recommended_next_action": action, "suggested_commands": [],
        "approval_required": False, "mutation_posture": "advisory_only",
        "blocking": False, "status": "open",
    }


def validate_queue(report):
    if (report.get("schema_version") != 1
            or report.get("authority") != "advisory_only_no_queue_transition"
            or report.get("scope") != "explicit_github_refs_only_no_task_completion_inference"
            or report.get("local_claim_coverage") != "not_checked"):
        raise ValueError("unsupported continuity queue report")
    seen = set()
    counts = Counter()
    for item in report["items"]:
        key = item["task_id"]
        label = item["recommendation"]
        if not isinstance(key, str) or not key or key in seen or label not in ADVISORIES.keys() | OTHER:
            raise ValueError("invalid or duplicate task")
        seen.add(key)
        counts[label] += 1
    if dict(counts) != report["summary"]:
        raise ValueError("queue counts mismatch")
    return counts


def project(report, now, current_queue_updated):
    counts = validate_queue(report)
    # A newly generated overlay cannot refresh the evidence that produced it.
    usable = (fresh(report.get("evaluated_at"), now)
              and isinstance(current_queue_updated, str) and bool(current_queue_updated)
              and report.get("queue_last_updated") == current_queue_updated)
    if usable:
        for item in report["items"]:
            if item["recommendation"] in {"review_landed_scope_against_acceptance",
                                          "review_closed_reference_not_completion",
                                          "inspect_existing_pr_before_work"}:
                evidence = item.get("evidence", [])
                if not evidence or any(not fresh(e.get("observed_at"), now) for e in evidence):
                    usable = False
                    break
    candidates = []
    if not usable:
        candidates.append(inbox_item("refresh", "Continuity evidence is stale or queue revision differs",
                                     "P2", "Recollect exact publication evidence and reconcile against the current queue; do not infer clearance."))
    else:
        for label, (priority, title) in ADVISORIES.items():
            count = counts[label]
            if count:
                candidates.append(inbox_item(label, f"{count} task(s): {title}", priority,
                                             "Inspect the source reconciliation report, acceptance criteria and current claims before acting. Never auto-close a task."))
    context = report.get("coordination_context")
    # The prior tool verifies a receipt at its evaluation time only. No local
    # observations or claim identities are copied or trusted as live clearance.
    if context is not None:
        candidates.append(inbox_item("local-context", "Local coordination context was supplied",
                                     "P3", "Inspect the original receipt again; aggregate observations do not establish task ownership or a lease."))
    return candidates, {
        "status": "attention" if candidates else "unknown",
        "reconciliation_freshness": "fresh_matching_queue_timestamp" if usable else "stale_or_unverified",
        "queue_task_count": sum(counts.values()),
        "protected_count": counts["protected_in_flight"],
        "preserved_gate_count": counts["preserve_existing_gate_or_state"],
        "local_claim_coverage": "not_checked",
        "portable_context": "supplied_not_reverified" if context is not None else "not_supplied",
        "candidate_count": len(candidates),
    }


def receipt_projection(receipt, now, verifier):
    """Reverify the original portable receipt at projection time."""
    if receipt is None:
        return [], "not_supplied"
    if verifier is None:
        raise ValueError("receipt verifier required")
    checked = verifier(receipt, now)
    if checked["worktree_freshness"] != "fresh_at_evaluation":
        return [inbox_item("receipt-refresh", "Portable worktree observation is stale or future-dated",
                           "P2", "Request a new observation from its source; do not infer clearance.")], "stale_or_unverified"
    rows = receipt["payload"]["repositories"]
    temporary = sum(row["temporary_dirty"] for row in rows)
    zero_unique = sum(row["dirty_zero_unique"] for row in rows)
    if not temporary and not zero_unique:
        return [], "fresh_observation_only"
    title = f"Fragile work observed: {temporary} temporary dirty; {zero_unique} dirty zero-unique"
    action = ("Ask the observer to inspect and preserve the reported work through its existing claim workflow. "
              "Counts may overlap; no task ownership, paths, or mutation authorization are established.")
    return [inbox_item("fragile-work", title, "P2", action)], "fresh_observation_only"


def validate_base(base):
    if (base.get("schema_version") != 1 or base.get("tool") != "aurora_mission_control"
            or base.get("run_mode") != "read_only" or base.get("mutation_posture") != "advisory_only"
            or base.get("nested_repo_mutation") is not False):
        raise ValueError("unsupported Mission Control report")
    if SOURCE in base["source_reports"] or any(i["source"] == SOURCE for i in base["operator_inbox"]):
        raise ValueError("already projected; use original Mission Control report")


def current_queue_matches(current_state, queue_report):
    if current_state.get("schema_version") != 3:
        raise ValueError("unsupported current queue")
    items = list(current_state["task_queue"])
    active = current_state.get("active_task")
    if active is not None:
        items.append(active)
    current = {(item["id"], item.get("status")) for item in items}
    observed = {(item["task_id"], item["queue_status"]) for item in queue_report["items"]}
    if current != observed or len(current) != len(items):
        return False
    actionable = {item["task_id"] for item in queue_report["items"]
                  if item["recommendation"] in ADVISORIES}
    protected = {item["id"] for item in items if any((
        item.get("status") != "ready", item.get("assigned_to") == "owner",
        item.get("approval_required") is True, item.get("kind") == "decision"))}
    if active is not None:
        protected.add(active["id"])
    return not bool(actionable & protected)


def integrate(base, queue_report, manifest, current_state, now, mission, receipt=None, verifier=None):
    validate_base(base)
    matching = current_queue_matches(current_state, queue_report)
    rows, source = project(queue_report, now, current_state.get("last_updated") if matching else None)
    receipt_rows, receipt_status = receipt_projection(receipt, now, verifier)
    rows.extend(receipt_rows)
    source["receipt_reverification"] = receipt_status
    source["candidate_count"] = len(rows)
    if rows:
        source["status"] = "attention"
    source["projected_at"] = now.isoformat()
    source["base_report_freshness"] = "fresh" if fresh(base["generated_at"], now) else "stale_or_unknown"
    existing = base["operator_inbox"]
    combined = mission.sort_and_limit_inbox([*existing, *rows], manifest)
    source["surfaced_count"] = sum(item["source"] == SOURCE for item in combined)
    sources = {**base["source_reports"], SOURCE: source}
    summary = {**base["summary"], **mission.summarize_inbox(combined),
               "source_count": len(sources)}
    # Never downgrade readiness/blocking from the pre-existing report.
    rank = {"ready": 0, "attention": 1, "blocked": 2}
    status = max((base["status"], mission.report_status(combined, base["build_lanes"]),
                  "attention" if rows or source["base_report_freshness"] != "fresh" else "ready"), key=rank.__getitem__)
    return {**base, "status": status, "summary": summary,
            "source_reports": sources, "operator_inbox": combined}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    import aurora_mission_control as mission

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mission-report", required=True)
    parser.add_argument("--reconciliation", required=True)
    parser.add_argument("--state", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--receipt", help="Original portable receipt, requires #192 verifier")
    args = parser.parse_args()
    try:
        base, state = load(args.mission_report), load(args.state)
        receipt, verifier = None, None
        if args.receipt:
            from coordination_observation_receipt import inspect
            receipt, verifier = load(args.receipt), inspect
        result = integrate(base, load(args.reconciliation), load(args.manifest),
                           state, datetime.now(timezone.utc), mission, receipt, verifier)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError) as exc:
        parser.exit(2, f"Invalid input: {type(exc).__name__}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
