"""ASM-002 world-state adapter: turn GUMAS advanced-engine ticks into ASM episode records."""

# Implements the ASM-002 field map in
# reports/analysis/aurora_llm/ASM_ADAPTER_DISCOVERY_RECEIPT__2026-12-07.md section 3
# against catalog/contracts/aurora_state_model_contract_v0_2.json and
# catalog/schemas/aurora_state_episode_v2.schema.json.
#
# Read-only over the engine: it drives the public API (init_scenario, inject_event,
# step) and reads state; it never changes engine behaviour. Authority is
# "simulation" and every record is promotion-ineligible (ASM authority_model).
#
# Decisions applied: D2 minimal world slice with a privileged-observer learner (the
# learner sees the whole slice in world_state_before; the evidence mask only limits
# what the epistemic teacher sees), D3 aggregate-only beliefs (the epistemic part is
# supplied by the QSFE export, not built here).

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterator, List, Optional, Protocol, Sequence, Tuple

import gumas_versions as versions
from engine_advanced import AdvancedTickResult, GUMASAdvancedEngine
from models import EventType, GUMASState, SimulationEvent

ADAPTER_VERSION = "asm-002-gumas-world-adapter/0.1.0"
EPISODE_SCHEMA_ID = "https://aurora.local/schemas/aurora_state_episode_v2.schema.json"
FLOAT_DP = 6
# Receipt section 3: one fixed world exists, so the family is constant until distinct families do (G-W1).
SCENARIO_FAMILY = "gumas_canonical_v1"
CONFIG_TAG_LEN = 12

# D2 slice for ASM-001. Leader internals and the v3 extension stay out and are
# named as excluded paths in constraint_refs so a later versioned slice can add them.
FACTION_FIELDS = (
    "military_strength",
    "economic_strength",
    "technology_level",
    "population_stability",
    "reputation",
    "trust_scores",
)
CONFLICT_FIELDS = ("phase", "stalemate_index", "deescalation_probability", "casualty_index", "turns_active")
TREATY_FIELDS = ("phase", "is_active", "enforcement_level")
EXCLUDED_PATHS = ("/leaders", "/v3_extension", "/factions/*/(non-slice fields)", "/conflicts/*/(non-slice fields)")
BOUNDED_FIELDS = ("military_strength", "economic_strength", "technology_level", "population_stability", "reputation")

NO_INTERVENTION_TYPE = "gumas.none"
PROMOTION_REASON = "simulation authority; ineligible by default (ASM authority_model)"


# --------------------------------------------------------------------------- canonical form


def _round_float(value: float) -> float:
    rounded = round(value, FLOAT_DP)
    return 0.0 if rounded == 0 else rounded


def round_floats(value: Any) -> Any:
    """Return value with every float rounded to FLOAT_DP places, recursively."""
    if isinstance(value, float):
        return _round_float(value)
    if isinstance(value, dict):
        return {str(key): round_floats(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [round_floats(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    """Serialize value as timestamp-free canonical JSON (sorted keys, compact, UTF-8 text)."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def sha256_ref(value: Any) -> str:
    """Return the sha256:<hex> digest of the canonical JSON of value."""
    return "sha256:" + hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def episode_content_hash(record: Dict[str, Any]) -> str:
    """Return the v2 episode content_hash: canonical hash without created_at and content_hash."""
    body = {key: value for key, value in record.items() if key not in ("created_at", "content_hash")}
    return sha256_ref(body)


def pointer_token(key: str) -> str:
    """Escape one JSON Pointer reference token (RFC 6901)."""
    return str(key).replace("~", "~0").replace("/", "~1")


# --------------------------------------------------------------------------- world slice


def _pick(entity: Dict[str, Any], fields: Sequence[str]) -> Dict[str, Any]:
    return {name: entity[name] for name in fields}


def world_slice(state: GUMASState) -> Dict[str, Any]:
    """Return the D2 world slice of a GUMAS state, keyed by stable ids, floats at 6 dp."""
    snapshot = {
        "factions": {fid: _pick(f.to_dict(), FACTION_FIELDS) for fid, f in state.factions.items()},
        "conflicts": {cid: _pick(c.to_dict(), CONFLICT_FIELDS) for cid, c in state.conflicts.items()},
        "treaties": {tid: _pick(t.to_dict(), TREATY_FIELDS) for tid, t in state.treaties.items()},
    }
    return round_floats(snapshot)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _leaf_delta(path: str, before: Any, after: Any) -> Optional[Dict[str, Any]]:
    if before == after:
        return None
    if _is_number(before) and _is_number(after):
        return {"op": "increment", "path": path, "value": round_floats(float(after) - float(before))}
    return {"op": "set", "path": path, "value": after}


def diff_slice(before: Dict[str, Any], after: Dict[str, Any], prefix: str = "") -> List[Dict[str, Any]]:
    """Return snapshot-diff ops (increment/set/add/remove) from before to after, in sorted key order."""
    ops: List[Dict[str, Any]] = []
    for key in sorted(set(before) | set(after)):
        path = f"{prefix}/{pointer_token(key)}"
        if key not in before:
            ops.append({"op": "add", "path": path, "value": after[key]})
        elif key not in after:
            ops.append({"op": "remove", "path": path})
        elif isinstance(before[key], dict) and isinstance(after[key], dict):
            ops.extend(diff_slice(before[key], after[key], path))
        else:
            leaf = _leaf_delta(path, before[key], after[key])
            if leaf is not None:
                ops.append(leaf)
    return ops


def slice_leaf_paths(snapshot: Dict[str, Any], prefix: str = "") -> List[str]:
    """Return every leaf JSON Pointer path of a slice, sorted."""
    paths: List[str] = []
    for key in sorted(snapshot):
        path = f"{prefix}/{pointer_token(key)}"
        value = snapshot[key]
        if isinstance(value, dict) and value:
            paths.extend(slice_leaf_paths(value, path))
        else:
            paths.append(path)
    return paths


def bound_violations(snapshot: Dict[str, Any]) -> List[str]:
    """Return slice-bound violations ([0,1] on strength, stability, reputation and trust fields)."""
    problems: List[str] = []
    for fid, faction in sorted(snapshot.get("factions", {}).items()):
        values = [(name, faction[name]) for name in BOUNDED_FIELDS]
        values += [(f"trust_scores/{other}", score) for other, score in sorted(faction["trust_scores"].items())]
        problems += [f"/factions/{fid}/{name} = {value} outside [0,1]" for name, value in values if not 0 <= value <= 1]
    return problems


# --------------------------------------------------------------------------- observation mask


@dataclass(frozen=True)
class EvidenceMask:
    """Evidence mask: which slice subtrees the epistemic teacher may see (D2)."""

    mask_id: str
    visible_prefixes: Tuple[str, ...]

    def is_visible(self, path: str) -> bool:
        """Return True when path is inside a visible prefix."""
        return any(path == prefix or path.startswith(prefix + "/") for prefix in self.visible_prefixes)


def _filter_visible(snapshot: Dict[str, Any], mask: EvidenceMask, prefix: str = "") -> Dict[str, Any]:
    visible: Dict[str, Any] = {}
    for key in sorted(snapshot):
        path = f"{prefix}/{pointer_token(key)}"
        value = snapshot[key]
        if mask.is_visible(path):
            visible[key] = value
        elif isinstance(value, dict):
            nested = _filter_visible(value, mask, path)
            if nested:
                visible[key] = nested
    return visible


def observation_view(snapshot: Dict[str, Any], mask: EvidenceMask) -> Dict[str, Any]:
    """Return the episode observation_view plus hidden paths for the epistemic trace."""
    visible_state = _filter_visible(snapshot, mask)
    leaves = slice_leaf_paths(snapshot)
    visible_leaves = [path for path in leaves if mask.is_visible(path)]
    return {
        "mask_id": mask.mask_id,
        "visible_state": visible_state,
        "evidence_refs": [f"asm.evidence.{mask.mask_id}:{path}" for path in visible_leaves],
        "hidden_state_paths": [path for path in leaves if not mask.is_visible(path)],
    }


# --------------------------------------------------------------------------- seeds and RNG


def realized_world_seed(engine: GUMASAdvancedEngine, requested: int) -> Tuple[int, str, str]:
    """Return (realized seed, consistency, detail) for the world seed; gap G-W2."""
    state_seed = engine.get_state().seed
    constructor_seed = engine._seed  # noqa: SLF001 - read-only; init_scenario(state=...) reseeds from state.seed
    matched = requested == constructor_seed == state_seed
    detail = f"world requested={requested} constructor={constructor_seed} state.seed={state_seed}"
    return state_seed, ("matched" if matched else "mismatch"), detail


def gumas_rng_state(engine: GUMASAdvancedEngine) -> str:
    """Return repr of the single shared GUMAS RNG state (base phases and every v3 phase); gap G-W3."""
    return repr(engine._rng.getstate())  # noqa: SLF001 - read-only accessor, no engine change


def rng_fingerprint(gumas_state_repr: str, qsfe_state: Any) -> str:
    """Return the post-initialization RNG fingerprint over the GUMAS and QSFE RNG states."""
    return sha256_ref({"gumas_world_rng": gumas_state_repr, "qsfe_noise_rng": qsfe_state})


# --------------------------------------------------------------------------- events


def _base_event(event: SimulationEvent) -> Tuple[str, Dict[str, Any]]:
    return f"gumas.{event.event_type.value}", round_floats(event.to_dict())


def tick_events(result: AdvancedTickResult, episode_key: str) -> List[Dict[str, Any]]:
    """Map one tick's events to ASM events in engine order (processed, generated, v3)."""
    base = result.base_result
    pairs = [_base_event(event) for event in base.events_processed + base.events_generated]
    pairs += [(f"gumas.v3.{event.get('type', 'UNKNOWN')}", round_floats(event)) for event in result.v3_result.v3_events]
    return [
        {"event_id": f"asm.event.{episode_key}.{index:03d}", "event_type": event_type, "payload": payload}
        for index, (event_type, payload) in enumerate(pairs)
    ]


# --------------------------------------------------------------------------- generation


@dataclass(frozen=True)
class InterventionSpec:
    """One injected SimulationEvent: the single ASM-001 intervention family."""

    intervention_id: str
    turn: int
    event_type: EventType
    source_faction: Optional[str] = None
    target_faction: Optional[str] = None
    severity: float = 0.5
    parameters: Dict[str, Any] = field(default_factory=dict)

    def as_record(self) -> Dict[str, Any]:
        """Return the episode input.intervention object."""
        payload = {
            "turn": self.turn,
            "source_faction": self.source_faction,
            "target_faction": self.target_faction,
            "severity": self.severity,
            "parameters": dict(self.parameters),
        }
        return {
            "intervention_id": self.intervention_id,
            "intervention_type": f"gumas.{self.event_type.value}",
            "payload": round_floats(payload),
        }

    def as_event(self) -> SimulationEvent:
        """Return the injected SimulationEvent, with the same 6 dp values the record and config hash carry."""
        return SimulationEvent(
            event_id=self.intervention_id,
            event_type=self.event_type,
            turn=self.turn,
            source_faction=self.source_faction,
            target_faction=self.target_faction,
            parameters=round_floats(dict(self.parameters)),
            severity=round_floats(self.severity),
            description=f"ASM intervention {self.intervention_id}",
        )


def no_intervention(turn: int) -> Dict[str, Any]:
    """Return the explicit no-op intervention record for a turn without an injected event."""
    return {"intervention_id": f"none.t{turn:02d}", "intervention_type": NO_INTERVENTION_TYPE, "payload": {}}


class ScenarioFamily(Protocol):
    """A compiled scenario family (ASM-002A): its id, its parameter record and its state builder."""

    family_id: str

    def record(self) -> Dict[str, Any]:
        """Return the canonical parameters of this family, which enter config_hash."""

    def build_state(self, seed: int) -> GUMASState:
        """Return the initial GUMAS state for this family."""


@dataclass(frozen=True)
class WorldRunConfig:
    """Resolved generator config for one world stream."""

    world_seed: int
    epistemic_seed: int
    intervention_seed: int
    serialization_seed: int
    mask: EvidenceMask
    total_turns: int = 20
    scenario_id: str = "gumas_canonical_v1"
    interventions: Tuple[InterventionSpec, ...] = ()
    # ASM-002A: None keeps the canonical scenario and the ASM-001 config hashes unchanged.
    family: Optional[ScenarioFamily] = None
    # The plain engine, which made every sealed asm dataset, keeps its config hashes unchanged.
    gumas_version: str = versions.PLAIN

    @property
    def scenario_family(self) -> str:
        """Return the scenario family id recorded on every episode."""
        return SCENARIO_FAMILY if self.family is None else self.family.family_id

    def seed_bundle(self) -> Dict[str, int]:
        """Return the requested seed bundle."""
        return {
            "world": self.world_seed,
            "epistemic": self.epistemic_seed,
            "intervention": self.intervention_seed,
            "serialization": self.serialization_seed,
        }

    def config_hash(self) -> str:
        """Return the sha256 of the canonical resolved config."""
        interventions = [spec.as_record() for spec in self.interventions]
        body: Dict[str, Any] = {
            "adapter": ADAPTER_VERSION,
            "scenario_id": self.scenario_id,
            "total_turns": self.total_turns,
            "mask": {"mask_id": self.mask.mask_id, "visible_prefixes": list(self.mask.visible_prefixes)},
            "interventions": interventions,
            "seed_bundle": self.seed_bundle(),
        }
        if self.family is not None:
            body["scenario_family"] = self.family.record()
        if self.gumas_version != versions.PLAIN:
            body["gumas_version"] = self.gumas_version
        return sha256_ref(body)

    def __post_init__(self) -> None:
        """Reject configs the stream cannot execute as written (one intervention per turn)."""
        turns = [spec.turn for spec in self.interventions]
        duplicates = sorted({turn for turn in turns if turns.count(turn) > 1})
        if duplicates:
            raise ValueError(f"at most one intervention per turn; duplicate turns {duplicates}")

    def episode_key(self, turn: int) -> str:
        """Return the episode key shared by the episode and its trace, unique per resolved config."""
        # Receipt section 3 key plus a config-hash segment, so runs that differ only in
        # intervention values never reuse episode, event or trace ids.
        config_tag = self.config_hash()[len("sha256:"):][:CONFIG_TAG_LEN]
        return (
            f"{self.scenario_id}.w{self.world_seed}.e{self.epistemic_seed}."
            f"{self.mask.mask_id}.c{config_tag}.t{turn:02d}"
        )


@dataclass
class WorldTurn:
    """World-side content of one episode record (one turn)."""

    turn_index: int
    episode_key: str
    world_state_before: Dict[str, Any]
    world_state_after: Dict[str, Any]
    state_delta: List[Dict[str, Any]]
    events: List[Dict[str, Any]]
    intervention: Dict[str, Any]
    observation: Dict[str, Any]
    constraint_violations: List[str]


@dataclass
class WorldStream:
    """A started world stream: engine, seed check and RNG state after initialization."""

    config: WorldRunConfig
    engine: GUMASAdvancedEngine
    state: GUMASState
    realized_world_seed: int
    seed_consistency: str
    seed_detail: str
    gumas_rng_state: str
    generator_versions: Dict[str, str]


def start_world(config: WorldRunConfig) -> WorldStream:
    """Initialize the advanced engine for a config and record seeds and RNG state."""
    engine = versions.engine_class(config.gumas_version)(seed=config.world_seed)
    initial = None if config.family is None else config.family.build_state(config.world_seed)
    state = engine.init_scenario(state=initial, scenario_id=config.scenario_id)
    seed, consistency, detail = realized_world_seed(engine, config.world_seed)
    recorded = {
        "gumas_state": state.version,
        "gumas_anchor": state.anchor,
        "gumas_engine": versions.ENGINE_NAMES[config.gumas_version],
        "asm_world_adapter": ADAPTER_VERSION,
    }
    return WorldStream(config, engine, state, seed, consistency, detail, gumas_rng_state(engine), recorded)


def iter_world_turns(stream: WorldStream) -> Iterator[WorldTurn]:
    """Step the engine total_turns times and yield the world part of each episode record."""
    by_turn = {spec.turn: spec for spec in stream.config.interventions}
    for _ in range(stream.config.total_turns):
        upcoming = stream.state.turn + 1
        spec = by_turn.get(upcoming)
        if spec is not None:
            stream.engine.inject_event(spec.as_event())
        before = world_slice(stream.state)
        result = stream.engine.step()
        after = world_slice(stream.engine.get_state())
        key = stream.config.episode_key(result.turn)
        observation = observation_view(before, stream.config.mask)
        yield WorldTurn(
            turn_index=result.turn,
            episode_key=key,
            world_state_before=before,
            world_state_after=after,
            state_delta=diff_slice(before, after),
            events=tick_events(result, key),
            intervention=spec.as_record() if spec is not None else no_intervention(upcoming),
            observation=observation,
            constraint_violations=bound_violations(before) + bound_violations(after),
        )


# --------------------------------------------------------------------------- episode assembly


@dataclass(frozen=True)
class EpistemicPart:
    """Epistemic content of an episode, supplied by the QSFE export (ASM-003), not by this adapter."""

    trace_id: str
    belief_delta_summary: Dict[str, float]
    probability_targets: Tuple[Dict[str, Any], ...]
    realized_epistemic_seed: int
    qsfe_rng_state: Any
    qsfe_version: str


def _constraint_refs() -> List[str]:
    refs = [f"ASM-INV-{number:03d}" for number in range(1, 15)]
    refs += [f"asm.slice.bound:[0,1]:/factions/*/{name}" for name in BOUNDED_FIELDS]
    refs += ["asm.slice.bound:[0,1]:/factions/*/trust_scores/*"]
    refs += [f"asm.slice.excluded:{path}" for path in EXCLUDED_PATHS]
    return refs


def _provenance(stream: WorldStream, epistemic: EpistemicPart, source_revisions: Dict[str, str]) -> Dict[str, Any]:
    realized = dict(stream.config.seed_bundle(), world=stream.realized_world_seed)
    realized["epistemic"] = epistemic.realized_epistemic_seed
    versions = dict(stream.generator_versions, qsfe=epistemic.qsfe_version)
    return {
        "source_revisions": dict(source_revisions),
        "generator_versions": versions,
        "config_hash": stream.config.config_hash(),
        "requested_seed_bundle": stream.config.seed_bundle(),
        "realized_seed_bundle": realized,
        "post_initialization_rng_state_fingerprint": rng_fingerprint(stream.gumas_rng_state, epistemic.qsfe_rng_state),
    }


def _seed_validation(stream: WorldStream, provenance: Dict[str, Any]) -> Tuple[str, str]:
    requested, realized = provenance["requested_seed_bundle"], provenance["realized_seed_bundle"]
    consistency = stream.seed_consistency if requested == realized else "mismatch"
    scopes = ", ".join(f"{scope} {requested[scope]}->{realized[scope]}" for scope in sorted(requested))
    return consistency, f"{stream.seed_detail}; bundle {scopes}"


def _scenario_section(stream: WorldStream, turn: WorldTurn) -> Dict[str, Any]:
    return {
        "scenario_id": stream.state.scenario_id,
        "scenario_version": stream.state.version,
        "scenario_family": stream.config.scenario_family,
        "turn_index": turn.turn_index,
        "total_turns": stream.config.total_turns,
    }


def _input_section(turn: WorldTurn) -> Dict[str, Any]:
    return {
        "world_state_before": turn.world_state_before,
        "intervention": turn.intervention,
        "observation_view": {key: turn.observation[key] for key in ("mask_id", "visible_state", "evidence_refs")},
        "constraint_refs": _constraint_refs(),
    }


def _teacher_section(turn: WorldTurn, epistemic: EpistemicPart) -> Dict[str, Any]:
    return {
        "world_state_after": turn.world_state_after,
        "state_delta": turn.state_delta,
        "events": turn.events,
        "epistemic_trace_ref": epistemic.trace_id,
    }


def _targets_section(turn: WorldTurn, epistemic: EpistemicPart) -> Dict[str, Any]:
    return {
        "state_delta": turn.state_delta,
        "event_labels": sorted({event["event_type"] for event in turn.events}),
        "belief_delta_summary": dict(sorted(epistemic.belief_delta_summary.items())),
        "probability_targets": [dict(item) for item in epistemic.probability_targets],
    }


def build_episode(
    stream: WorldStream,
    turn: WorldTurn,
    epistemic: EpistemicPart,
    *,
    source_revisions: Dict[str, str],
    created_at: str,
    replay_classification: str = "not_run",
    schema_validator: Optional[Callable[[Dict[str, Any]], bool]] = None,
) -> Dict[str, Any]:
    """Assemble a v2 episode record from the world turn and the supplied epistemic part."""
    # schema_valid is only true when a validator ran; without one the record says so.
    provenance = _provenance(stream, epistemic, source_revisions)
    consistency, detail = _seed_validation(stream, provenance)
    record: Dict[str, Any] = {
        "schema_version": 2,
        "record_type": "aurora_state_episode",
        "episode_id": f"asm.episode.{turn.episode_key}",
        "authority": "simulation",
        "classification": "internal_simulation",
        "created_at": created_at,
        "content_hash": "",
        "provenance": provenance,
        "scenario": _scenario_section(stream, turn),
        "input": _input_section(turn),
        "teacher": _teacher_section(turn, epistemic),
        "targets": _targets_section(turn, epistemic),
        "validation": {
            "schema_valid": False,
            "replay_classification": replay_classification,
            "seed_consistency": consistency,
            "seed_validation_detail": detail,
            "constraint_violations": list(turn.constraint_violations),
            "validator_refs": [EPISODE_SCHEMA_ID, ADAPTER_VERSION],
        },
        "promotion": {"eligible": False, "reason": PROMOTION_REASON},
    }
    record["content_hash"] = episode_content_hash(record)
    if schema_validator is not None and schema_validator(record):
        record["validation"]["schema_valid"] = True
        record["content_hash"] = episode_content_hash(record)
    return record


# --------------------------------------------------------------------------- replay


def world_turn_digest(turn: WorldTurn) -> str:
    """Return the canonical hash of a world turn (no wall-clock field is part of it)."""
    return sha256_ref(
        {
            "turn_index": turn.turn_index,
            "episode_key": turn.episode_key,
            "before": turn.world_state_before,
            "after": turn.world_state_after,
            "delta": turn.state_delta,
            "events": turn.events,
            "intervention": turn.intervention,
            "observation": turn.observation,
        }
    )


def classify_world_replay(config: WorldRunConfig) -> str:
    """Run the world stream twice on fresh engines and return byte_stable or nondeterministic."""
    first = [world_turn_digest(turn) for turn in iter_world_turns(start_world(config))]
    second = [world_turn_digest(turn) for turn in iter_world_turns(start_world(config))]
    return "byte_stable" if first == second else "nondeterministic"
