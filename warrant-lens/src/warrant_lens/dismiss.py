"""Restatement rejection — SPEC §6 (v1 behavior)."""

# Principle 7: before the tool pushes on a claim it states the claim it is
# testing (`tool_restatement`). That restatement is independently rejectable.
# If the user rejects it, the flag is void: you cannot honestly test a claim
# you have restated wrong.
#
# v1 behavior (SPEC §6): rejection dismisses the flag and logs the dismissal.
# v2 will open the dialogic loop from the same log entry instead.
#
# Invariants this module keeps:
#
# - Pure over trace dicts. Nothing here feeds back into `pipeline.analyze`, so a
#   dismissal can never change what the tool flags on a later run (SPEC §12:
#   "Do not let the tool's tone harden under repeated dismissals").
# - Rejection voids only flags that were raised. Rejecting an unknown claim id
#   or an unflagged claim is an error, not a silent no-op, so a typo cannot
#   look like a successful dismissal.
# - Nothing is deleted. The voided trace keeps every record; the dismissal log
#   keeps the rejected restatement and the original flag, so the dismissal is
#   auditable and the original finding is recoverable.
#
# Output files follow the Aurora archival convention:
#     WARRANTLENS__TRACE__topic__v1.0__YYYY-MM-DD.dismissed.jsonl   (voided trace)
#     WARRANTLENS__TRACE__topic__v1.0__YYYY-MM-DD.dismissals.jsonl  (dismissal log)

from __future__ import annotations

import copy
import csv
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, Mapping, Optional

from . import TOOL_VERSION

DISMISSAL_REASON = "restatement_rejected"


@dataclass(frozen=True)
class Dismissal:
    """One logged rejection of a tool restatement."""

    claim_id: str
    reason: str
    """Always `restatement_rejected` in v1."""

    rejected_restatement: str
    """The restatement the user rejected, verbatim."""

    claim_text: str
    original_flag: dict
    """The attention_flag as it stood before it was voided."""

    note: str = ""
    """Optional free-text note from the user (e.g. what the claim actually says)."""

    timestamp: str = ""
    tool_version: str = TOOL_VERSION

    def to_dict(self) -> dict:
        return asdict(self)


class DismissalError(ValueError):
    """Raised when a rejection names a claim that cannot be dismissed."""


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _check_rejections(by_id: Mapping[str, dict], rejections: Mapping[str, str]) -> None:
    """Raise DismissalError if any rejection names an unknown or unflagged claim."""
    unknown: list[str] = []
    unflagged: list[str] = []
    for cid in sorted(rejections):
        record = by_id.get(cid)
        if record is None:
            unknown.append(cid)
        elif not _is_flagged(record):
            unflagged.append(cid)
    problems = [
        f"{label}: {', '.join(ids)}"
        for label, ids in (
            ("unknown claim_id(s)", unknown),
            ("claim_id(s) with no raised flag", unflagged),
        )
        if ids
    ]
    if problems:
        raise DismissalError("; ".join(problems))


def _is_flagged(record: dict) -> bool:
    return bool(record.get("attention_flag", {}).get("raised", False))


def _dismiss_one(record: dict, note: str, when: str) -> tuple[dict, Dismissal]:
    """Return the voided copy of one record and its log entry."""
    dismissal = Dismissal(
        claim_id=record.get("claim_id", ""),
        reason=DISMISSAL_REASON,
        rejected_restatement=record.get("tool_restatement", ""),
        claim_text=record.get("claim_text", ""),
        original_flag=copy.deepcopy(record.get("attention_flag", {})),
        note=note or "",
        timestamp=when,
    )
    voided = copy.deepcopy(record)
    voided["attention_flag"] = {"raised": False, "reason_code": None, "human_handoff": None}
    return voided, dismissal


def reject_restatements(
    records: list[dict],
    rejections: Mapping[str, str],
    *,
    timestamp: Optional[str] = None,
) -> tuple[list[dict], list[Dismissal]]:
    """
    Void the flags whose restatement the user rejected.

    `records` are trace dicts (one per JSONL line). `rejections` maps claim_id
    to an optional note. Returns (voided_records, dismissals). The input list
    is not modified.
    """
    _check_rejections({r.get("claim_id"): r for r in records}, rejections)
    when = timestamp or _now()
    voided: list[dict] = []
    dismissals: list[Dismissal] = []
    for r in records:
        cid = r.get("claim_id")
        if cid in rejections:
            new_r, dismissal = _dismiss_one(r, rejections[cid], when)
            voided.append(new_r)
            dismissals.append(dismissal)
        else:
            voided.append(copy.deepcopy(r))
    return voided, dismissals


# ---- file helpers ----

def _sibling(trace_path: Path, suffix: str) -> Path:
    """
    Derive an output path from a trace path.

    A `.dismissed.jsonl` input maps back to its original stem, so a second
    round of rejections against the voided trace updates the same two files
    instead of nesting suffixes.
    """
    name = trace_path.name
    if name.endswith(".dismissed.jsonl"):
        return trace_path.with_name(name[: -len(".dismissed.jsonl")] + suffix)
    if name.endswith(".jsonl"):
        return trace_path.with_name(name[: -len(".jsonl")] + suffix)
    return trace_path.with_name(name + suffix)


def dismissed_trace_filename(trace_path: Path) -> Path:
    return _sibling(trace_path, ".dismissed.jsonl")


def dismissal_log_filename(trace_path: Path) -> Path:
    return _sibling(trace_path, ".dismissals.jsonl")


def load_rejections_csv(path: Path) -> dict[str, str]:
    """Read `claim_id[,note]` rows. A header row naming claim_id is allowed."""
    out: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if not row or not row[0].strip():
                continue
            cid = row[0].strip()
            if cid == "claim_id":
                continue
            out[cid] = row[1].strip() if len(row) > 1 else ""
    return out


def _write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_dismissal(
    trace_path: Path,
    rejections: Mapping[str, str],
    *,
    out_dir: Optional[Path] = None,
) -> tuple[Path, Path, list[Dismissal]]:
    """
    Load a trace, reject restatements, write the voided trace + log.

    The dismissal log is appended to when it already exists. To keep one
    history across sessions, run later rounds against the `.dismissed.jsonl`
    file: its earlier voids are kept and the same two files are updated.
    """
    from .calibrate import load_trace

    records = load_trace(trace_path)
    voided, dismissals = reject_restatements(records, rejections)

    base = trace_path if out_dir is None else out_dir / trace_path.name
    voided_path = dismissed_trace_filename(base)
    log_path = dismissal_log_filename(base)

    _write_jsonl(voided_path, voided)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as f:
        for d in dismissals:
            f.write(json.dumps(d.to_dict(), ensure_ascii=False) + "\n")
    return voided_path, log_path, dismissals
