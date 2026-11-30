"""Resolve and publish ACE existing-record field revisions (issue #144)."""

# Resolution writes an atomic packet (query, candidate, validation, receipt).
# Publication is a compare-and-swap single-file CanonRec commit that ends in a
# ``CANON_REVISION`` determination, behind the same two-phase token gate as
# generic entities.

from __future__ import annotations

import hmac
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Mapping

from .core import ACEError, CANONREC_REL, ROOT, file_sha256, utc_now, write_json
from .field_completion import (
    REVISION_LOG_FIELD,
    assert_references,
    candidate_record,
    conflicts_for,
    load_target,
    normalize_context,
    required_text,
    safe_target,
)
from .field_completion_receipts import conflict_receipt, final_receipt, ready_receipt
from .generic_entity import _validator_report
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

DETERMINATION_SCHEMA_REL = Path("catalog/schemas/aurora_ace_determination_receipt.schema.json")
_AUTHORITY = "materialization_authority_missing"


def _assert_receipt_schema(receipt: Mapping[str, Any], root: Path) -> None:
    report = validate_json_payload(receipt, root / DETERMINATION_SCHEMA_REL, root)
    if not report.get("ok"):
        errors = json.dumps(report.get("errors", [])[:3])
        raise ACEError(
            f"field completion determination failed schema validation: {errors}", code="output_validation_failed"
        )


def _write_packet(
    staging: Path, query: Mapping[str, Any], record: Mapping[str, Any], context: Mapping[str, Any], root: Path
) -> dict[str, Any]:
    write_json(staging / "query_envelope.json", query)
    artifacts = [file_sha256(staging / "query_envelope.json")]
    conflicts = conflicts_for(record, context, str(query["query_id"]))
    if conflicts:
        write_json(staging / "receipts/conflict.json", conflicts[0])
        return conflict_receipt(query, conflicts, artifacts)
    assert_references(context["updates"], root / CANONREC_REL)
    candidate = candidate_record(record, context, str(query["query_id"]))
    write_json(staging / "candidate_record.json", candidate)
    write_json(
        staging / "validation/entity_validation.json",
        _validator_report(candidate, str(record["entity_kind"]), root=root),
    )
    artifacts += [
        file_sha256(staging / name) for name in ("candidate_record.json", "validation/entity_validation.json")
    ]
    return ready_receipt(query, candidate, artifacts)


def resolve_field_completion_query(query: Mapping[str, Any], output_dir: Path, *, root: Path = ROOT) -> dict[str, Any]:
    """Resolve one field completion query into a commit-ready packet or a TRUE_CONFLICT."""
    output = output_dir.expanduser().resolve()
    if output.exists():
        raise ACEError(f"output directory already exists: {output}", code="target_unavailable")
    context = normalize_context(query.get("subject", {}).get("context", {}))
    path, record = load_target(root / CANONREC_REL, context["target_ref"])
    if file_sha256(path) != query["subject"]["context"].get("target_baseline_sha256"):
        raise ACEError("field completion target changed since compile; recompile", code="registry_baseline_advanced")
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".ace-field-", dir=output.parent))
    try:
        receipt = _write_packet(staging, query, record, context, root)
        _assert_receipt_schema(receipt, root)
        write_json(staging / "determination_receipt.json", receipt)
        os.replace(staging, output)
        return receipt
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        raise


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


def _packet_receipt(packet: Path, authority_mode: str, authority_ref: str, root: Path) -> dict[str, Any]:
    if authority_mode not in AUTHORITY_MODES:
        raise ACEError(f"authority_mode must be one of {sorted(AUTHORITY_MODES)}", code=_AUTHORITY)
    required_text(authority_ref, "field revision requires authority_ref")
    if not (packet / "determination_receipt.json").is_file() or not (packet / "candidate_record.json").is_file():
        raise ACEError("field revision packet is incomplete", code="target_unavailable")
    receipt = _validate_receipt(packet / "determination_receipt.json", root=root)
    _assert_commit_ready(receipt)
    return receipt


def _preflight(packet: Path, repo: Path, authority_mode: str, authority_ref: str, root: Path) -> dict[str, Any]:
    """Check authority, packet, branch, baseline and target before any write."""
    receipt = _packet_receipt(packet, authority_mode, authority_ref, root)
    _, head = _assert_clean_feature_branch(repo)
    if head != _canonrec_baseline(receipt):
        raise ACEError("CanonRec baseline advanced; recompile before publication", code="registry_baseline_advanced")
    paths = receipt["materialization"]["target_paths"]
    if receipt["materialization"]["target_repository"] != SUPPORTED_TARGET_REPOSITORY or len(paths) != 1:
        raise ACEError("field revision packet must target exactly one CanonRec path", code="target_unavailable")
    target_rel = safe_target(paths[0]).as_posix()
    target, record = load_target(repo, target_rel)
    if file_sha256(target) != receipt["projections"][0]["source_semantic_sha256"]:
        raise ACEError("field revision target changed since determination; recompile", code="transaction_conflict")
    return {"receipt": receipt, "head": head, "target_rel": target_rel, "target": target, "record": record}


def _commit(repo: Path, target_rel: str, message: str) -> str:
    _git(repo, "add", "--", target_rel)
    staged = _git(repo, "diff", "--cached", "--name-only").splitlines()
    if staged != [target_rel]:
        raise ACEError(f"field revision expected exactly one staged target, observed {staged}", code="runtime_failure")
    identity = ["-c", "user.name=Aurora ACE Materializer", "-c", "user.email=ace@aurora.local"]
    _git(repo, *identity, "commit", "-m", message)
    return _git(repo, "rev-parse", "HEAD")


def _rollback(repo: Path, state: Mapping[str, Any], old_bytes: bytes, sidecar: Path) -> None:
    try:
        _git(repo, "reset", "--hard", state["head"])
        if state["target"].read_bytes() != old_bytes:
            state["target"].write_bytes(old_bytes)
    finally:
        sidecar.unlink(missing_ok=True)


def _ordered_keys(published: Mapping[str, Any], original: Mapping[str, Any]) -> list[str]:
    return [key for key in original if key in published] + [key for key in published if key not in original]


def _in_record_order(published: Any, original: Any) -> Any:
    """Return ``published`` laid out in the target record's own key order, at every depth; new keys follow."""
    # The packet stores the candidate with sorted keys, so the target's order is restored here.
    if isinstance(published, Mapping) and isinstance(original, Mapping):
        return {key: _in_record_order(published[key], original.get(key)) for key in _ordered_keys(published, original)}
    if isinstance(published, list) and isinstance(original, list):
        padded = original + [None] * max(0, len(published) - len(original))
        return [_in_record_order(item, padded[index]) for index, item in enumerate(published)]
    return published


def _write_record(path: Path, record: Mapping[str, Any]) -> None:
    """Write a CanonRec record the way CanonRec stores it: two-space indent, UTF-8, no key sort."""
    temp = path.with_name(f".ace-field-{path.name}")
    temp.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temp, path)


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
    packet, repo = packet_dir.expanduser().resolve(), target_repo.expanduser().resolve()
    state = _preflight(packet, repo, authority_mode, authority_ref, root)
    receipt, target = state["receipt"], state["target"]
    published = _published_record(packet, receipt, authority_ref)
    _validator_report(published, str(state["record"]["entity_kind"]), root=root)
    old_bytes = target.read_bytes()
    append_determination(receipt, ledger_dir, root=root)
    started = time.perf_counter()
    sidecar = packet / "determination_receipt.materialized.json"
    try:
        _write_record(target, _in_record_order(published, state["record"]))
        entity = state["record"].get("entity_id", target.stem)
        commit_sha = _commit(
            repo, state["target_rel"], commit_message or f"feat(canon): ACE field revision on {entity}"
        )
        publication = {
            "commit_sha": commit_sha,
            "target_hash": file_sha256(target),
            "authority_mode": authority_mode,
            "authority_ref": authority_ref,
            "elapsed_ms": round((time.perf_counter() - started) * 1000, 3),
        }
        final = final_receipt(receipt, publication)
        _assert_receipt_schema(final, root)
        _write_json_atomic(sidecar, final)
        append_determination(final, ledger_dir, root=root)
        return final
    except Exception:
        _rollback(repo, state, old_bytes, sidecar)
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
    from .mcp_adapter import MCP_MATERIALIZATION_AUTHORITY_MODE, _materialization_preview

    if side_effects_acknowledged is not True:
        raise ACEError("field revision publication requires explicit side-effect acknowledgement", code=_AUTHORITY)
    preview, packet, repo = _materialization_preview(
        output_name, authority_ref, root=root, runtime_root=runtime_root, target_repo=target_repo
    )
    if not hmac.compare_digest(str(authorization_token), preview["authorization_token"]):
        raise ACEError("field revision authorization token no longer matches current state", code=_AUTHORITY)
    return materialize_field_revision_packet(
        packet,
        repo,
        authority_mode=MCP_MATERIALIZATION_AUTHORITY_MODE,
        authority_ref=preview["authority_ref"],
        root=root,
        commit_message=commit_message,
    )
