"""Determination receipts for ACE existing-record field completion (issue #144)."""

# Builders only: no file or repository access. ``field_completion_runtime``
# writes the packets and calls these to describe them.

from __future__ import annotations

import copy
from typing import Any, Mapping

from .core import CONTRACT_REF, ENGINE_VERSION, SCHEMA_VERSION, semantic_sha256, strip_volatile_fields, utc_now
from .field_completion import (
    FIELD_COMPLETION_POLICY_REF,
    FIELD_COMPLETION_VERSION,
    FIELD_MATERIALIZATION_POLICY_REF,
    FIELD_MATERIALIZER_CAPABILITY,
    FIELD_RESOLVER_CAPABILITY,
)
from .generic_entity import VALIDATOR_REL

REQUIREMENT_ID = "ace.semantic.field.sourced_revision"
VALIDATION_REF = "validation/entity_validation.json"
CONFLICT_REF = "receipts/conflict.json"
CANDIDATE_REF = "candidate_record.json"
QUERY_REF = "query_envelope.json"
PUBLISH_EFFECTS = ["wrote_canonical_target", "created_git_commit"]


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


def _answer_field(context: Mapping[str, Any], field: str, candidate: Mapping[str, Any] | None) -> dict[str, Any]:
    return {
        "field_path": f"entity.fields.{field}",
        "value": None if candidate is None else candidate.get(field),
        "origin": "specialist_tool_output",
        "producer_refs": [FIELD_RESOLVER_CAPABILITY],
        "source_refs": list(context["source_refs"]),
        "run_receipt_refs": [] if candidate is None else [VALIDATION_REF],
        "constraint_refs": [FIELD_COMPLETION_POLICY_REF],
        "canon_target_ref": f"CanonRec:{context['target_ref']}",
    }


def _answer(query: Mapping[str, Any], candidate: Mapping[str, Any] | None) -> dict[str, Any]:
    context = query["subject"]["context"]
    target = context["target_ref"]
    if candidate is None:
        summary = f"ACE refused to overwrite committed canon on {target}; a ruling is required."
    else:
        summary = f"ACE prepared a validator-clean field revision for {target} pending authorized publication."
    return {
        "summary": summary,
        "fields": [_answer_field(context, field, candidate) for field in sorted(context["updates"])],
        "no_prior_record": False,
        "supersedes_determination_refs": [],
    }


def _heads(query: Mapping[str, Any]) -> tuple[str, str]:
    heads = {item["repository"]: item["commit_sha"] for item in query["baselines"]}
    return heads["root"], heads["CanonRec"]


def _base_receipt(query: Mapping[str, Any], status: str, candidate: Mapping[str, Any] | None) -> dict[str, Any]:
    answer = _answer(query, candidate)
    keys = ("repository", "commit_sha", "authority_role")
    digest = semantic_sha256({"query": query["query_id"], "status": status})[:20]
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "ace_determination_receipt",
        "determination_id": f"ace.determination.field.{digest}",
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
        "baselines": [{key: item[key] for key in keys} for item in query["baselines"]],
        "subject_refs": [str(query["subject"]["subject_ref"])],
        "transactions": [],
        "answer": answer,
        "answer_contract": {
            "compiler_version": query["answer_contract"]["compiler_version"],
            "overall_status": "complete",
            "coverage": [],
        },
        "conflicts": [],
        "blockers": [],
    }


def _coverage(receipt: Mapping[str, Any], reason: str) -> list[dict[str, Any]]:
    return [
        {
            "requirement_id": REQUIREMENT_ID,
            "status": "satisfied",
            "field_refs": [field["field_path"] for field in receipt["answer"]["fields"]],
            "producer_refs": [FIELD_RESOLVER_CAPABILITY],
            "reason": reason,
        }
    ]


def _plan(query: Mapping[str, Any], basis: list[str], steps: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "plan_id": f"ace.plan.field.{semantic_sha256(query['query_id'])[:16]}",
        "selection_basis": ["specialist_first", *basis],
        "rejected_capability_refs": [],
        "steps": steps,
    }


def _gate(gate_id: str, validator_ref: str, receipt_ref: str, codes: list[str], summary: str) -> dict[str, Any]:
    gate = {
        "gate_id": gate_id,
        "status": "pass",
        "validator_ref": validator_ref,
        "receipt_refs": [receipt_ref],
        "finding_codes": codes,
        "summary": summary,
    }
    return {"overall_status": "pass", "gates": [gate]}


def _materialization(status: str, target: str | None) -> dict[str, Any]:
    ready = target is not None
    return {
        "status": status,
        "target_repository": "CanonRec" if ready else None,
        "target_paths": [target] if ready else [],
        "commit_sha": None,
        "gate_policy_ref": FIELD_MATERIALIZATION_POLICY_REF if ready else None,
        "commit_ready_packet_ref": CANDIDATE_REF if ready else None,
    }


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


def _finish(query: Mapping[str, Any], receipt: dict[str, Any], artifacts: list[str], refs: list[str]) -> dict:
    answer = receipt["answer"]
    receipt["integrity"] = {
        "query_sha256": semantic_sha256(query),
        "capability_manifest_sha256s": [step["manifest_sha256"] for step in receipt["plan"]["steps"]],
        "answer_sha256": semantic_sha256(answer),
        "semantic_answer_sha256": semantic_sha256(strip_volatile_fields(answer)),
        "artifact_sha256s": artifacts,
        "semantic_digest_policy_ref": "ace.policy.semantic-digest.exclude-volatile-v1",
        "prior_determination_digest": None,
    }
    receipt["replay"] = {
        "replayable": True,
        "deterministic": True,
        "replay_command": (
            "python3 tools/aurora_ace_field.py resolve --query query_envelope.json --output-name <new-output-name>"
        ),
        "required_artifact_refs": refs,
        "non_replayable_reasons": [],
    }
    return receipt


def conflict_receipt(query: Mapping[str, Any], conflicts: list[dict[str, Any]], artifacts: list[str]) -> dict:
    """Describe a refused revision that would contradict committed canon."""
    receipt = _base_receipt(query, "TRUE_CONFLICT", None)
    root_sha, _ = _heads(query)
    step = _plan_step(
        FIELD_RESOLVER_CAPABILITY, root_sha, status="succeeded", consumes=[QUERY_REF], produces=[CONFLICT_REF]
    )
    receipt["answer_contract"]["coverage"] = _coverage(receipt, "The requested revision contradicts committed canon.")
    receipt["plan"] = _plan(query, ["fail_closed_on_committed_canon"], [step])
    receipt["validation"] = _gate(
        "field_completion_canon_conflict",
        "tools/ace/field_completion.py",
        CONFLICT_REF,
        ["mutually_exclusive_committed_claims"],
        "Committed canonical values were preserved.",
    )
    receipt["projections"] = [_projection(query, conflicts, CONFLICT_REF)]
    receipt["conflicts"] = conflicts
    receipt["materialization"] = _materialization("not_required", None)
    return _finish(query, receipt, artifacts, [QUERY_REF])


def _ready_steps(query: Mapping[str, Any], candidate: Mapping[str, Any]) -> list[dict[str, Any]]:
    root_sha, canon_sha = _heads(query)
    digest = semantic_sha256(candidate)
    resolver = _plan_step(
        FIELD_RESOLVER_CAPABILITY, root_sha, status="succeeded", consumes=[QUERY_REF], produces=[CANDIDATE_REF]
    )
    resolver.update(
        {
            "tool_run_id": f"ace-run-field-{digest[:12]}",
            "run_receipt_ref": VALIDATION_REF,
            "output_sha256": digest,
            "semantic_output_sha256": digest,
            "artifact_output_sha256": digest,
        }
    )
    target = query["subject"]["context"]["target_ref"]
    materializer = _plan_step(
        FIELD_MATERIALIZER_CAPABILITY, canon_sha, status="blocked", consumes=[CANDIDATE_REF], produces=[target]
    )
    materializer["depends_on"] = [resolver["step_id"]]
    return [resolver, materializer]


def ready_receipt(query: Mapping[str, Any], candidate: Mapping[str, Any], artifacts: list[str]) -> dict:
    """Describe a validator-clean revision waiting for authorized publication."""
    receipt = _base_receipt(query, "EXECUTION_BLOCKED", candidate)
    target = query["subject"]["context"]["target_ref"]
    receipt["answer_contract"]["coverage"] = _coverage(receipt, "The revised record passed the Canon Reconciler.")
    receipt["projections"] = [_projection(query, candidate, VALIDATION_REF)]
    basis = ["sourced_values", "canon_reconciler_validation", "compare_and_swap_revision"]
    receipt["plan"] = _plan(query, basis, _ready_steps(query, candidate))
    receipt["validation"] = _gate(
        "field_completion_canon_reconciler",
        VALIDATOR_REL.as_posix(),
        VALIDATION_REF,
        [],
        "Revised record accepted by the Aurora Canon Reconciler L2 entity validator.",
    )
    receipt["blockers"] = [
        {
            "blocker_id": f"ace.blocker.field.materialization.{semantic_sha256(target)[:12]}",
            "kind": "materialization_authority_missing",
            "capability_ref": FIELD_MATERIALIZER_CAPABILITY,
            "reason": "The field revision is complete but has not crossed the CanonRec persistence gate.",
            "recovery_action": "Publish through an authorized ACE field-revision transaction.",
        }
    ]
    receipt["materialization"] = _materialization("commit_ready", target)
    return _finish(query, receipt, artifacts, [QUERY_REF, CANDIDATE_REF, VALIDATION_REF])


def _publish_transaction(target: str, commit_sha: str, baseline_hash: str, target_hash: str) -> dict[str, Any]:
    return {
        "transaction_id": f"ace.transaction.materialization.{commit_sha[:16]}",
        "kind": "materialization",
        "scope": f"CanonRec:{target}",
        "baseline_sha256": baseline_hash,
        "result_sha256": target_hash,
        "concurrency_policy": "optimistic_compare_and_swap",
        "revalidation_status": "pass",
        "side_effects": list(PUBLISH_EFFECTS),
        "receipt_ref": f"CanonRec:{target}@{commit_sha}",
    }


def _mark_published(step: dict[str, Any], target: str, commit_sha: str, target_hash: str, elapsed_ms: float) -> None:
    step.update(
        {
            "status": "succeeded",
            "tool_run_id": f"ace-run-field-materialization-{commit_sha[:12]}",
            "run_receipt_ref": f"CanonRec:{target}@{commit_sha}",
            "duration_ms": elapsed_ms,
            "output_sha256": target_hash,
            "semantic_output_sha256": target_hash,
            "artifact_output_sha256": target_hash,
            "side_effects_observed": list(PUBLISH_EFFECTS),
        }
    )


def final_receipt(original: Mapping[str, Any], publication: Mapping[str, Any]) -> dict[str, Any]:
    """Return the CANON_REVISION determination for a published revision."""
    # ``publication`` carries commit_sha, target_hash, authority_mode, authority_ref and elapsed_ms.
    final = copy.deepcopy(dict(original))
    prior_id = str(original["determination_id"])
    target = str(original["materialization"]["target_paths"][0])
    commit_sha, target_hash = str(publication["commit_sha"]), str(publication["target_hash"])
    final.update({"determination_id": f"{prior_id}.materialized.{commit_sha[:12]}", "created_at": utc_now()})
    final.update({"status": "CANON_REVISION", "blockers": []})
    final["engine"]["execution_mode"] = publication["authority_mode"]
    final["answer"]["supersedes_determination_refs"] = [prior_id]
    gate_ref = f"{FIELD_MATERIALIZATION_POLICY_REF}; authority_ref={publication['authority_ref']}"
    final["materialization"].update({"status": "committed", "commit_sha": commit_sha, "gate_policy_ref": gate_ref})
    baseline_hash = str(original["projections"][0]["source_semantic_sha256"])
    final["transactions"] = [_publish_transaction(target, commit_sha, baseline_hash, target_hash)]
    step = next(item for item in final["plan"]["steps"] if item["capability_id"] == FIELD_MATERIALIZER_CAPABILITY)
    _mark_published(step, target, commit_sha, target_hash, float(publication["elapsed_ms"]))
    final["integrity"]["prior_determination_digest"] = semantic_sha256(original)
    final["integrity"]["artifact_sha256s"] = sorted({*final["integrity"]["artifact_sha256s"], target_hash})
    final["replay"] = {
        "replayable": False,
        "deterministic": True,
        "replay_command": None,
        "required_artifact_refs": ["determination_receipt.json", CANDIDATE_REF],
        "non_replayable_reasons": [
            "Git publication metadata is non-semantic; replay the prior deterministic candidate."
        ],
    }
    return final
