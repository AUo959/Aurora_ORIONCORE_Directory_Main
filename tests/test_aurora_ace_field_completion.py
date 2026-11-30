from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import core, field_completion, field_completion_runtime  # noqa: E402
from ace.core import ACEError  # noqa: E402
from ace.generic_entity import VALIDATOR_REL  # noqa: E402
from ace.materialize import _git  # noqa: E402

VESSEL_REL = "canon/L2/entities/mobile_assets/vessel_test.json"
CLASS_REL = "canon/L2/entities/ship_classes/cls_test.json"


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


def _vessel(**overrides: object) -> dict[str, object]:
    record: dict[str, object] = {
        "entity_id": "vessel_test",
        "entity_kind": "mobile_asset",
        "name": "G.U.S. Test",
        "aliases": [],
        "certainty": "CANON",
        "class_id": None,
        "class_open_item": "Class unknown.",
        "undetermined": ["Ship class", "Commanding officer"],
        "doc_sources": ["test:registry"],
    }
    record.update(overrides)
    return record


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A root with the real validator and schemas plus a throwaway CanonRec repo."""
    for rel in (field_completion_runtime.DETERMINATION_SCHEMA_REL, VALIDATOR_REL):
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / rel).read_bytes())
    canonrec = tmp_path / core.CANONREC_REL
    for rel, payload in (
        (VESSEL_REL, _vessel()),
        (
            CLASS_REL,
            {
                "entity_id": "cls_test",
                "entity_kind": "ship_class",
                "name": "Test",
                "aliases": [],
                "certainty": "CANON",
                "doc_sources": ["test:registry"],
            },
        ),
    ):
        path = canonrec / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    _git(canonrec, "init", "-q", "-b", "main")
    _git(canonrec, "add", ".")
    _git(canonrec, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "seed")
    head = _git(canonrec, "rev-parse", "HEAD")
    baselines = [
        {"repository": "root", "path": ".", "commit_sha": "a" * 40, "authority_role": "control_plane"},
        {"repository": "CanonRec", "path": core.CANONREC_REL.as_posix(), "commit_sha": head, "authority_role": "canon"},
    ]
    monkeypatch.setattr(field_completion, "repository_baselines", lambda _root: baselines)
    return tmp_path


def _context(**overrides: object) -> dict[str, object]:
    context: dict[str, object] = {
        "target_ref": VESSEL_REL,
        "updates": {"class_id": "cls_test"},
        "remove_fields": ["class_open_item"],
        "resolve_undetermined": ["Ship class"],
        "source_refs": ["test:ship_registry_v1#5.1"],
        "basis": "Registry lists the vessel under the Test class.",
    }
    context.update(overrides)
    return context


def _resolve(root: Path, context: dict[str, object], name: str = "packet") -> dict[str, object]:
    query = field_completion.compile_field_completion_query("Fill the vessel class", context, root=root)
    return field_completion_runtime.resolve_field_completion_query(query, root / name, root=root)


def test_null_field_completion_is_commit_ready_and_records_prior_value(workspace: Path) -> None:
    receipt = _resolve(workspace, _context())

    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')
    _expect(receipt["materialization"]["status"] == "commit_ready", 'receipt["materialization"]["status"] == ...')
    _expect(receipt["materialization"]["target_paths"] == [VESSEL_REL], 'receipt["materialization"]["target_paths...')
    candidate = json.loads((workspace / "packet/candidate_record.json").read_text(encoding="utf-8"))
    _expect(candidate["class_id"] == "cls_test", 'candidate["class_id"] == "cls_test"')
    _expect("class_open_item" not in candidate, '"class_open_item" not in candidate')
    _expect(candidate["undetermined"] == ["Commanding officer"], 'candidate["undetermined"] == ["Commanding officer"]')
    change = candidate["ace_field_revisions"][-1]["changes"][0]
    _expect(
        change == {"field": "class_id", "prior_value": None, "value": "cls_test"},
        'change == {"field": "class_id", "prior_v...',
    )


def test_materialization_is_compare_and_swap_and_ends_in_canon_revision(workspace: Path) -> None:
    _resolve(workspace, _context())
    canonrec = workspace / core.CANONREC_REL
    _git(canonrec, "checkout", "-q", "-b", "ace/field-test")
    final = field_completion_runtime.materialize_field_revision_packet(
        workspace / "packet",
        canonrec,
        authority_mode="owner_gated_materialize",
        authority_ref="test:owner",
        ledger_dir=workspace / "ledger",
        root=workspace,
    )

    _expect(final["status"] == "CANON_REVISION", 'final["status"] == "CANON_REVISION"')
    _expect(final["materialization"]["status"] == "committed", 'final["materialization"]["status"] == "committed"')
    published = json.loads((canonrec / VESSEL_REL).read_text(encoding="utf-8"))
    _expect(published["class_id"] == "cls_test", 'published["class_id"] == "cls_test"')
    _expect(
        published["ace_field_revisions"][-1]["materialization_authority_ref"] == "test:owner",
        'published["ace_field_revisions"][-1]["ma...',
    )
    _expect(
        _git(canonrec, "diff", "--name-only", "HEAD~1", "HEAD") == VESSEL_REL,
        '_git(canonrec, "diff", "--name-only", "H...',
    )


def test_canonical_value_is_not_overwritten_without_ruling(workspace: Path) -> None:
    receipt = _resolve(workspace, _context(updates={"name_suffix": "x"}, remove_fields=[], resolve_undetermined=[]))
    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')

    vessel = workspace / core.CANONREC_REL / VESSEL_REL
    vessel.write_text(json.dumps(_vessel(class_id="cls_other")), encoding="utf-8")
    receipt = _resolve(workspace, _context(), name="conflict")
    _expect(receipt["status"] == "TRUE_CONFLICT", 'receipt["status"] == "TRUE_CONFLICT"')
    _expect(
        receipt["conflicts"][0]["kind"] == "mutually_exclusive_committed_claims",
        'receipt["conflicts"][0]["kind"] == "mutu...',
    )
    _expect(receipt["materialization"]["status"] == "not_required", 'receipt["materialization"]["status"] == ...')


def test_ruling_ref_allows_revision_of_canonical_value(workspace: Path) -> None:
    vessel = workspace / core.CANONREC_REL / VESSEL_REL
    vessel.write_text(json.dumps(_vessel(class_id="cls_other")), encoding="utf-8")
    receipt = _resolve(workspace, _context(ruling_ref="RULING-TEST-CLASS 2026-11-30"))
    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')


def test_superseded_field_marker_counts_as_open(workspace: Path) -> None:
    vessel = workspace / core.CANONREC_REL / VESSEL_REL
    record = _vessel(typical_complement=2500, typical_complement_certainty="SUPERSEDED")
    vessel.write_text(json.dumps(record), encoding="utf-8")
    context = _context(
        updates={"typical_complement": 12000},
        remove_fields=[],
        resolve_undetermined=[],
        field_certainties={"typical_complement": "APPROX"},
    )
    receipt = _resolve(workspace, context)
    _expect(receipt["status"] == "EXECUTION_BLOCKED", 'receipt["status"] == "EXECUTION_BLOCKED"')
    candidate = json.loads((workspace / "packet/candidate_record.json").read_text(encoding="utf-8"))
    _expect(candidate["typical_complement_certainty"] == "APPROX", 'candidate["typical_complement_certainty"...')


def test_equivalent_claim_path_disagreement_is_true_conflict(workspace: Path) -> None:
    vessel = workspace / core.CANONREC_REL / VESSEL_REL
    record = _vessel(recovered_profile={"crew_complement": "40 specialized operatives"})
    vessel.write_text(json.dumps(record), encoding="utf-8")
    context = _context(updates={"typical_complement": 450}, remove_fields=[], resolve_undetermined=[])
    receipt = _resolve(workspace, context)
    _expect(receipt["status"] == "TRUE_CONFLICT", 'receipt["status"] == "TRUE_CONFLICT"')
    _expect(
        "recovered_profile.crew_complement" in receipt["conflicts"][0]["reason"],
        '"recovered_profile.crew_complement" in r...',
    )


@pytest.mark.parametrize(
    "overrides",
    [
        {"updates": {"name": "Renamed"}},
        {"updates": {"class_id": "cls_missing"}},
        {"updates": {}},
        {"source_refs": []},
        {"target_ref": "canon/L2/entities/mobile_assets/absent.json"},
        {"target_ref": "../escape.json"},
        {"resolve_undetermined": ["Not listed"]},
        {"updates": {"class_id": "cls_test"}, "remove_fields": ["class_id"]},
    ],
)
def test_invalid_requests_fail_closed(workspace: Path, overrides: dict[str, object]) -> None:
    with pytest.raises(ACEError):
        _resolve(workspace, _context(**overrides))


def test_target_change_after_compile_requires_recompile(workspace: Path) -> None:
    query = field_completion.compile_field_completion_query("Fill the vessel class", _context(), root=workspace)
    vessel = workspace / core.CANONREC_REL / VESSEL_REL
    vessel.write_text(json.dumps(_vessel(status="active")), encoding="utf-8")
    with pytest.raises(ACEError, match="recompile"):
        field_completion_runtime.resolve_field_completion_query(query, workspace / "packet", root=workspace)


def test_materialization_keeps_record_layout_and_records_sources(
    workspace: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    canonrec = workspace / core.CANONREC_REL
    vessel = canonrec / VESSEL_REL
    record = _vessel(name="G.U.S. Tést — one", naming={"type": "recovered", "reason": "kept", "authority": "a"})
    vessel.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    _git(canonrec, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-am", "unicode name")
    baselines = [
        {"repository": "root", "path": ".", "commit_sha": "a" * 40, "authority_role": "control_plane"},
        {
            "repository": "CanonRec",
            "path": core.CANONREC_REL.as_posix(),
            "commit_sha": _git(canonrec, "rev-parse", "HEAD"),
            "authority_role": "canon",
        },
    ]
    monkeypatch.setattr(field_completion, "repository_baselines", lambda _root: baselines)
    _resolve(workspace, _context())
    _git(canonrec, "checkout", "-q", "-b", "ace/field-layout")
    field_completion_runtime.materialize_field_revision_packet(
        workspace / "packet",
        canonrec,
        authority_mode="owner_gated_materialize",
        authority_ref="test:owner",
        ledger_dir=workspace / "ledger",
        root=workspace,
    )
    text = vessel.read_text(encoding="utf-8")
    published = json.loads(text)
    _expect("Tést — one" in text, "non-ASCII text is written as-is")
    original_keys = [key for key in record if key != "class_open_item"]
    _expect(list(published)[: len(original_keys)] == original_keys, "original key order is kept")
    _expect(list(published)[-2:] == ["ace_field_revisions", "updated_at"], "new keys follow the original ones")
    _expect(list(published["naming"]) == ["type", "reason", "authority"], "nested key order is kept")
    _expect("test:ship_registry_v1#5.1" in published["doc_sources"], "source refs join doc_sources")
