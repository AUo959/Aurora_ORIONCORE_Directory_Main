"""ACE reads untagged L3 canon in JSON and YAML (ORIONCORE #182, L3 part)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import canon_resolution, core  # noqa: E402

BASELINES = [
    {"repository": "root", "path": ".", "commit_sha": "a" * 40, "authority_role": "control_plane"},
    {"repository": "CanonRec", "path": core.CANONREC_REL.as_posix(), "commit_sha": "b" * 40, "authority_role": "canon"},
    {
        "repository": "aurora-cloudbank-symbolic-main",
        "path": core.CLOUDBANK_REL.as_posix(),
        "commit_sha": "c" * 40,
        "authority_role": "runtime",
    },
]

YAML_TEXT = """canonical_spec:
  core_parameters:
    anchor_seed: "EOS_SEED_ORION"
    ethics_protocol: "Picard_Delta_3"
"""


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


def _capability_index() -> dict[str, object]:
    capabilities = [
        {
            "capability_id": capability_id,
            "repository": "root",
            "repository_sha": "a" * 40,
            "manifest_sha256": digit * 64,
            "lifecycle": "active",
        }
        for capability_id, digit in (
            (canon_resolution.RETRIEVAL_CAPABILITY, "1"),
            (canon_resolution.DERIVATION_CAPABILITY, "2"),
        )
    ]
    return {
        "schema_version": core.SCHEMA_VERSION,
        "record_type": "ace_warm_capability_index",
        "engine_version": core.ENGINE_VERSION,
        "baselines": BASELINES,
        "capabilities": capabilities,
    }


def _patch(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(canon_resolution, "repository_baselines", lambda _root: BASELINES)
    monkeypatch.setattr(canon_resolution, "build_capability_index", lambda _root: _capability_index())


def _write(root: Path, rel: str, text: str) -> str:
    path = root / core.CANONREC_REL / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return rel


def _resolve(root: Path, ref: str, claim_path: str, layer: str) -> dict[str, object]:
    query = canon_resolution.compile_canon_query(
        "What is the canonical value?",
        {"evidence_refs": [ref], "layers": [layer]},
        subject_ref="test.subject",
        field_path=claim_path,
        claim_path=claim_path,
        root=root,
    )
    return canon_resolution.resolve_canon_query(query, root / "packet", root=root)


def test_untagged_l3_yaml_is_retrieved_with_location_basis(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch(monkeypatch)
    ref = _write(tmp_path, "canon/L3/canonical_validation.yaml", YAML_TEXT)
    receipt = _resolve(tmp_path, ref, "canonical_spec.core_parameters.anchor_seed", "L3")
    _expect(receipt["status"] == "RETRIEVED_CANON", f"unexpected status {receipt['status']}")
    _expect(receipt["answer"]["fields"][0]["value"] == "EOS_SEED_ORION", f"value {receipt['answer']}")
    evidence = (tmp_path / "packet/evidence/canon_claims.json").read_text(encoding="utf-8")
    _expect("committed_location:canon/L3" in evidence, "claim must record its committed-location certainty basis")


def test_untagged_l3_json_is_retrieved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch(monkeypatch)
    ref = _write(tmp_path, "canon/L3/payload.json", json.dumps({"version": "v3.5.1_macroready"}) + "\n")
    receipt = _resolve(tmp_path, ref, "version", "L3")
    _expect(receipt["status"] == "RETRIEVED_CANON", f"unexpected status {receipt['status']}")


def test_explicit_tag_on_l3_record_still_wins(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch(monkeypatch)
    ref = _write(tmp_path, "canon/L3/draft.json", json.dumps({"certainty": "STAGING", "version": "x"}) + "\n")
    receipt = _resolve(tmp_path, ref, "version", "L3")
    _expect(receipt["status"] != "RETRIEVED_CANON", "an explicit STAGING tag must not be overridden by location")


@pytest.mark.parametrize("rel", ["canon/L1/station/registry.json", "canon/L2/entities/x.json", "staging/L3/x.json"])
def test_location_rule_does_not_cover_l1_l2_or_staging(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rel: str
) -> None:
    _patch(monkeypatch)
    ref = _write(tmp_path, rel, json.dumps({"version": "x"}) + "\n")
    receipt = _resolve(tmp_path, ref, "version", "L3")
    _expect(receipt["status"] != "RETRIEVED_CANON", f"untagged {rel} must not be read as canon")


def test_non_evidence_suffix_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(core.ACEError, match="JSON or YAML"):
        canon_resolution.compile_canon_query(
            "question",
            {"evidence_refs": ["canon/L3/notes.md"]},
            subject_ref="subject",
            field_path="fact.value",
            root=tmp_path,
        )
