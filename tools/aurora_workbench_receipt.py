#!/usr/bin/env python3
"""Offline readiness/shape check for one Aurora Workbench receipt (no network)."""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

LAYERS = {"L1", "L2", "L3"}
SCOPES = LAYERS | {"control_plane"}
STAGES = {"preflight", "handoff"}
ACCESSES = {"retrieved", "unavailable", "not_applicable"}
CONFLICTS = {"clear", "unresolved", "not_checked"}
STATUSES = {"proposed", "open", "approved", "active", "blocked", "verified", "resolved", "superseded"}
WRITABLE = {"proposed", "open", "active", "blocked"}
TEXT_FIELDS = ("actor", "target_repo", "task_ref", "observed_at", "next_step")
REQUIRED = set(TEXT_FIELDS) | {"schema_version", "stage", "scope", "access",
                               "conflict_check", "records", "evidence_refs"}


def nonempty(value):
    """Return whether value is a nonblank string."""
    return isinstance(value, str) and bool(value.strip())


def positive_int(value):
    """Exclude boolean values from revision numbers."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def member(value, choices):
    """Reject unhashable or non-string inputs."""
    return isinstance(value, str) and value in choices


def check_headers(payload):
    """Validate required fields, enumerations and schema version."""
    errors = []
    if not positive_int(payload.get("schema_version")) or payload["schema_version"] != 1:
        errors.append("schema_version must be 1")
    for key, choices in (("stage", STAGES), ("scope", SCOPES), ("access", ACCESSES),
                         ("conflict_check", CONFLICTS)):
        if not member(payload.get(key), choices):
            errors.append(f"Invalid {key}")
    errors.extend(f"Missing {key}" for key in TEXT_FIELDS if not nonempty(payload.get(key)))
    return errors


def check_time_and_repo(payload):
    """Check timezone and repository spelling."""
    errors = []
    try:
        observed = datetime.fromisoformat(payload["observed_at"].replace("Z", "+00:00"))
        if observed.utcoffset() is None:
            errors.append("observed_at must include timezone")
    except (KeyError, AttributeError, ValueError, TypeError):
        errors.append("Invalid observed_at")
    repo = payload.get("target_repo")
    if not isinstance(repo, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        errors.append("target_repo must be owner/repository")
    return errors


def check_record(ref, scope, seen):
    """Validate and collect one same-layer record reference."""
    if not isinstance(ref, dict):
        return ["Record reference must be an object"]
    record_id, revision, status = (ref.get(key) for key in ("id", "revision", "status"))
    if not member(scope, LAYERS) or not isinstance(record_id, str):
        return ["Record ID must be in the selected layer"]
    if not re.fullmatch(re.escape(scope) + r"-[A-Z0-9][A-Z0-9.-]*", record_id):
        return ["Record ID must be in the selected layer"]
    errors = []
    if record_id in seen:
        errors.append("Duplicate record reference")
    if not positive_int(revision):
        errors.append("Revision must be a positive integer")
    if not member(status, STATUSES):
        errors.append("Invalid record status")
    seen[record_id] = (revision, status)
    return errors


def check_records(payload):
    """Validate record and evidence lists without trusting their content."""
    errors, seen = [], {}
    refs = payload.get("records")
    if not isinstance(refs, list):
        errors.append("records must be a list")
        refs = []
    for ref in refs:
        errors.extend(check_record(ref, payload.get("scope"), seen))
    evidence = payload.get("evidence_refs")
    if not isinstance(evidence, list) or not all(nonempty(ref) for ref in evidence):
        errors.append("evidence_refs must be a list of non-empty references")
    return errors, seen


def check_scope(payload, seen):
    """Disallow a control-plane exemption for layer work."""
    scope, access = payload.get("scope"), payload.get("access")
    if scope == "control_plane":
        errors = []
        if access != "not_applicable" or payload.get("records"):
            errors.append("Control-plane-only receipt must be not_applicable without records")
        if not nonempty(payload.get("scope_reason")):
            errors.append("Control-plane-only exemption requires scope_reason")
        return errors
    if access == "not_applicable":
        return ["Layer work cannot use not_applicable"]
    if access == "retrieved" and not seen:
        return ["Retrieved layer receipt requires record references"]
    return []


def check_handoff(payload, seen):
    """Require evidence even for pending-sync handoffs."""
    if payload.get("stage") != "handoff":
        return []
    errors = []
    if not payload.get("evidence_refs"):
        errors.append("Handoff needs evidence references")
    if payload.get("access") != "retrieved":
        return errors
    record_id, revision = payload.get("handoff_record_id"), payload.get("handoff_revision")
    pair = seen.get(record_id) if isinstance(record_id, str) else None
    if not pair or not positive_int(revision) or pair[0] != revision or not member(pair[1], WRITABLE):
        errors.append("Handoff needs same-layer working record and matching revision")
    return errors


def readiness(payload, errors):
    """Distinguish pending synchronization from a conflict or pass."""
    if errors:
        return "invalid", errors
    if payload["conflict_check"] == "unresolved":
        return "blocked", ["Unresolved conflict; do not proceed with dependent work."]
    if payload["access"] == "unavailable":
        return "pending_sync", ["Workbench unavailable; existing independent gates still apply."]
    if payload["conflict_check"] != "clear":
        return "blocked", ["Conflict check not clear."]
    if payload["scope"] == "control_plane":
        return "not_applicable", []
    return "receipt_shape_pass", []


def validate(payload):
    """Return (state, errors); passing does not prove live access or authority."""
    if not isinstance(payload, dict):
        return "invalid", ["Receipt must be an object."]
    errors = check_headers(payload) + check_time_and_repo(payload)
    record_errors, seen = check_records(payload)
    errors += record_errors + check_scope(payload, seen) + check_handoff(payload, seen)
    return readiness(payload, errors)


def main(argv=None):
    """Read a receipt and report shape only."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args(argv)
    try:
        payload = json.loads(args.receipt.read_text(encoding="utf-8"))
        state, errors = validate(payload)
    except (OSError, UnicodeError, json.JSONDecodeError):
        state, errors = "invalid", ["Cannot read receipt JSON"]
    print(json.dumps({
        "result": state,
        "errors": errors,
        "live_verification": False,
        "execution_authorization": False,
    }, indent=2))
    return 0 if state in ("receipt_shape_pass", "not_applicable") else 2


if __name__ == "__main__":
    sys.exit(main())
