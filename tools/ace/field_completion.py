"""Existing-record field completion and revision for ACE (issue #144)."""

# Generic entity completion is new-entity-only and canon retrieval is read-only,
# so a gap in a record that already exists (for example ``class_id: null`` on a
# committed vessel) had no executable route. This module holds the request
# contract, the conflict and reference checks, and the patched candidate record.
# ``field_completion_runtime`` resolves and publishes; ``field_completion_receipts``
# builds the determination receipts.
#
# ACE never invents the values here. They arrive with provenance, and the
# candidate records the prior value of every field it changes.

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Mapping

from .canon_resolution import DEFAULT_EQUIVALENT_CLAIM_PATHS, FIELD_COMPLETION_CAPABILITY, _field_certainty_path
from .core import (
    ACEError,
    CANONREC_REL,
    ROOT,
    SCHEMA_VERSION,
    file_sha256,
    repository_baselines,
    semantic_sha256,
    utc_now,
)
from .generic_entity import CANONICAL_L2_KINDS

FIELD_COMPLETION_VERSION = "0.1.0"
FIELD_COMPLETION_POLICY_REF = "ace.policy.l2.existing-record-field-completion.v1"
FIELD_MATERIALIZATION_POLICY_REF = "ace.policy.materialization.field-revision-owner-or-delegated.v1"
FIELD_RESOLVER_CAPABILITY = FIELD_COMPLETION_CAPABILITY
FIELD_MATERIALIZER_CAPABILITY = "ace.capability.canonrec.materialize.field_revision"
FIELD_TARGET_ROOT = Path("canon/L2/entities")
CANON_CERTAINTY = "CANON"
REVISION_LOG_FIELD = "ace_field_revisions"
PROTECTED_FIELDS = frozenset(
    {
        "entity_id",
        "canonical_id",
        "entity_kind",
        "name",
        "canonical_name",
        "aliases",
        "certainty",
        "ace_provenance",
        REVISION_LOG_FIELD,
        "naming_exemption",
        "naming_receipt",
    }
)
_FIELD_NAME_CHARS = frozenset("abcdefghijklmnopqrstuvwxyz0123456789_")
_INVALID = "input_validation_failed"


def _is_text(item: Any) -> bool:
    return isinstance(item, str) and bool(item.strip())


def _require_strings(value: Any, label: str, *, allow_empty: bool = True) -> list[str]:
    items = [] if value is None else value
    if not isinstance(items, list) or not all(map(_is_text, items)):
        raise ACEError(f"{label} must be an array of non-empty strings", code=_INVALID)
    if not (allow_empty or items):
        raise ACEError(f"{label} must not be empty", code=_INVALID)
    return [item.strip() for item in items]


def _check_field_name(name: Any) -> str:
    if not isinstance(name, str) or not name or not set(name) <= _FIELD_NAME_CHARS:
        raise ACEError(f"field name must be a lowercase top-level key: {name!r}", code=_INVALID)
    if name in PROTECTED_FIELDS or name.endswith("_certainty"):
        raise ACEError(f"field {name} is protected and cannot be completed here", code=_INVALID)
    return name


def safe_target(target_ref: Any) -> Path:
    """Return the record path relative to CanonRec, refusing anything outside the entity tree."""
    if not isinstance(target_ref, str) or not target_ref.strip():
        raise ACEError("target_ref must name one CanonRec record", code=_INVALID)
    rel = Path(target_ref.strip())
    inside = FIELD_TARGET_ROOT in rel.parents
    if rel.is_absolute() or ".." in rel.parts or rel.suffix != ".json" or not inside:
        raise ACEError("target_ref must be a JSON record under canon/L2/entities", code=_INVALID)
    return rel


def required_text(value: Any, message: str) -> str:
    """Return stripped text or fail closed with ``message``."""
    if not isinstance(value, str) or not value.strip():
        raise ACEError(message, code=_INVALID)
    return value.strip()


def _optional_text(value: Any, message: str) -> str | None:
    return None if value is None else required_text(value, message)


def _updates(context: Mapping[str, Any]) -> dict[str, Any]:
    updates = context.get("updates")
    if not isinstance(updates, Mapping) or not updates:
        raise ACEError("field completion requires a non-empty updates object", code=_INVALID)
    return {_check_field_name(key): copy.deepcopy(value) for key, value in updates.items()}


def _field_certainties(context: Mapping[str, Any]) -> dict[str, str]:
    certainties = context.get("field_certainties") or {}
    valid = isinstance(certainties, Mapping) and all(isinstance(v, str) and v for v in certainties.values())
    if not valid:
        raise ACEError("field_certainties must map field names to certainty tags", code=_INVALID)
    return {_check_field_name(key): value for key, value in certainties.items()}


def normalize_context(context: Mapping[str, Any]) -> dict[str, Any]:
    """Validate and normalize a field-completion request context."""
    if not isinstance(context, Mapping):
        raise ACEError("field completion context must be an object", code=_INVALID)
    normalized = {
        "target_ref": safe_target(context.get("target_ref")).as_posix(),
        "updates": _updates(context),
        "remove_fields": [
            _check_field_name(item) for item in _require_strings(context.get("remove_fields"), "remove_fields")
        ],
        "resolve_undetermined": _require_strings(context.get("resolve_undetermined"), "resolve_undetermined"),
        "field_certainties": _field_certainties(context),
        "source_refs": _require_strings(context.get("source_refs"), "source_refs", allow_empty=False),
        "basis": required_text(context.get("basis"), "field completion requires a basis statement"),
        "ruling_ref": _optional_text(context.get("ruling_ref"), "ruling_ref must be a non-empty string when supplied"),
    }
    if set(normalized["updates"]) & set(normalized["remove_fields"]):
        raise ACEError("a field cannot be both updated and removed", code=_INVALID)
    if not set(normalized["field_certainties"]) <= set(normalized["updates"]):
        raise ACEError("field_certainties may only name updated fields", code=_INVALID)
    return normalized


def load_target(canonrec: Path, target_ref: str) -> tuple[Path, dict[str, Any]]:
    """Load the target record, refusing paths that escape CanonRec."""
    canon_root = canonrec.resolve()
    path = (canon_root / target_ref).resolve()
    if canon_root not in path.parents or not path.is_file():
        raise ACEError(f"field completion target does not exist in CanonRec: {target_ref}", code="target_unavailable")
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ACEError(f"field completion target is not readable JSON: {target_ref}", code="invalid_manifest") from exc
    if not isinstance(record, dict) or record.get("entity_kind") not in CANONICAL_L2_KINDS:
        raise ACEError("field completion target is not a native CanonRec L2 entity record", code=_INVALID)
    if record.get("certainty") != CANON_CERTAINTY:
        raise ACEError("field completion only revises committed CANON records", code=_INVALID)
    return path, record


def _requested_outputs(updates: Mapping[str, Any], entity_id: str) -> list[dict[str, Any]]:
    return [
        {
            "field_path": f"entity.fields.{name}",
            "required": True,
            "preferred_capability_refs": [FIELD_RESOLVER_CAPABILITY],
            "description": f"Completed or revised value for {name} on existing record {entity_id}.",
        }
        for name in sorted(updates)
    ]


def _answer_contract() -> dict[str, Any]:
    return {
        "compiler_version": f"ace-answer-contract-field-completion-{FIELD_COMPLETION_VERSION}",
        "interpretation_basis": ["subject:existing_l2_entity", "sourced_field_values", "native_canonrec_record"],
        "coverage_policy": "all_mandatory_semantics_satisfied",
        "requirements": [
            {
                "requirement_id": "ace.semantic.field.sourced_revision",
                "semantic_type": "canonrec_existing_record_field_revision",
                "description": "Fill or revise fields on one committed record from cited sources without "
                "overriding canon silently.",
                "required": True,
                "accepts_state_derived": False,
                "accepts_connective_rendering": False,
                "acceptable_origins": ["specialist_tool_output"],
                "minimum_evidence": ["source_refs", "prior_value", "canon_reconciler_validation"],
            }
        ],
    }


def _policies(mode: str) -> dict[str, Any]:
    budgets = {"max_tool_calls": 4, "max_new_entities": 0, "max_wall_seconds": 20, "max_output_bytes": 524288}
    return {
        "generation_policy": {
            "canonical_completion_allowed": True,
            "constitutive_simulation_allowed": False,
            "analytical_simulation_allowed": False,
            "prefer_existing_specialists": True,
            "connective_synthesis_policy": "none_values_are_sourced",
            "deterministic_required": True,
            "stable_seed": None,
            "reserved_decision_policy_ref": "ace.policy.reserved-decisions.v1",
        },
        "execution_policy": {
            "mode": mode,
            "delegation_policy_ref": FIELD_COMPLETION_POLICY_REF,
            "allowed_side_effects": [] if mode == "plan_only" else ["write_transaction_workspace"],
            "budgets": budgets,
        },
        "response_policy": {
            "include_human_answer": True,
            "include_execution_plan": True,
            "include_field_provenance": True,
            "include_replay_command": True,
        },
    }


def compile_field_completion_query(
    question: str,
    context: Mapping[str, Any],
    *,
    mode: str = "commit_ready",
    requester_kind: str = "user",
    requester_id: str = "ORION.ROLE.PILOT",
    session_ref: str | None = None,
    root: Path = ROOT,
) -> dict[str, Any]:
    """Compile one existing-record field completion or revision request."""
    text = required_text(question, "question must not be empty")
    if mode not in {"plan_only", "commit_ready"}:
        raise ACEError("field completion supports plan_only and commit_ready", code=_INVALID)
    normalized = normalize_context(context)
    path, record = load_target(root / CANONREC_REL, normalized["target_ref"])
    entity_id = str(record.get("entity_id") or record.get("canonical_id") or path.stem)
    baseline = file_sha256(path)
    suffix = semantic_sha256({"question": text, "context": normalized, "baseline": baseline})[:20]
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "ace_query_envelope",
        "query_id": f"ace.query.field.{suffix}",
        "created_at": utc_now(),
        "requester": {"kind": requester_kind, "requester_id": requester_id, "session_ref": session_ref},
        "question": text,
        "query_kind": "revise",
        "scope": {
            "repositories": ["root", "CanonRec"],
            "layers": ["L2"],
            "target_repository": "CanonRec",
            "target_paths": [normalized["target_ref"]],
            "temporal_basis": "explicit_commit_set",
        },
        "baselines": repository_baselines(root),
        "subject": {
            "subject_ref": entity_id,
            "entity_type": str(record["entity_kind"]),
            "existence_status": "known",
            "contextual_refs": list(normalized["source_refs"]),
            "context": {**normalized, "target_baseline_sha256": baseline},
        },
        "requested_outputs": _requested_outputs(normalized["updates"], entity_id),
        "answer_contract": _answer_contract(),
        **_policies(mode),
    }


def _value_is_canonical(record: Mapping[str, Any], field: str) -> bool:
    if record.get(field) is None:
        return False
    marker = record.get(_field_certainty_path(field))
    return marker is None or marker == CANON_CERTAINTY


def _dot_get_optional(record: Mapping[str, Any], path: str) -> Any:
    current: Any = record
    for part in path.split("."):
        if not isinstance(current, Mapping) or part not in current:
            return None
        current = current[part]
    return current


def _clashes(record: Mapping[str, Any], field: str, value: Any) -> list[str]:
    clashes = [field] if _value_is_canonical(record, field) and record[field] != value else []
    for other in DEFAULT_EQUIVALENT_CLAIM_PATHS.get(field, ()):
        existing = _dot_get_optional(record, other)
        if existing is not None and existing != value:
            clashes.append(other)
    return clashes


def _conflict(target_ref: str, field: str, clashes: list[str], query_id: str) -> dict[str, Any]:
    paths = sorted({field, *clashes})
    return {
        "conflict_id": f"ace.conflict.field.{semantic_sha256({'target': target_ref, 'paths': paths})[:16]}",
        "kind": "mutually_exclusive_committed_claims",
        "claim_refs": [
            *(f"CanonRec:{target_ref}#{path}" for path in sorted(clashes)),
            f"ACE:{query_id}#updates.{field}",
        ],
        "source_refs": [target_ref],
        "reason": (
            f"Updating {field} would contradict the committed canonical value at "
            f"{', '.join(clashes)}; ACE does not overwrite canon without a ruling."
        ),
        "minimal_decision": "Supply ruling_ref for a reconciled revision, or drop the update.",
    }


def conflicts_for(record: Mapping[str, Any], context: Mapping[str, Any], query_id: str) -> list[dict[str, Any]]:
    """Return canonical values that the requested updates would contradict."""
    if context.get("ruling_ref"):
        return []
    conflicts = []
    for field, value in sorted(context["updates"].items()):
        clashes = _clashes(record, field, value)
        if clashes:
            conflicts.append(_conflict(context["target_ref"], field, clashes, query_id))
    return conflicts


def _entity_ids(canonrec: Path) -> set[str]:
    ids: set[str] = set()
    for path in sorted((canonrec / FIELD_TARGET_ROOT).rglob("*.json")):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(row, Mapping):
            ids.update(
                str(row[key]) for key in ("entity_id", "canonical_id", "class_id") if isinstance(row.get(key), str)
            )
    return ids


def assert_references(updates: Mapping[str, Any], canonrec: Path) -> None:
    """Fail closed when an updated ``*_id`` value names no CanonRec entity."""
    references = {field: value for field, value in updates.items() if field.endswith("_id") and isinstance(value, str)}
    if not references:
        return
    known = _entity_ids(canonrec)
    dangling = sorted(f"{field}={value}" for field, value in references.items() if value not in known)
    if dangling:
        raise ACEError(
            f"field completion references unknown CanonRec entities: {', '.join(dangling)}",
            code=_INVALID,
        )


def _apply_updates(candidate: dict[str, Any], context: Mapping[str, Any]) -> list[dict[str, Any]]:
    changes = []
    for field, value in sorted(context["updates"].items()):
        prior = candidate.get(field)
        if prior == value:
            raise ACEError(f"field {field} already holds the requested value", code=_INVALID)
        changes.append({"field": field, "prior_value": prior, "value": value})
        candidate[field] = copy.deepcopy(value)
        marker = _field_certainty_path(field)
        certainty = context["field_certainties"].get(field)
        if certainty is not None or marker in candidate:
            candidate[marker] = certainty or CANON_CERTAINTY
    return changes


def _apply_removals(candidate: dict[str, Any], fields: list[str]) -> list[dict[str, Any]]:
    changes = []
    for field in fields:
        if field not in candidate:
            raise ACEError(f"remove_fields names absent field {field}", code=_INVALID)
        changes.append({"field": field, "prior_value": candidate.pop(field), "value": None, "removed": True})
    return changes


def candidate_record(record: Mapping[str, Any], context: Mapping[str, Any], query_id: str) -> dict[str, Any]:
    """Return the patched record with its revision-log entry appended."""
    candidate = copy.deepcopy(dict(record))
    changes = _apply_updates(candidate, context) + _apply_removals(candidate, context["remove_fields"])
    _resolve_undetermined(candidate, context["resolve_undetermined"])
    if isinstance(candidate.get("doc_sources"), list):
        candidate["doc_sources"] = list(dict.fromkeys([*candidate["doc_sources"], *context["source_refs"]]))
    candidate[REVISION_LOG_FIELD] = [
        *list(record.get(REVISION_LOG_FIELD) or []),
        {
            "query_id": query_id,
            "policy_ref": FIELD_COMPLETION_POLICY_REF,
            "changes": changes,
            "resolved_undetermined": list(context["resolve_undetermined"]),
            "source_refs": list(context["source_refs"]),
            "basis": context["basis"],
            "ruling_ref": context["ruling_ref"],
        },
    ]
    return candidate


def _resolve_undetermined(candidate: dict[str, Any], items: list[str]) -> None:
    if not items:
        return
    current = candidate.get("undetermined")
    if not isinstance(current, list) or any(item not in current for item in items):
        raise ACEError("resolve_undetermined names items the record does not list", code=_INVALID)
    candidate["undetermined"] = [item for item in current if item not in items]
