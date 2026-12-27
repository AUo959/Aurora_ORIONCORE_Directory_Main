"""Simulation-sourced field completion for existing CanonRec records."""

# Field completion (v0.14) fills an open field on a committed record only from
# cited sources, and ACE never invents the value. Some open fields have no
# source at all: G.U.S. Kharon's class, Mek'thor's nature. Canon resolves those
# through the simulation, so this module turns a committed simulation run into
# the cited source.
#
# Under the State Classification Model (2026-07-27), a simulated event is
# Current Canon as a record of that event when it is deterministic, committed
# and carries full provenance. The checks here hold a run to that standard
# before any of its values reach the field-completion request:
#
#   1. the run artifact lives under reports/simulation/ and is committed, with
#      no uncommitted edits;
#   2. it validates against catalog/schemas/aurora_ace_simulation_field_
#      determination.schema.json (classification block, section 8 provenance,
#      the operator assignment that authorised it);
#   3. its baseline commit exists in this repository, and its CanonRec commit
#      exists in CanonRec;
#   4. the target record is unchanged since that CanonRec commit, so the run
#      decided against the record as it stands.
#
# The result is an ordinary field-completion context. Conflict checks, the
# validator, the preview/commit token gate and the revision log all apply
# unchanged; a value that would overwrite canon still needs a ruling.

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from .core import CANONREC_REL, ROOT, ACEError, file_sha256, validate_json_schema
from .field_completion import compile_field_completion_query, safe_target
from .materialize import _git

SIMULATION_ROOT = Path("reports/simulation")
SCHEMA_REL = Path("catalog/schemas/aurora_ace_simulation_field_determination.schema.json")
_INVALID = "input_validation_failed"


def _relative_artifact(artifact_ref: Any) -> Path:
    """Return the artifact path relative to the root, if it is a JSON file under reports/simulation."""
    if not isinstance(artifact_ref, str) or not artifact_ref.strip():
        raise ACEError("artifact_ref must name one simulation run artifact", code=_INVALID)
    rel = Path(artifact_ref.strip())
    inside = SIMULATION_ROOT in rel.parents and ".." not in rel.parts
    if rel.is_absolute() or not inside or rel.suffix != ".json":
        raise ACEError("artifact_ref must be a JSON file under reports/simulation", code=_INVALID)
    return rel


def _artifact_path(root: Path, artifact_ref: str) -> tuple[Path, str]:
    """Resolve a run artifact, refusing anything outside reports/simulation."""
    rel = _relative_artifact(artifact_ref)
    # Git records a symlink's target text, not the bytes it points at, so a linked artifact has no commit of its own.
    if any((root / part).is_symlink() for part in [rel, *rel.parents][:-1]):
        raise ACEError(f"simulation artifact is reached through a symlink: {rel.as_posix()}", code=_INVALID)
    path = (root / rel).resolve()
    if root.resolve() not in path.parents or not path.is_file():
        raise ACEError(f"simulation artifact does not exist: {rel.as_posix()}", code="target_unavailable")
    return path, rel.as_posix()


def _committed_at(root: Path, rel: str) -> str:
    """Return the commit that last changed the artifact, refusing uncommitted state."""
    if not _git(root, "ls-files", "--", rel, check=False):
        raise ACEError(f"simulation artifact is not committed: {rel}", code=_INVALID)
    if _git(root, "status", "--porcelain", "--", rel, check=False):
        raise ACEError(f"simulation artifact has uncommitted changes: {rel}", code=_INVALID)
    return _git(root, "log", "-1", "--format=%H", "--", rel)


def _commit_exists(repo: Path, sha: str) -> bool:
    """Return True when ``sha`` names a commit in ``repo``."""
    return bool(_git(repo, "rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}", check=False))


def _check_schema(root: Path, path: Path) -> None:
    """Validate the artifact against the determination contract."""
    report = validate_json_schema(path, root / SCHEMA_REL, root=root)
    if not report.get("ok"):
        details = "; ".join(
            f"{'/'.join(map(str, e['path'])) or '<root>'}: {e['message']}" for e in report.get("errors", [])
        )
        raise ACEError(f"simulation artifact fails its contract: {details}", code=_INVALID)


def _check_commits(root: Path, provenance: Mapping[str, Any]) -> None:
    """Require the run's baseline and CanonRec commits to exist."""
    if not _commit_exists(root, provenance["baseline_commit"]):
        raise ACEError("simulation baseline_commit is not a commit in this repository", code=_INVALID)
    if not _commit_exists(root / CANONREC_REL, provenance["canonrec_commit"]):
        raise ACEError("simulation canonrec_commit is not a commit in CanonRec", code=_INVALID)


def load_run(root: Path, artifact_ref: str) -> dict[str, Any]:
    """Load and verify one committed simulation run artifact."""
    path, rel = _artifact_path(root, artifact_ref)
    commit = _committed_at(root, rel)
    _check_schema(root, path)
    document = json.loads(path.read_text(encoding="utf-8"))
    _check_commits(root, document["provenance"])
    return {"document": document, "artifact_ref": rel, "commit": commit, "sha256": file_sha256(path)}


def _target_unchanged(root: Path, canonrec_commit: str, target_ref: str) -> None:
    """Refuse a run that decided against an older version of the record."""
    changed = _git(root / CANONREC_REL, "diff", "--name-only", canonrec_commit, "HEAD", "--", target_ref)
    if changed:
        raise ACEError(
            f"{target_ref} changed in CanonRec after the run's canonrec_commit; rerun the simulation",
            code="baseline_drift",
        )


def _determinations_for(document: Mapping[str, Any], target_ref: str) -> list[Mapping[str, Any]]:
    """Return the run's determinations for one record, one per field."""
    rows = [row for row in document["determinations"] if row["target_ref"] == target_ref]
    if not rows:
        raise ACEError(f"the simulation run makes no determination for {target_ref}", code=_INVALID)
    fields = [row["field"] for row in rows]
    if len(set(fields)) != len(fields):
        raise ACEError(f"the simulation run determines a field of {target_ref} more than once", code=_INVALID)
    return rows


def _basis(run: Mapping[str, Any], rows: list[Mapping[str, Any]]) -> str:
    """Describe the run's provenance and its stated basis for each value."""
    prov = run["document"]["provenance"]
    reasons = "; ".join(f"{row['field']}: {row['basis']}" for row in rows)
    return (
        f"Deterministic simulation run {prov['run_id']} (event {prov['event_id']}, scenario "
        f"{prov['scenario_id']}, seed {prov['seed']}, baseline {prov['baseline_commit']}, CanonRec "
        f"{prov['canonrec_commit']}, {prov['tool']} {prov['tool_version']}), authorised by "
        f"{run['document']['authority_ref']}. {reasons}"
    )


def field_context(root: Path, artifact_ref: str, target_ref: str) -> dict[str, Any]:
    """Build a field-completion context whose cited source is a verified simulation run."""
    target = safe_target(target_ref).as_posix()
    run = load_run(root, artifact_ref)
    _target_unchanged(root, run["document"]["provenance"]["canonrec_commit"], target)
    rows = _determinations_for(run["document"], target)
    return {
        "target_ref": target,
        "updates": {row["field"]: row["value"] for row in rows},
        "field_certainties": {row["field"]: row["certainty"] for row in rows if "certainty" in row},
        "resolve_undetermined": [item for row in rows for item in row.get("resolves_undetermined", [])],
        "remove_fields": list(dict.fromkeys(item for row in rows for item in row.get("retires_fields", []))),
        "source_refs": [f"ORIONCORE:{run['artifact_ref']}@{run['commit']}#sha256={run['sha256']}"],
        "basis": _basis(run, rows),
    }


def compile_simulation_field_query(
    question: str,
    artifact_ref: str,
    target_ref: str,
    *,
    mode: str = "commit_ready",
    root: Path = ROOT,
) -> dict[str, Any]:
    """Compile a field-completion query sourced from one committed simulation run."""
    context = field_context(root, artifact_ref, target_ref)
    return compile_field_completion_query(question, context, mode=mode, root=root)
