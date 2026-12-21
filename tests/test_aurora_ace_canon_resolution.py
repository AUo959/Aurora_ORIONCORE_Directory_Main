from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import canon_resolution, core, invocation  # noqa: E402


BASELINES = [
    {"repository": "root", "path": ".", "commit_sha": "a" * 40, "authority_role": "control_plane"},
    {"repository": "CanonRec", "path": core.CANONREC_REL.as_posix(), "commit_sha": "b" * 40, "authority_role": "canon"},
    {"repository": "aurora-cloudbank-symbolic-main", "path": core.CLOUDBANK_REL.as_posix(), "commit_sha": "c" * 40, "authority_role": "runtime"},
]


def _capability_index() -> dict[str, object]:
    return {
        "schema_version": core.SCHEMA_VERSION,
        "record_type": "ace_warm_capability_index",
        "engine_version": core.ENGINE_VERSION,
        "baselines": BASELINES,
        "capabilities": [
            {
                "capability_id": canon_resolution.RETRIEVAL_CAPABILITY,
                "repository": "root",
                "repository_sha": "a" * 40,
                "manifest_sha256": "1" * 64,
                "lifecycle": "active",
            },
            {
                "capability_id": canon_resolution.DERIVATION_CAPABILITY,
                "repository": "root",
                "repository_sha": "a" * 40,
                "manifest_sha256": "2" * 64,
                "lifecycle": "active",
            },
        ],
    }


def _write_claim(root: Path, name: str, value: object, *, certainty: str = "CANON") -> str:
    rel = Path("canon/L1/station/test_facts") / f"{name}.json"
    path = root / core.CANONREC_REL / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"certainty": certainty, "fact": {"value": value}}, indent=2) + "\n",
        encoding="utf-8",
    )
    return rel.as_posix()


def _patch(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(canon_resolution, "repository_baselines", lambda _root: BASELINES)
    monkeypatch.setattr(canon_resolution, "build_capability_index", lambda _root: _capability_index())


def _query(
    root: Path,
    refs: list[str],
    *,
    derivation_rule: str | None = None,
) -> dict[str, object]:
    return canon_resolution.compile_canon_query(
        "What is the canonical test value?",
        {"evidence_refs": refs, "layers": ["L1"]},
        subject_ref="test.subject",
        field_path="fact.value",
        claim_path="fact.value",
        derivation_rule=derivation_rule,
        root=root,
    )


def test_retrieved_canon_returns_existing_value_without_mutation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    refs = [
        _write_claim(tmp_path, "a", "non-rotating core"),
        _write_claim(tmp_path, "b", "non-rotating core"),
    ]
    query = _query(tmp_path, refs)
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    assert receipt["status"] == "RETRIEVED_CANON"
    assert receipt["answer"]["fields"][0]["value"] == "non-rotating core"
    assert receipt["answer"]["fields"][0]["origin"] == "retrieved"
    assert receipt["materialization"]["status"] == "not_required"
    assert receipt["transactions"] == []
    assert receipt["conflicts"] == []


def test_derived_canon_uses_only_allowlisted_deterministic_rule(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    refs = [
        _write_claim(tmp_path, "a", ["hydroponics", "galley"]),
        _write_claim(tmp_path, "b", ["galley", "recreation"]),
    ]
    query = _query(tmp_path, refs, derivation_rule="sorted_unique_union")
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    assert receipt["status"] == "DERIVED_CANON"
    assert receipt["answer"]["fields"][0]["value"] == ["galley", "hydroponics", "recreation"]
    assert receipt["answer"]["fields"][0]["origin"] == "deterministic_derivation"
    assert receipt["materialization"]["status"] == "not_required"
    derivation = json.loads((tmp_path / "packet/receipts/derivation.json").read_text(encoding="utf-8"))
    assert derivation["rule"] == "sorted_unique_union"


def test_true_conflict_never_selects_winner(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    refs = [
        _write_claim(tmp_path, "a", "Deck D"),
        _write_claim(tmp_path, "b", "Central Core"),
    ]
    query = _query(tmp_path, refs)
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    assert receipt["status"] == "TRUE_CONFLICT"
    assert receipt["answer_contract"]["overall_status"] == "complete"
    assert receipt["answer"]["fields"][0]["value"] is None
    assert len(receipt["conflicts"]) == 1
    assert receipt["conflicts"][0]["kind"] == "mutually_exclusive_committed_claims"
    assert len(receipt["conflicts"][0]["claim_refs"]) == 2
    assert receipt["materialization"]["status"] == "blocked"


def test_missing_authoritative_claim_routes_to_completion_instead_of_fake_retrieval(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    ref = _write_claim(tmp_path, "staging", "possible value", certainty="STAGING")
    query = _query(tmp_path, [ref])
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    assert receipt["status"] == "EXECUTION_BLOCKED"
    assert receipt["answer"]["no_prior_record"] is True
    assert receipt["blockers"][0]["kind"] == "semantic_coverage_incomplete"
    assert "completion/generation" in receipt["blockers"][0]["recovery_action"]


def test_baseline_advance_fails_closed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch(monkeypatch)
    ref = _write_claim(tmp_path, "a", "value")
    query = _query(tmp_path, [ref])
    monkeypatch.setattr(
        canon_resolution,
        "repository_baselines",
        lambda _root: [*BASELINES[:-1], {**BASELINES[-1], "commit_sha": "d" * 40}],
    )
    with pytest.raises(core.ACEError, match="baseline no longer matches"):
        canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)


def test_canon_fact_uses_shared_first_class_invocation_facade(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    ref = _write_claim(tmp_path, "a", "value")
    query = _query(tmp_path, [ref])
    envelope = invocation.build_invocation_envelope(
        query,
        invocation_mode="embedded",
        caller_kind="capability",
        caller_ref="ace.test.caller",
    )
    result = invocation.resolve_invocation(envelope, tmp_path / "packet", root=tmp_path)

    assert result["determination"]["status"] == "RETRIEVED_CANON"
    sidecar = json.loads(Path(result["invocation_sidecar"]).read_text(encoding="utf-8"))
    assert sidecar["visibility"] == "inspectable"
    assert sidecar["determination_status"] == "RETRIEVED_CANON"


def test_canon_query_rejects_path_escape_and_unregistered_derivation(tmp_path: Path) -> None:
    with pytest.raises(core.ACEError, match="unsafe CanonRec evidence path"):
        canon_resolution.compile_canon_query(
            "question",
            {"evidence_refs": ["../escape.json"]},
            subject_ref="subject",
            field_path="fact.value",
            root=tmp_path,
        )
    with pytest.raises(core.ACEError, match="unsupported derivation_rule"):
        canon_resolution.compile_canon_query(
            "question",
            {"evidence_refs": ["canon/example.json"]},
            subject_ref="subject",
            field_path="fact.value",
            derivation_rule="pick_first",
            root=tmp_path,
        )


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


def _write_record(root: Path, name: str, payload: dict[str, object]) -> str:
    rel = Path("canon/L2/entities/test_records") / f"{name}.json"
    path = root / core.CANONREC_REL / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return rel.as_posix()


def _complement_query(root: Path, refs: list[str], *, certainty_path: str = "certainty") -> dict[str, object]:
    return canon_resolution.compile_canon_query(
        "What is the class typical complement?",
        {"evidence_refs": refs, "layers": ["L2"]},
        subject_ref="cls_test",
        field_path="ship.crew_complement",
        claim_path="typical_complement",
        certainty_path=certainty_path,
        root=root,
    )


@pytest.mark.parametrize("certainty_path", ["certainty", "typical_complement_certainty"])
def test_field_level_superseded_marker_blocks_regardless_of_certainty_path(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, certainty_path: str
) -> None:
    """Issue #146: a SUPERSEDED field in a CANON record is never retrieved as canon."""
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path,
        "cls_test",
        {"certainty": "CANON", "typical_complement": 2500, "typical_complement_certainty": "SUPERSEDED"},
    )
    receipt = canon_resolution.resolve_canon_query(
        _complement_query(tmp_path, [ref], certainty_path=certainty_path), tmp_path / "packet", root=tmp_path
    )

    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')
    _expect(receipt["answer"]["fields"][0]["value"] is None, 'receipt["answer"]["fields"][0]["value"] is None')
    claims = json.loads((tmp_path / "packet/evidence/canon_claims.json").read_text(encoding="utf-8"))["claims"]
    _expect(claims[0]["canonical"] is False, 'claims[0]["canonical"] is False')
    if certainty_path == "certainty":
        _expect(claims[0]["field_certainty"] == "SUPERSEDED", 'claims[0]["field_certainty"] == "SUPERSEDED"')
        _expect("SUPERSEDED" in receipt["blockers"][0]["reason"], '"SUPERSEDED" in receipt["blockers"][0]["reason"]')


def test_field_level_superseded_marker_lets_remaining_canon_claim_win(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    refs = [
        _write_record(
            tmp_path,
            "cls_test",
            {"certainty": "CANON", "typical_complement": 2500, "typical_complement_certainty": "SUPERSEDED"},
        ),
        _write_record(tmp_path, "vessel_test", {"certainty": "CANON", "typical_complement": 12000}),
    ]
    query = _complement_query(tmp_path, refs)
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "RETRIEVED_CANON", 'receipt["status"] == "RETRIEVED_CANON"')
    _expect(receipt["answer"]["fields"][0]["value"] == 12000, 'receipt["answer"]["fields"][0]["value"] == 12000')


def test_field_level_marker_cannot_promote_non_canon_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path,
        "cls_test",
        {"certainty": "STAGING", "typical_complement": 450, "typical_complement_certainty": "CANON"},
    )
    query = _complement_query(tmp_path, [ref])
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')


def test_cross_field_conflict_on_default_equivalent_paths(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Issue #145: typical_complement and recovered_profile.crew_complement state one fact."""
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path,
        "cls_test",
        {
            "certainty": "CANON",
            "typical_complement": 450,
            "recovered_profile": {"crew_complement": "40 specialized operatives"},
        },
    )
    for claim_path in ("typical_complement", "recovered_profile.crew_complement"):
        query = canon_resolution.compile_canon_query(
            "What is the class crew complement?",
            {"evidence_refs": [ref], "layers": ["L2"]},
            subject_ref="cls_test",
            field_path="ship.crew_complement",
            claim_path=claim_path,
            root=tmp_path,
        )
        out = tmp_path / f"packet_{claim_path.replace('.', '_')}"
        receipt = canon_resolution.resolve_canon_query(query, out, root=tmp_path)

        _expect(receipt["status"] == "TRUE_CONFLICT", 'receipt["status"] == "TRUE_CONFLICT"')
        conflict = receipt["conflicts"][0]
        _expect(conflict["scope"] == "cross_field", 'conflict["scope"] == "cross_field"')
        _expect(
            conflict["claim_paths"] == ["recovered_profile.crew_complement", "typical_complement"],
            'conflict["claim_paths"] == ["recovered_p...',
        )
        _expect(conflict["source_refs"] == [ref], 'conflict["source_refs"] == [ref]')


def test_caller_declared_equivalent_path_detects_conflict(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    record = {"certainty": "CANON", "role": "escort", "profile": {"role": "battleship"}}
    ref = _write_record(tmp_path, "cls_test", record)
    query = canon_resolution.compile_canon_query(
        "What is the class role?",
        {"evidence_refs": [ref], "layers": ["L2"], "equivalent_claim_paths": ["profile.role"]},
        subject_ref="cls_test",
        field_path="ship.role",
        claim_path="role",
        root=tmp_path,
    )
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "TRUE_CONFLICT", 'receipt["status"] == "TRUE_CONFLICT"')
    _expect(receipt["conflicts"][0]["scope"] == "cross_field", 'receipt["conflicts"][0]["scope"] == "cross_field"')


def test_equivalent_path_with_superseded_marker_does_not_conflict(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path,
        "cls_test",
        {
            "certainty": "CANON",
            "typical_complement": 450,
            "recovered_profile": {"crew_complement": "40", "crew_complement_certainty": "SUPERSEDED"},
        },
    )
    query = _complement_query(tmp_path, [ref])
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)
    _expect(receipt["status"] == "RETRIEVED_CANON", 'receipt["status"] == "RETRIEVED_CANON"')
    _expect(receipt["answer"]["fields"][0]["value"] == 450, 'receipt["answer"]["fields"][0]["value"] == 450')


def test_equivalent_claim_paths_rejects_invalid_entries(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _patch(monkeypatch)
    ref = _write_record(tmp_path, "cls_test", {"certainty": "CANON", "role": "escort"})
    with pytest.raises(core.ACEError):
        canon_resolution.compile_canon_query(
            "q",
            {"evidence_refs": [ref], "equivalent_claim_paths": ["../escape"]},
            subject_ref="cls_test",
            field_path="ship.role",
            claim_path="role",
            root=tmp_path,
        )


def test_null_field_on_existing_record_is_open_not_retrieved(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Issue #144: class_id null was retrieved as canon; it is an open field."""
    _patch(monkeypatch)
    ref = _write_record(tmp_path, "vessel_test", {"certainty": "CANON", "class_id": None})
    query = canon_resolution.compile_canon_query(
        "What class is the vessel?",
        {"evidence_refs": [ref], "layers": ["L2"]},
        subject_ref="vessel_test",
        field_path="ship.class_id",
        claim_path="class_id",
        root=tmp_path,
    )
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "EXECUTION_BLOCKED", "null field must not be retrieved as canon")
    recovery = receipt["blockers"][0]["recovery_action"]
    _expect(canon_resolution.FIELD_COMPLETION_CAPABILITY in recovery, "recovery must name field completion")
    _expect(ref in recovery, "recovery must name the open record")


def test_equivalent_path_is_not_read_from_another_entity_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A vessel's recovered crew string must not answer a class complement query."""
    _patch(monkeypatch)
    refs = [
        _write_record(
            tmp_path,
            "cls_test",
            {"certainty": "CANON", "typical_complement": 2500, "typical_complement_certainty": "SUPERSEDED"},
        ),
        _write_record(
            tmp_path,
            "vessel_test",
            {"certainty": "CANON", "recovered_profile": {"crew_complement": "3,500+ personnel"}},
        ),
    ]
    query = _complement_query(tmp_path, refs, certainty_path="typical_complement_certainty")
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "EXECUTION_BLOCKED", "cross-record equivalent must not be retrieved")
    claims = json.loads((tmp_path / "packet/evidence/canon_claims.json").read_text(encoding="utf-8"))["claims"]
    _expect(all(claim["source_ref"] == refs[0] for claim in claims), "only the primary record may be read")


def test_approx_field_marker_keeps_canon_value_retrievable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """APPROX qualifies precision, not status: an owner-ruled ~12,000 stays canon."""
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path, "vessel_test", {"certainty": "CANON", "crew_approx": 12000, "crew_approx_certainty": "APPROX"}
    )
    query = canon_resolution.compile_canon_query(
        "What is the vessel crew complement?",
        {"evidence_refs": [ref], "layers": ["L2"]},
        subject_ref="vessel_test",
        field_path="ship.crew_complement",
        claim_path="crew_approx",
        root=tmp_path,
    )
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "RETRIEVED_CANON", 'receipt["status"] == "RETRIEVED_CANON"')
    _expect(receipt["answer"]["fields"][0]["value"] == 12000, 'receipt["answer"]["fields"][0]["value"] == 12000')
    claims = json.loads((tmp_path / "packet/evidence/canon_claims.json").read_text(encoding="utf-8"))["claims"]
    _expect(claims[0]["field_certainty"] == "APPROX", "the APPROX qualifier stays visible in the claim")


def test_approx_field_marker_cannot_promote_non_canon_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _patch(monkeypatch)
    ref = _write_record(
        tmp_path,
        "cls_test",
        {"certainty": "STAGING", "typical_complement": 450, "typical_complement_certainty": "APPROX"},
    )
    receipt = canon_resolution.resolve_canon_query(
        _complement_query(tmp_path, [ref]), tmp_path / "packet", root=tmp_path
    )

    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')


def test_field_removed_by_ruling_is_not_offered_for_restoration(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A field an owner ruling moved off a record must not be routed back onto it."""
    _patch(monkeypatch)
    revision = {
        "ruling_ref": "RULING-TEST-SPLIT",
        "changes": [{"field": "recovered_profile", "prior_value": {"crew_complement": "40"}, "value": None}],
    }
    ref = _write_record(
        tmp_path, "cls_test", {"certainty": "CANON", "typical_complement": 450, "ace_field_revisions": [revision]}
    )
    query = canon_resolution.compile_canon_query(
        "What is the recovered profile crew?",
        {"evidence_refs": [ref], "layers": ["L2"]},
        subject_ref="cls_test",
        field_path="ship.crew_complement",
        claim_path="recovered_profile.crew_complement",
        root=tmp_path,
    )
    receipt = canon_resolution.resolve_canon_query(query, tmp_path / "packet", root=tmp_path)

    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')
    recovery = receipt["blockers"][0]["recovery_action"]
    _expect("RULING-TEST-SPLIT" in recovery, "recovery must name the removing ruling")
    _expect("Do not restore" in recovery, "recovery must not offer to restore the field")


def test_completion_route_names_only_the_subject_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A context record cited for a class query is not where the class field belongs."""
    _patch(monkeypatch)
    refs = [
        _write_record(tmp_path, "cls_test", {"certainty": "CANON", "typical_complement": None}),
        _write_record(tmp_path, "vessel_test", {"certainty": "CANON", "crew_approx": 12000}),
    ]
    receipt = canon_resolution.resolve_canon_query(
        _complement_query(tmp_path, refs), tmp_path / "packet", root=tmp_path
    )

    recovery = receipt["blockers"][0]["recovery_action"]
    _expect(refs[0] in recovery, "recovery must name the subject record")
    _expect(refs[1] not in recovery, "recovery must not name a context record")
