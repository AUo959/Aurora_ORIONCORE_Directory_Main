"""Resolve an L1 lookup to committed CanonRec evidence and build a receipt."""

# This is the "Aurora's L1 path" that ACE routes L1 subjects to
# (RULING-ACE-SCOPE-L1, CanonRec DRIFT_LOG 2026-12-10). It retrieves only. It
# never creates, edits or promotes an L1 record: L1 changes rest on owner
# rulings recorded in CanonRec DRIFT_LOG.md. See
# docs/AURORA_L1_PATH__CONTRACT__v0.1__2026-12-11.md.

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess  # nosec B404 -- fixed read-only Git argv, no shell.
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .index import L1Entry, build_l1_index, normalize

_SHA = re.compile(r"[0-9a-f]{40}")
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
    "UNCOMMITTED_L1_SOURCES": (
        "canon/L1 or canon/AURORA.md differs from the cited commit, so nothing read there is committed evidence. "
        "Commit, stash or remove the local changes, or read a clean checkout, then resolve again."
    ),
}


def _git_dir(canonrec: Path) -> Path | None:
    """Return the Git directory of a checkout, following a ``gitdir:`` file."""
    dot_git = canonrec / ".git"
    if dot_git.is_dir():
        return dot_git
    if dot_git.is_file():
        pointer = dot_git.read_text(encoding="utf-8").strip()
        if pointer.startswith("gitdir:"):
            return (canonrec / pointer.split(":", 1)[1].strip()).resolve()
    return None


def _packed_ref(git_dir: Path, ref: str) -> str | None:
    """Return a ref's commit from ``packed-refs``, if listed there."""
    packed = git_dir / "packed-refs"
    if not packed.is_file():
        return None
    for line in packed.read_text(encoding="utf-8").splitlines():
        parts = line.split(" ")
        if len(parts) == 2 and parts[1] == ref:
            return parts[0]
    return None


def canonrec_commit(canonrec: Path) -> str | None:
    """Return the CanonRec checkout's HEAD commit by reading Git files, or None."""
    git_dir = _git_dir(canonrec)
    if git_dir is None or not (git_dir / "HEAD").is_file():
        return None
    head = (git_dir / "HEAD").read_text(encoding="utf-8").strip()
    if not head.startswith("ref:"):
        return head if _SHA.fullmatch(head) else None
    commit = _resolve_ref(git_dir, head.split(":", 1)[1].strip())
    return commit if commit and _SHA.fullmatch(commit) else None


def _resolve_ref(git_dir: Path, ref: str) -> str | None:
    """Return the commit a symbolic ref names, from loose refs or ``packed-refs``."""
    common = git_dir / "commondir"
    base = (git_dir / common.read_text(encoding="utf-8").strip()).resolve() if common.is_file() else git_dir
    loose = base / ref
    return loose.read_text(encoding="utf-8").strip() if loose.is_file() else _packed_ref(base, ref)


def l1_sources_committed(canonrec: Path) -> bool:
    """Return whether canon/L1 and Aurora's record match HEAD; a Git failure counts as a mismatch."""
    argv = [shutil.which("git") or "/usr/bin/git", "-C", str(canonrec)]
    argv += ["status", "--porcelain", "--ignored", "--untracked-files=all", "--", "canon/L1", "canon/AURORA.md"]
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    result = subprocess.run(  # noqa: S603 -- fixed Git argv, no shell. # nosemgrep: python.lang.security.audit.dangerous-subprocess-use-audit.dangerous-subprocess-use-audit # nosec B603
        argv, capture_output=True, text=True, check=False, timeout=120, env=env
    )
    return result.returncode == 0 and not result.stdout.strip()


def match_entries(query: str, entries: list[L1Entry]) -> list[L1Entry]:
    """Return the matching entries; a seat yields to the identity that holds it."""
    key = normalize(query)
    if not key:
        return []
    matches = [entry for entry in entries if key in entry.names or key == normalize(entry.ref)]
    seats = {entry.facts.get("l1_seat") for entry in matches}
    return [entry for entry in matches if entry.ref not in seats]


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
    commit = canonrec_commit(canonrec)
    committed = _git_dir(canonrec) is None or l1_sources_committed(canonrec)
    matches = match_entries(query, build_l1_index(canonrec)) if committed else []
    status = _status(matches) if committed else "UNCOMMITTED_L1_SOURCES"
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


def shareable_liora() -> dict:
    """Closed projection of the Pilot's shareable brief. No general index or query echo."""
    return {
        "subject": "Liora",
        "scope": "Orion Station L1",
        "citation": "Orion L1 · Liora · Pilot design brief § Established design",
        "facts": [
            "Liora is part of life aboard Orion Station. She helps the crew sustain joy, "
            "fun and connection over long stretches in deep space.",
            "She can choose playful, recognizable avatars on permitted displays, organize "
            "movie nights, suggest coffee or privately offer to listen.",
            "Participation is voluntary. Silence and refusal carry no penalty. Personal "
            "conversations stay private.",
            "She does not assess crew, mediate disagreements, handle security or safety, "
            "or report personal exchanges to Command. She is outside the GUMAS population.",
        ],
    }
