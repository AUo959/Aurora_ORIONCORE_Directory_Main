"""Existing-record field completion and revision for ACE (issue #144).

Generic entity completion is new-entity-only and canon retrieval is read-only,
so a gap in a record that already exists (for example ``class_id: null`` on a
committed vessel) had no executable route. This module provides one:

- the caller names one committed CanonRec L2 record and the top-level fields to
  fill, with the committed or recovered sources the values come from;
- ACE refuses identity fields, dangling ``*_id`` references, and any change to
  a value that is already canonical unless a ruling reference is supplied, and
  surfaces disagreement with an equivalent claim path as TRUE_CONFLICT;
- the patched record must pass the existing Aurora Canon Reconciler validator;
- publication is a compare-and-swap single-file commit that ends in a
  ``CANON_REVISION`` determination.

ACE never invents the values here. They arrive with provenance, and the
receipt records the prior value of every field it changes.
"""

from __future__ import annotations

import copy
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Mapping

from .canon_resolution import DEFAULT_EQUIVALENT_CLAIM_PATHS, FIELD_COMPLETION_CAPABILITY, _field_certainty_path
from .core import (
    ACEError,
    CANONREC_REL,
    CONTRACT_REF,
    ENGINE_VERSION,
    ROOT,
    SCHEMA_VERSION,
    file_sha256,
    repository_baselines,
    semantic_sha256,
    strip_volatile_fields,
    utc_now,
    write_json,
)
from .generic_entity import CANONICAL_L2_KINDS, VALIDATOR_REL, _validator_report
from .generic_entity_validation import validate_json_payload
from .ledger import append_determination
from .materialize import (
    AUTHORITY_MODES,
    SUPPORTED_TARGET_REPOSITORY,
    _assert_clean_feature_branch,
    _assert_commit_ready,
    _canonrec_baseline,
    _git,
    _validate_receipt,
    _write_json_atomic,
)

FIELD_COMPLETION_VERSION = "0.1.0"
FIELD_COMPLETION_POLICY_REF = "ace.policy.l2.existing-record-field-completion.v1"
FIELD_MATERIALIZATION_POLICY_REF = "ace.policy.materialization.field-revision-owner-or-delegated.v1"
FIELD_RESOLVER_CAPABILITY = FIELD_COMPLETION_CAPABILITY
FIELD_MATERIALIZER_CAPABILITY = "ace.capability.canonrec.materialize.field_revision"
FIELD_TARGET_ROOT = Path("canon/L2/entities")
DETERMINATION_SCHEMA_REL = Path("catalog/schemas/aurora_ace_determination_receipt.schema.json")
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


def _require_strings(value: Any, label: str, *, allow_empty: bool = True) -> list[str]:
    if value is None:
        value = []
    if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
        raise ACEError(f"{label} must be an array of non-empty strings", code="input_validation_failed")
    if not allow_empty and not value:
        raise ACEError(f"{label} must not be empty", code="input_validation_failed")
    return [item.strip() for item in value]


def _check_field_name(name: Any) -> str:
    if not isinstance(name, str) or not name or not set(name) <= _FIELD_NAME_CHARS:
        raise ACEError(f"field name must be a lowercase top-level key: {name!r}", code="input_validation_failed")
    if name in PROTECTED_FIELDS or name.endswith("_certainty"):
        raise ACEError(f"field {name} is protected and cannot be completed here", code="input_validation_failed")
    return name


def _safe_target(target_ref: Any) -> Path:
    if not isinstance(target_ref, str) or not target_ref.strip():
        raise ACEError("target_ref must name one CanonRec record", code="input_validation_failed")
    rel = Path(target_ref.strip())
    inside = FIELD_TARGET_ROOT in rel.parents
    if rel.is_absolute() or ".." in rel.parts or rel.suffix != ".json" or not inside:
        raise ACEError("target_ref must be a JSON record under canon/L2/entities", code="input_validation_failed")
    return rel


def _required_text(value: Any, message: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ACEError(message, code="input_validation_failed")
    return value.strip()


def _optional_text(value: Any, message: str) -> str | None:
    return None if value is None else _required_text(value, message)


def _updates(context: Mapping[str, Any]) -> dict[str, Any]:
    updates = context.get("updates")
    if not isinstance(updates, Mapping) or not updates:
        raise ACEError("field completion requires a non-empty updates object", code="input_validation_failed")
    return {_check_field_name(key): copy.deepcopy(value) for key, value in updates.items()}


def _field_certainties(context: Mapping[str, Any]) -> dict[str, str]:
    certainties = context.get("field_certainties") or {}
    valid = isinstance(certainties, Mapping) and all(isinstance(v, str) and v for v in certainties.values())
    if not valid:
        raise ACEError("field_certainties must map field names to certainty tags", code="input_validation_failed")
    return {_check_field_name(key): value for key, value in certainties.items()}


def _normalize_context(context: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(context, Mapping):
        raise ACEError("field completion context must be an object", code="input_validation_failed")
    normalized = {
        "target_ref": _safe_target(context.get("target_ref")).as_posix(),
        "updates": _updates(context),
        "remove_fields": [
            _check_field_name(item) for item in _require_strings(context.get("remove_fields"), "remove_fields")
        ],
        "resolve_undetermined": _require_strings(context.get("resolve_undetermined"), "resolve_undetermined"),
        "field_certainties": _field_certainties(context),
        "source_refs": _require_strings(context.get("source_refs"), "source_refs", allow_empty=False),
        "basis": _required_text(context.get("basis"), "field completion requires a basis statement"),
        "ruling_ref": _optional_text(context.get("ruling_ref"), "ruling_ref must be a non-empty string when supplied"),
    }
    if set(normalized["updates"]) & set(normalized["remove_fields"]):
        raise ACEError("a field cannot be both updated and removed", code="input_validation_failed")
    if not set(normalized["field_certainties"]) <= set(normalized["updates"]):
        raise ACEError("field_certainties may only name updated fields", code="input_validation_failed")
    return normalized


def _load_target(canonrec: Path, target_ref: str) -> tuple[Path, dict[str, Any]]:
    canon_root = canonrec.resolve()
    path = (canon_root / target_ref).resolve()
    if canon_root not in path.parents or not path.is_file():
        raise ACEError(f"field completion target does not exist in CanonRec: {target_ref}", code="target_unavailable")
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ACEError(f"field completion target is not readable JSON: {target_ref}", code="invalid_manifest") from exc
    if not isinstance(record, dict) or record.get("entity_kind") not in CANONICAL_L2_KINDS:
        raise ACEError(
            "field completion target is not a native CanonRec L2 entity record", code="input_validation_failed"
        )
    if record.get("certainty") != CANON_CERTAINTY:
        raise ACEError("field completion only revises committed CANON records", code="input_validation_failed")
    return path, record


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
    if not isinstance(question, str) or not question.strip():
        raise ACEError("question must not be empty", code="input_validation_failed")
    if mode not in {"plan_only", "commit_ready"}:
        raise ACEError("field completion supports plan_only and commit_ready", code="input_validation_failed")
    normalized = _normalize_context(context)
    path, record = _load_target(root / CANONREC_REL, normalized["target_ref"])
    entity_id = str(record.get("entity_id") or record.get("canonical_id") or path.stem)
    suffix = semantic_sha256({"question": question.strip(), "context": normalized, "baseline": file_sha256(path)})[:20]
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "ace_query_envelope",
        "query_id": f"ace.query.field.{suffix}",
        "created_at": utc_now(),
        "requester": {"kind": requester_kind, "requester_id": requester_id, "session_ref": session_ref},
        "question": question.strip(),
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
            "context": {**normalized, "target_baseline_sha256": file_sha256(path)},
        },
        "requested_outputs": [
            {
                "field_path": f"entity.fields.{name}",
                "required": True,
                "preferred_capability_refs": [FIELD_RESOLVER_CAPABILITY],
                "description": f"Completed or revised value for {name} on existing record {entity_id}.",
            }
            for name in sorted(normalized["updates"])
        ],
        "answer_contract": {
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
        },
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
            "budgets": {"max_tool_calls": 4, "max_new_entities": 0, "max_wall_seconds": 20, "max_output_bytes": 524288},
        },
        "response_policy": {
            "include_human_answer": True,
            "include_execution_plan": True,
            "include_field_provenance": True,
            "include_replay_command": True,
        },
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


def _conflicts_for(record: Mapping[str, Any], context: Mapping[str, Any], query_id: str) -> list[dict[str, Any]]:
    """Return canonical values that the requested updates would contradict."""
    if context.get("ruling_ref"):
        return []
    target_ref = context["target_ref"]
    conflicts: list[dict[str, Any]] = []
    for field, value in sorted(context["updates"].items()):
        clashes = []
        if _value_is_canonical(record, field) and record[field] != value:
            clashes.append(field)
        for other in DEFAULT_EQUIVALENT_CLAIM_PATHS.get(field, ()):
            existing = _dot_get_optional(record, other)
            if existing is not None and existing != value:
                clashes.append(other)
        if clashes:
            paths = sorted({field, *clashes})
            conflicts.append(
                {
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
            )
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


def _assert_references(updates: Mapping[str, Any], canonrec: Path) -> None:
    references = {field: value for field, value in updates.items() if field.endswith("_id") and isinstance(value, str)}
    if not references:
        return
    known = _entity_ids(canonrec)
    dangling = sorted(f"{field}={value}" for field, value in references.items() if value not in known)
    if dangling:
        raise ACEError(
            f"field completion references unknown CanonRec entities: {', '.join(dangling)}",
            code="input_validation_failed",
        )


def _candidate_record(record: Mapping[str, Any], context: Mapping[str, Any], query_id: str) -> dict[str, Any]:
    candidate = copy.deepcopy(dict(record))
    changes = []
    for field, value in sorted(context["updates"].items()):
        prior = record.get(field)
        if prior == value:
            raise ACEError(f"field {field} already holds the requested value", code="input_validation_failed")
        changes.append({"field": field, "prior_value": prior, "value": value})
        candidate[field] = copy.deepcopy(value)
        marker = _field_certainty_path(field)
        certainty = context["field_certainties"].get(field)
        if certainty is not None or marker in candidate:
            candidate[marker] = certainty or CANON_CERTAINTY
    for field in context["remove_fields"]:
        if field not in candidate:
            raise ACEError(f"remove_fields names absent field {field}", code="input_validation_failed")
        changes.append({"field": field, "prior_value": candidate.pop(field), "value": None, "removed": True})
    _resolve_undetermined(candidate, context["resolve_undetermined"])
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
        raise ACEError("resolve_undetermined names items the record does not list", code="input_validation_failed")
    candidate["undetermined"] = [item for item in current if item not in items]


def _plan_step(
    capability_id: str, repository_sha: str, *, status: str, consumes: list[str], produces: list[str]
) -> dict[str, Any]:
    return {
        "step_id": f"ace.step.field.{semantic_sha256({'capability': capability_id, 'produces': produces})[:12]}",
        "capability_id": capability_id,
        "status": status,
        "depends_on": [],
        "consumes": consumes,
        "produces": produces,
        "tool_run_id": None,
        "run_receipt_ref": None,
        "manifest_sha256": semantic_sha256({"capability": capability_id}),
        "repository_sha": repository_sha,
        "seed": None,
        "duration_ms": None,
        "output_sha256": None,
        "semantic_output_sha256": None,
        "artifact_output_sha256": None,
        "volatile_output_fields": [],
        "tool_native_statuses": {},
        "side_effects_observed": [],
    }


def _answer(query: Mapping[str, Any], candidate: Mapping[str, Any] | None, status: str) -> dict[str, Any]:
    context = query["subject"]["context"]
    target = context["target_ref"]
    summary = {
        "TRUE_CONFLICT": f"ACE refused to overwrite committed canon on {target}; a ruling is required.",
        "EXECUTION_BLOCKED": (
            f"ACE prepared a validator-clean field revision for {target} pending authorized publication."
        ),
    }[status]
    return {
        "summary": summary,
        "fields": [
            {
                "field_path": f"entity.fields.{field}",
                "value": (candidate or {}).get(field) if candidate is not None else None,
                "origin": "specialist_tool_output",
                "producer_refs": [FIELD_RESOLVER_CAPABILITY],
                "source_refs": list(context["source_refs"]),
                "run_receipt_refs": ["validation/entity_validation.json"] if candidate is not None else [],
                "constraint_refs": [FIELD_COMPLETION_POLICY_REF],
                "canon_target_ref": f"CanonRec:{target}",
            }
            for field in sorted(context["updates"])
        ],
        "no_prior_record": False,
        "supersedes_determination_refs": [],
    }


def _base_receipt(query: Mapping[str, Any], status: str, answer: Mapping[str, Any]) -> dict[str, Any]:
    baselines = [
        {"repository": item["repository"], "commit_sha": item["commit_sha"], "authority_role": item["authority_role"]}
        for item in query["baselines"]
    ]
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "ace_determination_receipt",
        "determination_id": "ace.determination.field."
        + semantic_sha256({"query": query["query_id"], "status": status})[:20],
        "query_id": query["query_id"],
        "created_at": utc_now(),
        "engine": {
            "engine_id": "aurora_ace",
            "engine_version": ENGINE_VERSION,
            "contract_ref": CONTRACT_REF,
            "execution_mode": "commit_ready",
        },
        "status": status,
        "simulation_mode": "not_applicable",
        "baselines": baselines,
        "subject_refs": [str(query["subject"]["subject_ref"])],
        "projections": [],
        "transactions": [],
        "answer": dict(answer),
        "conflicts": [],
        "blockers": [],
    }


def _heads(query: Mapping[str, Any]) -> tuple[str, str]:
    heads = {item["repository"]: item["commit_sha"] for item in query["baselines"]}
    return heads["root"], heads["CanonRec"]


def _conflict_receipt(
    query: Mapping[str, Any], conflicts: list[dict[str, Any]], artifacts: list[str]
) -> dict[str, Any]:
    receipt = _base_receipt(query, "TRUE_CONFLICT", _answer(query, None, "TRUE_CONFLICT"))
    root_sha, _ = _heads(query)
    step = _plan_step(
        FIELD_RESOLVER_CAPABILITY,
        root_sha,
        status="succeeded",
        consumes=["query_envelope.json"],
        produces=["receipts/conflict.json"],
    )
    receipt.update(
        {
            "answer_contract": {
                "compiler_version": query["answer_contract"]["compiler_version"],
                "overall_status": "complete",
                "coverage": [
                    {
                        "requirement_id": "ace.semantic.field.sourced_revision",
                        "status": "satisfied",
                        "field_refs": [field["field_path"] for field in receipt["answer"]["fields"]],
                        "producer_refs": [FIELD_RESOLVER_CAPABILITY],
                        "reason": "ACE determined that the requested revision contradicts committed canon.",
                    }
                ],
            },
            "plan": {
                "plan_id": f"ace.plan.field.{semantic_sha256(query['query_id'])[:16]}",
                "selection_basis": ["specialist_first", "fail_closed_on_committed_canon"],
                "rejected_capability_refs": [],
                "steps": [step],
            },
            "validation": {
                "overall_status": "pass",
                "gates": [
                    {
                        "gate_id": "field_completion_canon_conflict",
                        "status": "pass",
                        "validator_ref": "tools/ace/field_completion.py",
                        "receipt_refs": ["receipts/conflict.json"],
                        "finding_codes": ["mutually_exclusive_committed_claims"],
                        "summary": "Committed canonical values were preserved.",
                    }
                ],
            },
            "projections": [_projection(query, conflicts, "receipts/conflict.json")],
            "conflicts": conflicts,
            "materialization": {
                "status": "not_required",
                "target_repository": None,
                "target_paths": [],
                "commit_sha": None,
                "gate_policy_ref": None,
                "commit_ready_packet_ref": None,
            },
        }
    )
    receipt["integrity"] = _integrity(query, receipt, artifacts)
    receipt["replay"] = _replay(["query_envelope.json"])
    return receipt


def _ready_receipt(query: Mapping[str, Any], candidate: Mapping[str, Any], artifacts: list[str]) -> dict[str, Any]:
    receipt = _base_receipt(query, "EXECUTION_BLOCKED", _answer(query, candidate, "EXECUTION_BLOCKED"))
    root_sha, canon_sha = _heads(query)
    target = query["subject"]["context"]["target_ref"]
    projection_hash = semantic_sha256(candidate)
    resolver = _plan_step(
        FIELD_RESOLVER_CAPABILITY,
        root_sha,
        status="succeeded",
        consumes=["query_envelope.json"],
        produces=["candidate_record.json"],
    )
    resolver.update(
        {
            "tool_run_id": f"ace-run-field-{projection_hash[:12]}",
            "run_receipt_ref": "validation/entity_validation.json",
            "output_sha256": projection_hash,
            "semantic_output_sha256": projection_hash,
            "artifact_output_sha256": projection_hash,
        }
    )
    materializer = _plan_step(
        FIELD_MATERIALIZER_CAPABILITY,
        canon_sha,
        status="blocked",
        consumes=["candidate_record.json"],
        produces=[target],
    )
    materializer["depends_on"] = [resolver["step_id"]]
    receipt.update(
        {
            "answer_contract": {
                "compiler_version": query["answer_contract"]["compiler_version"],
                "overall_status": "complete",
                "coverage": [
                    {
                        "requirement_id": "ace.semantic.field.sourced_revision",
                        "status": "satisfied",
                        "field_refs": [field["field_path"] for field in receipt["answer"]["fields"]],
                        "producer_refs": [FIELD_RESOLVER_CAPABILITY],
                        "reason": "The revised record passed the Aurora Canon Reconciler validator.",
                    }
                ],
            },
            "projections": [_projection(query, candidate, "validation/entity_validation.json")],
            "plan": {
                "plan_id": f"ace.plan.field.{semantic_sha256(query['query_id'])[:16]}",
                "selection_basis": [
                    "specialist_first",
                    "sourced_values",
                    "canon_reconciler_validation",
                    "compare_and_swap_revision",
                ],
                "rejected_capability_refs": [],
                "steps": [resolver, materializer],
            },
            "validation": {
                "overall_status": "pass",
                "gates": [
                    {
                        "gate_id": "field_completion_canon_reconciler",
                        "status": "pass",
                        "validator_ref": VALIDATOR_REL.as_posix(),
                        "receipt_refs": ["validation/entity_validation.json"],
                        "finding_codes": [],
                        "summary": "Revised record accepted by the Aurora Canon Reconciler L2 entity validator.",
                    }
                ],
            },
            "blockers": [
                {
                    "blocker_id": f"ace.blocker.field.materialization.{semantic_sha256(target)[:12]}",
                    "kind": "materialization_authority_missing",
                    "capability_ref": FIELD_MATERIALIZER_CAPABILITY,
                    "reason": "The field revision is complete but has not crossed the CanonRec persistence gate.",
                    "recovery_action": "Publish through an authorized ACE field-revision transaction.",
                }
            ],
            "materialization": {
                "status": "commit_ready",
                "target_repository": "CanonRec",
                "target_paths": [target],
                "commit_sha": None,
                "gate_policy_ref": FIELD_MATERIALIZATION_POLICY_REF,
                "commit_ready_packet_ref": "candidate_record.json",
            },
        }
    )
    receipt["integrity"] = _integrity(query, receipt, artifacts)
    receipt["replay"] = _replay(["query_envelope.json", "candidate_record.json", "validation/entity_validation.json"])
    return receipt


def _projection(query: Mapping[str, Any], output: Any, receipt_ref: str) -> dict[str, Any]:
    _, canon_sha = _heads(query)
    digest = semantic_sha256(output)
    return {
        "projection_id": f"ace.projection.field.{digest[:16]}",
        "projection_type": "tool_input",
        "source_repository": "CanonRec",
        "source_commit_sha": canon_sha,
        "source_semantic_sha256": str(query["subject"]["context"]["target_baseline_sha256"]),
        "transform_id": "ace.field_completion.existing_record",
        "transform_version": FIELD_COMPLETION_VERSION,
        "projection_sha256": digest,
        "source_member_count": 1,
        "projected_member_count": 1,
        "collapsed_row_count": 0,
        "unresolved_relation_count": 0,
        "membership_receipt_ref": receipt_ref,
    }


def _integrity(query: Mapping[str, Any], receipt: Mapping[str, Any], artifacts: list[str]) -> dict[str, Any]:
    answer = receipt["answer"]
    return {
        "query_sha256": semantic_sha256(query),
        "capability_manifest_sha256s": [step["manifest_sha256"] for step in receipt["plan"]["steps"]],
        "answer_sha256": semantic_sha256(answer),
        "semantic_answer_sha256": semantic_sha256(strip_volatile_fields(answer)),
        "artifact_sha256s": artifacts,
        "semantic_digest_policy_ref": "ace.policy.semantic-digest.exclude-volatile-v1",
        "prior_determination_digest": None,
    }


def _replay(refs: list[str]) -> dict[str, Any]:
    return {
        "replayable": True,
        "deterministic": True,
        "replay_command": (
            "python3 tools/aurora_ace_field.py resolve --query query_envelope.json --output-name <new-output-name>"
        ),
        "required_artifact_refs": refs,
        "non_replayable_reasons": [],
    }


def _assert_receipt_schema(receipt: Mapping[str, Any], root: Path) -> None:
    report = validate_json_payload(receipt, root / DETERMINATION_SCHEMA_REL, root)
    if not report.get("ok"):
        raise ACEError(
            "field completion determination failed schema validation: " + json.dumps(report.get("errors", [])[:3]),
            code="output_validation_failed",
        )


def resolve_field_completion_query(query: Mapping[str, Any], output_dir: Path, *, root: Path = ROOT) -> dict[str, Any]:
    """Resolve one field completion query into a commit-ready packet or a TRUE_CONFLICT."""
    output = output_dir.expanduser().resolve()
    if output.exists():
        raise ACEError(f"output directory already exists: {output}", code="target_unavailable")
    context = _normalize_context(query.get("subject", {}).get("context", {}))
    canonrec = root / CANONREC_REL
    path, record = _load_target(canonrec, context["target_ref"])
    if file_sha256(path) != query["subject"]["context"].get("target_baseline_sha256"):
        raise ACEError("field completion target changed since compile; recompile", code="registry_baseline_advanced")
    conflicts = _conflicts_for(record, context, str(query["query_id"]))
    output.parent.mkdir(parents=True, exist_ok=True)
    transaction_root = Path(tempfile.mkdtemp(prefix=".ace-field-", dir=output.parent))
    try:
        write_json(transaction_root / "query_envelope.json", query)
        artifacts = [file_sha256(transaction_root / "query_envelope.json")]
        if conflicts:
            write_json(transaction_root / "receipts/conflict.json", conflicts[0])
            receipt = _conflict_receipt(query, conflicts, artifacts)
        else:
            _assert_references(context["updates"], canonrec)
            candidate = _candidate_record(record, context, str(query["query_id"]))
            report = _validator_report(candidate, str(record["entity_kind"]), root=root)
            write_json(transaction_root / "candidate_record.json", candidate)
            write_json(transaction_root / "validation/entity_validation.json", report)
            artifacts += [
                file_sha256(transaction_root / name)
                for name in ("candidate_record.json", "validation/entity_validation.json")
            ]
            receipt = _ready_receipt(query, candidate, artifacts)
        _assert_receipt_schema(receipt, root)
        write_json(transaction_root / "determination_receipt.json", receipt)
        os.replace(transaction_root, output)
        return receipt
    except Exception:
        shutil.rmtree(transaction_root, ignore_errors=True)
        raise


def _final_receipt(
    original: Mapping[str, Any],
    *,
    commit_sha: str,
    target_hash: str,
    authority_mode: str,
    authority_ref: str,
    elapsed_ms: float,
) -> dict[str, Any]:
    final = copy.deepcopy(dict(original))
    prior_id = str(original["determination_id"])
    target = str(original["materialization"]["target_paths"][0])
    baseline_hash = str(original["projections"][0]["source_semantic_sha256"])
    final.update(
        {
            "determination_id": f"{prior_id}.materialized.{commit_sha[:12]}",
            "created_at": utc_now(),
            "status": "CANON_REVISION",
            "blockers": [],
        }
    )
    final["engine"]["execution_mode"] = authority_mode
    final["answer"]["supersedes_determination_refs"] = [prior_id]
    final["materialization"].update(
        {
            "status": "committed",
            "commit_sha": commit_sha,
            "gate_policy_ref": f"{FIELD_MATERIALIZATION_POLICY_REF}; authority_ref={authority_ref}",
        }
    )
    effects = ["wrote_canonical_target", "created_git_commit"]
    final["transactions"] = [
        {
            "transaction_id": f"ace.transaction.materialization.{commit_sha[:16]}",
            "kind": "materialization",
            "scope": f"CanonRec:{target}",
            "baseline_sha256": baseline_hash,
            "result_sha256": target_hash,
            "concurrency_policy": "optimistic_compare_and_swap",
            "revalidation_status": "pass",
            "side_effects": effects,
            "receipt_ref": f"CanonRec:{target}@{commit_sha}",
        }
    ]
    step = next(item for item in final["plan"]["steps"] if item["capability_id"] == FIELD_MATERIALIZER_CAPABILITY)
    step.update(
        {
            "status": "succeeded",
            "tool_run_id": f"ace-run-field-materialization-{commit_sha[:12]}",
            "run_receipt_ref": f"CanonRec:{target}@{commit_sha}",
            "duration_ms": elapsed_ms,
            "output_sha256": target_hash,
            "semantic_output_sha256": target_hash,
            "artifact_output_sha256": target_hash,
            "side_effects_observed": effects,
        }
    )
    final["integrity"]["prior_determination_digest"] = semantic_sha256(original)
    final["integrity"]["artifact_sha256s"] = sorted({*final["integrity"]["artifact_sha256s"], target_hash})
    final["replay"] = {
        "replayable": False,
        "deterministic": True,
        "replay_command": None,
        "required_artifact_refs": ["determination_receipt.json", "candidate_record.json"],
        "non_replayable_reasons": [
            "Git publication metadata is non-semantic; replay the prior deterministic candidate instead."
        ],
    }
    return final


def _published_record(packet: Path, receipt: Mapping[str, Any], authority_ref: str) -> dict[str, Any]:
    candidate = json.loads((packet / "candidate_record.json").read_text(encoding="utf-8"))
    if not isinstance(candidate, dict) or not candidate.get(REVISION_LOG_FIELD):
        raise ACEError("field revision candidate is malformed", code="input_validation_failed")
    entry = candidate[REVISION_LOG_FIELD][-1]
    if entry.get("query_id") != receipt["query_id"]:
        raise ACEError("field revision candidate does not belong to this determination", code="input_validation_failed")
    entry["source_determination_id"] = receipt["determination_id"]
    entry["materialization_authority_ref"] = authority_ref
    candidate["updated_at"] = utc_now()[:10]
    return candidate


def _materialization_preflight(
    packet: Path, repo: Path, authority_mode: str, authority_ref: str, root: Path
) -> tuple[dict[str, Any], str, str, Path, dict[str, Any]]:
    """Check authority, packet, branch, baseline and target before any write."""
    if authority_mode not in AUTHORITY_MODES:
        raise ACEError(
            f"authority_mode must be one of {sorted(AUTHORITY_MODES)}", code="materialization_authority_missing"
        )
    _required_text(authority_ref, "field revision requires authority_ref")
    if not (packet / "determination_receipt.json").is_file() or not (packet / "candidate_record.json").is_file():
        raise ACEError("field revision packet is incomplete", code="target_unavailable")
    receipt = _validate_receipt(packet / "determination_receipt.json", root=root)
    _assert_commit_ready(receipt)
    _, baseline_head = _assert_clean_feature_branch(repo)
    if baseline_head != _canonrec_baseline(receipt):
        raise ACEError("CanonRec baseline advanced; recompile before publication", code="registry_baseline_advanced")
    paths = receipt["materialization"]["target_paths"]
    if receipt["materialization"]["target_repository"] != SUPPORTED_TARGET_REPOSITORY or len(paths) != 1:
        raise ACEError("field revision packet must target exactly one CanonRec path", code="target_unavailable")
    target_rel = _safe_target(paths[0]).as_posix()
    target, record = _load_target(repo, target_rel)
    if file_sha256(target) != receipt["projections"][0]["source_semantic_sha256"]:
        raise ACEError("field revision target changed since determination; recompile", code="transaction_conflict")
    return receipt, baseline_head, target_rel, target, record


def materialize_field_revision_packet(
    packet_dir: Path,
    target_repo: Path,
    *,
    authority_mode: str,
    authority_ref: str,
    ledger_dir: Path | None = None,
    root: Path = ROOT,
    commit_message: str | None = None,
) -> dict[str, Any]:
    """Publish one commit-ready field revision as a compare-and-swap CanonRec commit."""
    packet = packet_dir.expanduser().resolve()
    repo = target_repo.expanduser().resolve()
    receipt, baseline_head, target_rel, target, record = _materialization_preflight(
        packet, repo, authority_mode, authority_ref, root
    )
    published = _published_record(packet, receipt, authority_ref)
    _validator_report(published, str(record["entity_kind"]), root=root)
    old_bytes = target.read_bytes()
    append_determination(receipt, ledger_dir, root=root)
    started = time.perf_counter()
    sidecar = packet / "determination_receipt.materialized.json"
    try:
        _write_json_atomic(target, published)
        _git(repo, "add", "--", target_rel)
        staged = _git(repo, "diff", "--cached", "--name-only").splitlines()
        if staged != [target_rel]:
            raise ACEError(
                f"field revision expected exactly one staged target, observed {staged}", code="runtime_failure"
            )
        message = commit_message or f"feat(canon): ACE field revision on {record.get('entity_id', target.stem)}"
        _git(
            repo,
            "-c",
            "user.name=Aurora ACE Materializer",
            "-c",
            "user.email=ace@aurora.local",
            "commit",
            "-m",
            message,
        )
        commit_sha = _git(repo, "rev-parse", "HEAD")
        final = _final_receipt(
            receipt,
            commit_sha=commit_sha,
            target_hash=file_sha256(target),
            authority_mode=authority_mode,
            authority_ref=authority_ref,
            elapsed_ms=round((time.perf_counter() - started) * 1000, 3),
        )
        _assert_receipt_schema(final, root)
        _write_json_atomic(sidecar, final)
        append_determination(final, ledger_dir, root=root)
        return final
    except Exception:
        try:
            _git(repo, "reset", "--hard", baseline_head)
            if target.read_bytes() != old_bytes:
                target.write_bytes(old_bytes)
        finally:
            sidecar.unlink(missing_ok=True)
        raise


def field_revision_preview(
    output_name: str,
    authority_ref: str,
    *,
    root: Path = ROOT,
    runtime_root: Path | None = None,
    target_repo: Path | None = None,
) -> dict[str, Any]:
    """Return the state-bound publication preview and authorization token for a field revision."""
    from .mcp_adapter import _materialization_preview

    preview, packet, _ = _materialization_preview(
        output_name, authority_ref, root=root, runtime_root=runtime_root, target_repo=target_repo
    )
    if not (packet / "candidate_record.json").is_file():
        raise ACEError("field revision publication requires candidate_record.json", code="target_unavailable")
    result = dict(preview)
    result["record_type"] = "ace_field_revision_materialization_preview"
    result["entity_surface"] = "existing_canonrec_l2_record"
    return result


def field_revision_commit(
    output_name: str,
    authority_ref: str,
    authorization_token: str,
    side_effects_acknowledged: bool,
    commit_message: str | None = None,
    *,
    root: Path = ROOT,
    runtime_root: Path | None = None,
    target_repo: Path | None = None,
) -> dict[str, Any]:
    """Publish a previewed field revision once the caller presents the matching token."""
    import hmac

    from .mcp_adapter import MCP_MATERIALIZATION_AUTHORITY_MODE, _materialization_preview

    if side_effects_acknowledged is not True:
        raise ACEError(
            "field revision publication requires explicit side-effect acknowledgement",
            code="materialization_authority_missing",
        )
    preview, packet, repo = _materialization_preview(
        output_name, authority_ref, root=root, runtime_root=runtime_root, target_repo=target_repo
    )
    if not hmac.compare_digest(str(authorization_token), preview["authorization_token"]):
        raise ACEError(
            "field revision authorization token no longer matches current state",
            code="materialization_authority_missing",
        )
    return materialize_field_revision_packet(
        packet,
        repo,
        authority_mode=MCP_MATERIALIZATION_AUTHORITY_MODE,
        authority_ref=preview["authority_ref"],
        root=root,
        commit_message=commit_message,
    )
