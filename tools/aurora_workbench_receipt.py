#!/usr/bin/env python3
"""Offline readiness/shape check for one Aurora Workbench receipt (no network)."""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

LAYERS = {"L1", "L2", "L3"}
STATUSES = {"proposed", "open", "approved", "active", "blocked", "verified", "resolved", "superseded"}
WRITABLE = {"proposed", "open", "active", "blocked"}


def validate(payload):
    """Return (state, errors); passing does not constitute proof of live access."""
    errors = []
    if not isinstance(payload, dict):
        return "invalid", ["Receipt must be an object."]
    if type(payload.get("schema_version")) is not int or payload["schema_version"] != 1:
        errors.append("schema_version must be 1")
    stage, scope, access, conflict = (
        payload.get(key) for key in ("stage", "scope", "access", "conflict_check")
    )
    if stage not in ("preflight", "handoff"):
        errors.append("Invalid stage")
    if scope not in ("L1", "L2", "L3", "control_plane"):
        errors.append("Invalid explicit scope")
    if access not in ("retrieved", "unavailable", "not_applicable"):
        errors.append("Invalid access")
    if conflict not in ("clear", "unresolved", "not_checked"):
        errors.append("Invalid conflict_check")
    for key in ("actor", "target_repo", "task_ref", "observed_at", "next_step"):
        if not isinstance(payload.get(key), str) or not payload[key].strip():
            errors.append(f"Missing {key}")
    try:
        observed = datetime.fromisoformat(payload["observed_at"].replace("Z", "+00:00"))
        if observed.utcoffset() is None:
            errors.append("observed_at must include timezone")
    except (KeyError, AttributeError, ValueError, TypeError):
        errors.append("Invalid observed_at")
    if isinstance(payload.get("target_repo"), str) and not re.fullmatch(
        r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", payload["target_repo"]
    ):
        errors.append("target_repo must be owner/repository")
    refs = payload.get("records")
    if not isinstance(refs, list):
        errors.append("records must be a list")
        refs = []
    evidence = payload.get("evidence_refs")
    if not isinstance(evidence, list) or any(
        not isinstance(ref, str) or not ref.strip() for ref in evidence
    ):
        errors.append("evidence_refs must be a list of non-empty references")
    seen = {}
    for ref in refs:
        if not isinstance(ref, dict):
            errors.append("Record reference must be an object")
            continue
        record_id, revision, status = (ref.get(key) for key in ("id", "revision", "status"))
        if not isinstance(record_id, str) or not isinstance(scope, str) or not re.fullmatch(
            re.escape(scope) + r"-[A-Z0-9][A-Z0-9.-]*", record_id
        ) or scope not in LAYERS:
            errors.append("Record ID must be in the selected layer")
            continue
        if record_id in seen:
            errors.append("Duplicate record reference")
        if type(revision) is not int or revision < 1:
            errors.append("Revision must be a positive integer")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append("Invalid record status")
        seen[record_id] = (revision, status)
    if scope == "control_plane":
        if access != "not_applicable" or refs:
            errors.append("Control-plane-only receipt must be not_applicable without records")
        if not isinstance(payload.get("scope_reason"), str) or not payload["scope_reason"].strip():
            errors.append("Control-plane-only exemption requires scope_reason")
    elif scope in ("L1", "L2", "L3"):
        if access == "not_applicable":
            errors.append("Layer work cannot use not_applicable")
        if access == "retrieved" and not refs:
            errors.append("Retrieved layer receipt requires record references")
        if access == "retrieved" and stage == "handoff":
            handoff_id = payload.get("handoff_record_id")
            handoff_rev = payload.get("handoff_revision")
            pair = seen.get(handoff_id) if isinstance(handoff_id, str) else None
            if (not pair or type(handoff_rev) is not int or pair[0] != handoff_rev
                    or not isinstance(pair[1], str) or pair[1] not in WRITABLE):
                errors.append("Handoff needs same-layer working record and matching revision")
            if not evidence:
                errors.append("Handoff needs evidence references")
    if errors:
        return "invalid", errors
    if conflict != "clear" or access == "unavailable":
        return "blocked", ["Access unavailable or conflict check not clear; read-only recovery only."]
    if scope == "control_plane":
        return "not_applicable", []
    return "receipt_shape_pass", []


def main(argv=None):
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
