"""ACE routes L1 subjects out of scope instead of reporting no_prior_record (ORIONCORE #181)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import character_retrieval, core, l1_boundary  # noqa: E402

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

L1_RECORD = """---
entity_id: "ORION.ENTITY.0020"
entity_type: "character"
layer: "L1"
name: "Julian Markov"
display_name: "Julian Markov"
role: "Chief Security Officer"
aliases:
  - "J. Markov"
doc_sources:
  - "reports/analysis/L1_ENTITY_LEDGER__2026-03-08.json"
---

# Julian Markov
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
            (character_retrieval.RETRIEVAL_CAPABILITY, "1"),
            (character_retrieval.RELATION_CAPABILITY, "2"),
        )
    ]
    return {
        "schema_version": core.SCHEMA_VERSION,
        "record_type": "ace_warm_capability_index",
        "engine_version": core.ENGINE_VERSION,
        "baselines": BASELINES,
        "capabilities": capabilities,
    }


def _setup(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = root / core.CANONREC_REL / l1_boundary.L1_CHARACTERS_REL
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "ORION.ENTITY.0020__julian-markov.md").write_text(L1_RECORD, encoding="utf-8")
    (root / core.CANONREC_REL / "canon/L2/entities").mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(core, "repository_baselines", lambda _root: BASELINES)
    monkeypatch.setattr(character_retrieval, "repository_baselines", lambda _root: BASELINES)
    monkeypatch.setattr(character_retrieval, "build_capability_index", lambda _root: _capability_index())


def _lookup(root: Path, context: dict[str, object]) -> dict[str, object] | None:
    return character_retrieval.compile_existing_character_query_if_applicable(
        "Who is Julian Markov?",
        context,
        seed=808,
        mode="commit_ready",
        requester_kind="user",
        requester_id="pilot",
        session_ref=None,
        root=root,
    )


def test_l1_index_reads_names_and_aliases(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    index = l1_boundary.l1_name_index(tmp_path)
    _expect(index.get("julianmarkov") == ["ORION.ENTITY.0020"], f"name not indexed: {index}")
    _expect(index.get("jmarkov") == ["ORION.ENTITY.0020"], f"alias not indexed: {index}")


def test_l1_name_lookup_routes_out_of_scope(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import jsonschema

    _setup(tmp_path, monkeypatch)
    query = _lookup(tmp_path, {"name": "Julian Markov", "existence_status": "unknown"})
    _expect(query is not None, "L1 lookup must compile a retrieval query")
    receipt = character_retrieval.resolve_existing_character_query(query, tmp_path / "packet", root=tmp_path)
    _expect(receipt["status"] == "EXECUTION_BLOCKED", f"unexpected status {receipt['status']}")
    _expect(receipt["blockers"][0]["kind"] == "out_of_scope_layer", f"blocker {receipt['blockers'][0]}")
    _expect("Aurora" in receipt["blockers"][0]["recovery_action"], "recovery must route to Aurora")
    _expect(receipt["answer"]["no_prior_record"] is False, "L1 referent must not report no_prior_record")
    schema_path = REPO_ROOT / "catalog/schemas/aurora_ace_determination_receipt.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator(schema).validate(receipt)


def test_confirmed_unrecorded_l1_name_still_hits_guard(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    query = _lookup(tmp_path, {"name": "Julian Markov", "existence_status": "confirmed_unrecorded"})
    _expect(query is not None, "an L1 name must never bypass retrieval into the completion flow")


def test_orion_entity_ref_routes_out_of_scope(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    matches = l1_boundary.l1_boundary_matches("ORION.ENTITY.0055", set(), tmp_path)
    _expect(matches == ["ORION.ENTITY.0055"], f"ORION.ENTITY ref not recognised: {matches}")


def test_unknown_name_keeps_no_prior_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    query = _lookup(tmp_path, {"name": "Nobody Recorded", "existence_status": "unknown"})
    _expect(query is not None, "explicit unknown name still compiles retrieval")
    receipt = character_retrieval.resolve_existing_character_query(query, tmp_path / "packet", root=tmp_path)
    _expect(receipt["blockers"][0]["kind"] == "semantic_coverage_incomplete", "non-L1 path unchanged")
    _expect(receipt["answer"]["no_prior_record"] is True, "non-L1 miss still reports no_prior_record")


def _write_l2_capsule(root: Path, canonical_id: str, name: str) -> None:
    capsule = root / core.CANONREC_REL / "canon/L2/entities" / canonical_id / "capsule"
    capsule.mkdir(parents=True, exist_ok=True)
    identity = {
        "canonical_id": canonical_id,
        "name": name,
        "aliases": [],
        "role": "Survey Officer",
        "faction_id": "galactic_union",
        "certainty": "CANON",
        "status": "active",
    }
    (capsule / "identity.json").write_text(json.dumps(identity) + "\n", encoding="utf-8")


def _resolve(root: Path, context: dict[str, object]) -> dict[str, object]:
    query = _lookup(root, context)
    _expect(query is not None, "lookup must compile a retrieval query")
    return character_retrieval.resolve_existing_character_query(query, root / "packet", root=root)


def test_explicit_l1_ref_wins_over_same_name_l2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    _write_l2_capsule(tmp_path, "char_julian_markov", "Julian Markov")
    receipt = _resolve(
        tmp_path,
        {"subject_ref": "ORION.ENTITY.0020", "name": "Julian Markov", "existence_status": "known"},
    )
    _expect(receipt["status"] == "EXECUTION_BLOCKED", f"explicit L1 ref resolved to L2: {receipt['status']}")
    _expect(receipt["blockers"][0]["kind"] == "out_of_scope_layer", f"blocker {receipt['blockers'][0]}")


def test_name_in_both_layers_blocks_as_cross_layer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    _write_l2_capsule(tmp_path, "char_julian_markov", "Julian Markov")
    receipt = _resolve(tmp_path, {"name": "Julian Markov", "existence_status": "known"})
    _expect(receipt["status"] == "EXECUTION_BLOCKED", "a name in both layers must not silently pick L2")
    _expect("cross-layer" in receipt["blockers"][0]["blocker_id"], f"blocker {receipt['blockers'][0]}")


def test_explicit_l2_id_still_resolves(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    _write_l2_capsule(tmp_path, "char_julian_markov", "Julian Markov")
    receipt = _resolve(
        tmp_path,
        {"subject_ref": "char_julian_markov", "name": "Julian Markov", "existence_status": "known"},
    )
    _expect(receipt["status"] == "RETRIEVED_CANON", f"explicit L2 id should resolve: {receipt['status']}")


def test_sourced_name_in_l1_index_cannot_reach_completion(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    context = {
        "sourced_name": {"name": "Julian Markov", "source_refs": ["test"], "basis": "test"},
        "existence_status": "confirmed_unrecorded",
    }
    query = _lookup(tmp_path, context)
    _expect(query is not None, "sourced L1 name must route through retrieval, not completion")
    receipt = character_retrieval.resolve_existing_character_query(query, tmp_path / "packet", root=tmp_path)
    _expect(receipt["blockers"][0]["kind"] == "out_of_scope_layer", f"blocker {receipt['blockers'][0]}")


def test_explicit_l1_layer_routes_unindexed_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    for existence in ("unknown", "confirmed_unrecorded"):
        query = _lookup(tmp_path, {"name": "Unindexed Crew", "layers": ["L1"], "existence_status": existence})
        _expect(query is not None, f"explicit L1 context must compile retrieval ({existence})")
        receipt = character_retrieval.resolve_existing_character_query(
            query, tmp_path / f"packet_{existence}", root=tmp_path
        )
        _expect(receipt["blockers"][0]["kind"] == "out_of_scope_layer", f"{existence}: {receipt['blockers'][0]}")
        _expect(receipt["answer"]["no_prior_record"] is False, f"{existence}: must not report no_prior_record")


def _write_staff_registry(root: Path) -> None:
    registry = {
        "orion_station_staff_manifest": {
            "technical_nodes": {"aurora_core": {"node": "Aurora (AU)", "type": "CORE_SYSTEM", "layer": "L1"}}
        }
    }
    path = root / core.CANONREC_REL / l1_boundary.L1_STAFF_REGISTRY_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(registry), encoding="utf-8")


def test_aurora_itself_routes_to_the_l1_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    _write_staff_registry(tmp_path)
    aurora_ref = f"{l1_boundary.L1_NODE_REF_PREFIX}aurora_core"
    index = l1_boundary.l1_name_index(tmp_path)
    _expect(index.get("aurora") == [aurora_ref] and index.get("au") == [aurora_ref], f"Aurora not indexed: {index}")
    receipt = _resolve(tmp_path, {"name": "Aurora", "existence_status": "unknown"})
    _expect(receipt["blockers"][0]["kind"] == "out_of_scope_layer", f"blocker {receipt['blockers'][0]}")
    _expect(l1_boundary.AURORA_L1_PATH in receipt["blockers"][0]["recovery_action"], "recovery must name the path")
    _expect(receipt["answer"]["no_prior_record"] is False, "Aurora must never read as unrecorded")


def test_staff_registry_node_ref_is_l1(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _setup(tmp_path, monkeypatch)
    ref = f"{l1_boundary.L1_NODE_REF_PREFIX}aurora_core"
    _expect(l1_boundary.l1_boundary_matches(ref, set(), tmp_path) == [ref], "node ref not recognised as L1")
