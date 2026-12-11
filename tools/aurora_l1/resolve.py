"""Resolve an L1 lookup to committed CanonRec evidence and build a receipt.

This is the "Aurora's L1 path" that ACE routes L1 subjects to
(RULING-ACE-SCOPE-L1, CanonRec DRIFT_LOG 2026-12-10). It retrieves only.
It never creates, edits or promotes an L1 record: L1 changes rest on owner
rulings recorded in CanonRec ``DRIFT_LOG.md``. See
``docs/AURORA_L1_PATH__CONTRACT__v0.1__2026-12-11.md``.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .index import L1Entry, build_l1_index, normalize

RECEIPT_TYPE = "aurora_l1_resolution_receipt"
RECEIPT_VERSION = "0.1.0"
CONTRACT_REF = "docs/AURORA_L1_PATH__CONTRACT__v0.1__2026-12-11.md"
SCOPE_RULING_REF = "CanonRec:DRIFT_LOG.md#RULING-ACE-SCOPE-L1"
AUTHORITY_NOTE = (
    "Retrieval only. Aurora's L1 path reads committed CanonRec L1 sources; it does not decide "
    "new or disputed L1 facts. Those rest on owner rulings recorded in CanonRec DRIFT_LOG.md."
)
NEXT_STEPS = {
    "RETRIEVED_L1": "Use the cited record. Quote its source path and hash with any answer built on it.",
    "AMBIGUOUS_L1": "Name the intended referent by its ref (for example ORION.ENTITY.0020) and resolve again.",
    "NO_L1_RECORD": (
        "No committed L1 record matches. Do not create one here or hand the subject to ACE: "
        "an L1 record needs an owner ruling recorded in CanonRec DRIFT_LOG.md first."
    ),
}


def canonrec_commit(canonrec: Path) -> str | None:
    """Return the CanonRec checkout's HEAD commit, or None outside a Git checkout."""
    try:
        result = subprocess.run(  # noqa: S603 - fixed read-only git argv
            ["git", "-C", str(canonrec), "rev-parse", "HEAD"],  # noqa: S607 - git from PATH, as in ace.core
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    commit = result.stdout.strip()
    return commit if result.returncode == 0 and commit else None


def match_entries(query: str, entries: list[L1Entry]) -> list[L1Entry]:
    """Return the entries whose ref, name or alias matches the query."""
    key = normalize(query)
    if not key:
        return []
    return [entry for entry in entries if key in entry.names or key == normalize(entry.ref)]


def _status(matches: list[L1Entry]) -> str:
    """Return the resolution status for a set of matches."""
    refs = {entry.ref for entry in matches}
    if not refs:
        return "NO_L1_RECORD"
    return "RETRIEVED_L1" if len(refs) == 1 else "AMBIGUOUS_L1"


def _match_record(entry: L1Entry) -> dict[str, Any]:
    """Return the receipt form of one match, without its internal name keys."""
    record = asdict(entry)
    record.pop("names")
    return record


def _receipt_id(query: str, commit: str | None, refs: list[str]) -> str:
    """Return a deterministic receipt id for a query against a CanonRec revision."""
    payload = json.dumps([normalize(query), commit, refs], sort_keys=True).encode("utf-8")
    return f"aurora.l1.resolution.{hashlib.sha256(payload).hexdigest()[:20]}"


def resolve_l1(query: str, canonrec: Path) -> dict[str, Any]:
    """Resolve an L1 name, alias or ref and return a receipt with cited evidence."""
    matches = match_entries(query, build_l1_index(canonrec))
    status = _status(matches)
    commit = canonrec_commit(canonrec)
    refs = sorted({entry.ref for entry in matches})
    return {
        "record_type": RECEIPT_TYPE,
        "receipt_version": RECEIPT_VERSION,
        "receipt_id": _receipt_id(query, commit, refs),
        "contract_ref": CONTRACT_REF,
        "scope_ruling_ref": SCOPE_RULING_REF,
        "query": query,
        "layer": "L1",
        "status": status,
        "canonrec_commit": commit,
        "matches": [_match_record(entry) for entry in matches],
        "writes": [],
        "authority": AUTHORITY_NOTE,
        "next_step": NEXT_STEPS[status],
    }
