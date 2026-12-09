"""Conformance tests for the ASM-002 GUMAS world-state adapter."""

from __future__ import annotations

import json
import sys
from copy import deepcopy
from pathlib import Path

import pytest

jsonschema = pytest.importorskip("jsonschema")

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_world_adapter as adapter  # noqa: E402
from models import EventType  # noqa: E402

SCHEMA = json.loads((REPO_ROOT / "catalog/schemas/aurora_state_episode_v2.schema.json").read_text(encoding="utf-8"))
UNSUPPORTED = REPO_ROOT / "reports/analysis/aurora_llm/ASM_002_UNSUPPORTED_SURFACES__2026-12-08.json"
REVISIONS = {
    "Aurora_ORIONCORE_Directory_Main": "5c663fc46f37d87ddc8a15213a02e5d8cb7047b9",
    "aurora-cloudbank-symbolic-main": "e067abf88c9853da3a3f044270c42ec114c4cd8c",
}
MASK = adapter.EvidenceMask("mask-factions-public", ("/factions", "/conflicts"))
INTERVENTION = adapter.InterventionSpec(
    intervention_id="asm-001.mediation.t05",
    turn=5,
    event_type=EventType.MEDIATION_OFFER,
    source_faction="zyphari_compact",
    target_faction="velar_imperium",
    severity=0.6,
    parameters={"conflict_id": "union_imperium_border"},
)


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _config(world_seed: int = 42) -> adapter.WorldRunConfig:
    return adapter.WorldRunConfig(
        world_seed=world_seed,
        epistemic_seed=2201,
        intervention_seed=3301,
        serialization_seed=4401,
        mask=MASK,
        interventions=(INTERVENTION,),
    )


def _epistemic(turn: adapter.WorldTurn, seed: int = 2201) -> adapter.EpistemicPart:
    # Stand-in for the ASM-003 QSFE export; only its shape matters here.
    return adapter.EpistemicPart(
        trace_id=f"asm.trace.{turn.episode_key}",
        belief_delta_summary={"all.belief_mean_delta": 0.0, "all.belief_variance_delta": 0.0},
        probability_targets=({"target_id": "qsfe.tier1.gumas_canonical_v1", "probability": 0.5},),
        realized_epistemic_seed=seed,
        qsfe_rng_state={"bit_generator": "PCG64", "stub": True},
        qsfe_version="test-stub",
    )


def _validator() -> jsonschema.Draft202012Validator:
    return jsonschema.Draft202012Validator(SCHEMA, format_checker=jsonschema.FormatChecker())


def _is_valid(record: dict) -> bool:
    return not list(_validator().iter_errors(record))


@pytest.fixture(scope="module")
def stream_and_turns() -> tuple:
    stream = adapter.start_world(_config())
    return stream, list(adapter.iter_world_turns(stream))


@pytest.fixture(scope="module")
def episodes(stream_and_turns: tuple) -> list:
    stream, turns = stream_and_turns
    return [
        adapter.build_episode(
            stream,
            turn,
            _epistemic(turn),
            source_revisions=REVISIONS,
            created_at="2026-12-08T00:00:00Z",
            replay_classification="byte_stable",
            schema_validator=_is_valid,
        )
        for turn in turns
    ]


def _apply(snapshot: dict, ops: list) -> dict:
    result = deepcopy(snapshot)
    for op in ops:
        *parents, leaf = [part.replace("~1", "/").replace("~0", "~") for part in op["path"].split("/")[1:]]
        target = result
        for part in parents:
            target = target[part]
        if op["op"] == "increment":
            target[leaf] = round(target[leaf] + op["value"], adapter.FLOAT_DP)
        elif op["op"] == "remove":
            del target[leaf]
        else:
            target[leaf] = op["value"]
    return result


def test_twenty_turn_stream_validates_against_v2_schema(episodes: list) -> None:
    _expect(len(episodes) == 20, 'len(episodes) == 20')
    validator = _validator()
    for record in episodes:
        errors = [error.message for error in validator.iter_errors(record)]
        _expect(errors == [], record["episode_id"])
        _expect(record["validation"]["schema_valid"] is True, 'record["validation"]["schema_valid"] is True')
        _expect(record["authority"] == "simulation", 'record["authority"] == "simulation"')
        _expect(record["promotion"]["eligible"] is False, 'record["promotion"]["eligible"] is False')
    _expect(
        [record["scenario"]["turn_index"] for record in episodes] == list(range(1, 21)),
        "turn_index must run 1..20",
    )


def test_world_replay_is_byte_stable() -> None:
    _expect(
        adapter.classify_world_replay(_config()) == "byte_stable",
        'adapter.classify_world_replay(_config()) == "byte_stable"',
    )


def test_world_seed_changes_the_trajectory(stream_and_turns: tuple) -> None:
    _, turns = stream_and_turns
    other = list(adapter.iter_world_turns(adapter.start_world(_config(world_seed=7))))
    _expect(
        [adapter.world_turn_digest(t) for t in turns] != [adapter.world_turn_digest(t) for t in other],
        "seed 7 must give a different trajectory",
    )


def test_state_delta_replays_before_into_after(stream_and_turns: tuple) -> None:
    _, turns = stream_and_turns
    for turn in turns:
        _expect(_apply(turn.world_state_before, turn.state_delta) == turn.world_state_after, turn.turn_index)


def test_seed_assertion_matches_and_detects_mismatch(episodes: list) -> None:
    provenance = episodes[0]["provenance"]
    _expect(
        provenance["requested_seed_bundle"] == provenance["realized_seed_bundle"],
        "requested and realized seed bundles must match",
    )
    _expect(
        all(record["validation"]["seed_consistency"] == "matched" for record in episodes),
        "every record must report seed_consistency matched",
    )
    engine = adapter.start_world(_config()).engine
    _, consistency, detail = adapter.realized_world_seed(engine, requested=7)
    _expect(consistency == "mismatch", 'consistency == "mismatch"')
    _expect("requested=7" in detail, '"requested=7" in detail')


def test_rng_fingerprint_is_post_initialization_and_stable(episodes: list) -> None:
    fingerprints = {record["provenance"]["post_initialization_rng_state_fingerprint"] for record in episodes}
    _expect(len(fingerprints) == 1, 'len(fingerprints) == 1')
    again = adapter.start_world(_config())
    _expect(
        again.gumas_rng_state == adapter.start_world(_config()).gumas_rng_state,
        "post-init GUMAS RNG state must be reproducible",
    )
    first = adapter.rng_fingerprint(again.gumas_rng_state, {"stub": 1})
    second = adapter.rng_fingerprint(again.gumas_rng_state, {"stub": 2})
    _expect(first != second, "fingerprint must change with the QSFE RNG state")


def test_evidence_never_names_a_hidden_path(stream_and_turns: tuple) -> None:
    _, turns = stream_and_turns
    for turn in turns:
        observation = turn.observation
        hidden = set(observation["hidden_state_paths"])
        named = {ref.split(":", 1)[1] for ref in observation["evidence_refs"]}
        _expect(hidden.isdisjoint(named), 'hidden.isdisjoint(named)')
        _expect(
            hidden | named == set(adapter.slice_leaf_paths(turn.world_state_before)),
            "hidden and visible paths must cover the slice",
        )
        _expect(
            all(path.startswith("/treaties") for path in hidden),
            'all(path.startswith("/treaties") for path in hidden)',
        )


def test_intervention_is_injected_once_and_recorded(stream_and_turns: tuple) -> None:
    _, turns = stream_and_turns
    injected = [turn for turn in turns if turn.intervention["intervention_type"] != adapter.NO_INTERVENTION_TYPE]
    _expect([turn.turn_index for turn in injected] == [5], '[turn.turn_index for turn in injected] == [5]')
    payloads = [event["payload"] for event in injected[0].events]
    _expect(
        any(p.get("event_id") == INTERVENTION.intervention_id and p.get("injected") for p in payloads),
        "injected intervention event must appear in the tick events",
    )
    _expect(turns[0].intervention == adapter.no_intervention(1), 'turns[0].intervention == adapter.no_intervention(1)')


def test_records_carry_no_wall_clock_except_created_at(episodes: list) -> None:
    for record in episodes:
        body = {key: value for key, value in record.items() if key != "created_at"}
        _expect("timestamp" not in adapter.canonical_json(body), '"timestamp" not in adapter.canonical_json(body)')


def test_content_hash_ignores_created_at(stream_and_turns: tuple, episodes: list) -> None:
    stream, turns = stream_and_turns
    later = adapter.build_episode(
        stream,
        turns[0],
        _epistemic(turns[0]),
        source_revisions=REVISIONS,
        created_at="2026-12-09T12:00:00Z",
        replay_classification="byte_stable",
        schema_validator=_is_valid,
    )
    _expect(
        later["content_hash"] == episodes[0]["content_hash"],
        'later["content_hash"] == episodes[0]["content_hash"]',
    )
    _expect(
        later["content_hash"] == adapter.episode_content_hash(later),
        'later["content_hash"] == adapter.episode_content_hash(later)',
    )


def test_schema_valid_is_false_without_a_validator(stream_and_turns: tuple) -> None:
    stream, turns = stream_and_turns
    record = adapter.build_episode(
        stream, turns[0], _epistemic(turns[0]), source_revisions=REVISIONS, created_at="2026-12-08T00:00:00Z"
    )
    _expect(record["validation"]["schema_valid"] is False, 'record["validation"]["schema_valid"] is False')


def test_slice_follows_d2_and_names_exclusions(episodes: list) -> None:
    before = episodes[0]["input"]["world_state_before"]
    _expect(
        set(before) == {"factions", "conflicts", "treaties"},
        'set(before) == {"factions", "conflicts", "treaties"}',
    )
    faction = next(iter(before["factions"].values()))
    _expect(set(faction) == set(adapter.FACTION_FIELDS), 'set(faction) == set(adapter.FACTION_FIELDS)')
    refs = episodes[0]["input"]["constraint_refs"]
    _expect("asm.slice.excluded:/leaders" in refs, '"asm.slice.excluded:/leaders" in refs')
    _expect("asm.slice.excluded:/v3_extension" in refs, '"asm.slice.excluded:/v3_extension" in refs')
    _expect("ASM-INV-014" in refs, '"ASM-INV-014" in refs')


def test_unsupported_surface_record_lists_world_gaps() -> None:
    record = json.loads(UNSUPPORTED.read_text(encoding="utf-8"))
    _expect(
        {gap["gap_id"] for gap in record["gaps"]} >= {"G-W1", "G-W2", "G-W3"},
        "gap record must list G-W1, G-W2 and G-W3",
    )
    _expect(
        record["adapter_version"] == adapter.ADAPTER_VERSION,
        'record["adapter_version"] == adapter.ADAPTER_VERSION',
    )
    _expect(record["engine_behaviour_changed"] is False, 'record["engine_behaviour_changed"] is False')


def _shock_config(severity: float) -> adapter.WorldRunConfig:
    shock = adapter.InterventionSpec(
        intervention_id="asm-001.shock.t01",
        turn=1,
        event_type=EventType.ECONOMIC_SHOCK,
        target_faction="velar_imperium",
        severity=severity,
    )
    return adapter.WorldRunConfig(
        world_seed=0,
        epistemic_seed=2201,
        intervention_seed=3301,
        serialization_seed=4401,
        mask=MASK,
        interventions=(shock,),
    )


def test_recorded_intervention_precision_is_the_injected_precision() -> None:
    low, high = _shock_config(0.6000001), _shock_config(0.6000004)
    _expect(low.config_hash() == high.config_hash(), "both severities round to the same recorded value")
    low_digests = [adapter.world_turn_digest(t) for t in adapter.iter_world_turns(adapter.start_world(low))]
    high_digests = [adapter.world_turn_digest(t) for t in adapter.iter_world_turns(adapter.start_world(high))]
    _expect(low_digests == high_digests, "equal config hashes must reproduce the same world trajectory")


def test_episode_key_differs_when_only_intervention_values_differ() -> None:
    mild, harsh = _shock_config(0.2), _shock_config(0.8)
    _expect(mild.config_hash() != harsh.config_hash(), "different severities must change the config hash")
    _expect(mild.episode_key(1) != harsh.episode_key(1), "distinct configs must not share episode keys")


def test_duplicate_intervention_turns_are_rejected() -> None:
    second = adapter.InterventionSpec(
        intervention_id="asm-001.shock.t05",
        turn=5,
        event_type=EventType.ECONOMIC_SHOCK,
        target_faction="velar_imperium",
    )
    with pytest.raises(ValueError, match="duplicate turns"):
        adapter.WorldRunConfig(
            world_seed=42,
            epistemic_seed=2201,
            intervention_seed=3301,
            serialization_seed=4401,
            mask=MASK,
            interventions=(INTERVENTION, second),
        )


def test_scenario_family_is_the_fixed_canonical_family(episodes: list) -> None:
    families = {record["scenario"]["scenario_family"] for record in episodes}
    _expect(families == {"gumas_canonical_v1"}, "scenario_family must stay gumas_canonical_v1 (receipt section 3)")
