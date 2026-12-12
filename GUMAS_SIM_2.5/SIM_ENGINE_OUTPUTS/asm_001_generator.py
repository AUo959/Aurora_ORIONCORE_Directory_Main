"""ASM dataset generator: ASM-001 and multi-family grids, manifest, replay and validation receipts, G1.5, G2."""

# System spec section 16: one 20-turn scenario, one intervention family, three evidence
# masks, two world seeds and two epistemic seeds -> 12 governed episodes (240 turn records).
# Outputs:
#   <out>/episodes.jsonl, <out>/traces.jsonl     data shards (internal; never committed)
#   <out>/dataset_manifest.json                  aurora_dataset_manifest v2
#   <out>/teacher_sufficiency_report.json        aurora_teacher_sufficiency_report v2 (G1.5)
#   <out>/generation_receipt.json                replay + validation receipt
# The manifest, report and receipt are small and are committed under
# reports/analysis/aurora_llm/asm_001/. The shards go to the owner-chosen data home
# (~/dev/aurora-asm-data/, training-readiness TR-10).
#
# Grid "asm-002a" adds the ASM-002A scenario families (asm_scenario_families.py, generator
# choices, not canon) to the same seeds, masks and intervention, so G1.5 diversity and the G2
# family-grouped split can be measured. Its receipts go under reports/analysis/aurora_llm/asm_002a/.
#
# This module trains nothing (spec section 16 MUST NOT) and writes no QGIA ledger.
# G1.5 thresholds below are predeclared: they are fixed in code before the report is
# generated and may only change in a reviewed commit that says why.

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import asm_qsfe_bridge as bridge
import asm_world_adapter as adapter

GENERATOR_VERSION = "asm-001-generator/0.1.0"
WORLD_SEEDS = (42, 1042)
EPISTEMIC_SEEDS = (2201, 2202)
INTERVENTION_SEED = 3301
SERIALIZATION_SEED = 4401
TURNS = 20

# Predeclared G1.5 thresholds (implementation plan Phase 3: fixed before evaluation).
MIN_CONDITIONAL_ENTROPY_BITS = 0.05
MIN_MEANINGFUL_SPREAD = 0.02
MIN_EFFECTIVE_FAMILIES = 2
MACRO_FIELDS = ("military_strength", "economic_strength", "population_stability", "reputation")
SPREAD_METRIC = "mean_over_faction_macro_fields_of_range_across_unique_world_streams"
DEDUP_METHOD = "canonical_world_transition_signature (before, delta, event types) then distinct scenario_family"
SPLITS = ("train", "validation", "test")


@dataclass(frozen=True)
class GridSpec:
    """One dataset grid: id, version, scenario families and the held-out split per family."""

    name: str
    version: str
    families: Tuple[Optional[adapter.ScenarioFamily], ...]
    split_by_family: Tuple[Tuple[str, str], ...] = ()

    @property
    def dataset_id(self) -> str:
        """Return the manifest dataset id."""
        return f"asm.dataset.{self.name}"

    @property
    def receipt_dir(self) -> str:
        """Return the committed receipt directory."""
        return f"reports/analysis/aurora_llm/{self.name.replace('-', '_')}"

    def family_ids(self) -> List[str]:
        """Return the family ids in grid order."""
        return [adapter.SCENARIO_FAMILY if f is None else f.family_id for f in self.families]


ASM_001 = GridSpec("asm-001", "0.1.0", (None,))

Pair = Tuple[Dict[str, Any], Dict[str, Any]]


# --------------------------------------------------------------------------- grid


def _config(family: Optional[adapter.ScenarioFamily], world: int, epistemic: int, mask: Any) -> adapter.WorldRunConfig:
    return adapter.WorldRunConfig(
        world_seed=world,
        epistemic_seed=epistemic,
        intervention_seed=INTERVENTION_SEED,
        serialization_seed=SERIALIZATION_SEED,
        mask=mask,
        scenario_id=adapter.SCENARIO_FAMILY if family is None else family.family_id,
        interventions=(bridge.ASM_001_INTERVENTION,),
        family=family,
    )


def grid_configs(spec: GridSpec = ASM_001) -> List[adapter.WorldRunConfig]:
    """Return the grid's stream configs in a fixed order (family, world, epistemic, mask)."""
    return [
        _config(family, world, epistemic, mask)
        for family in spec.families
        for world in WORLD_SEEDS
        for epistemic in EPISTEMIC_SEEDS
        for mask in bridge.ASM_001_MASKS
    ]


def grid_hash(spec: GridSpec = ASM_001) -> str:
    """Return the sha256 ref of the generator grid (seeds, masks, intervention, thresholds, families)."""
    body: Dict[str, Any] = {
        "generator": GENERATOR_VERSION,
        "world_seeds": list(WORLD_SEEDS),
        "epistemic_seeds": list(EPISTEMIC_SEEDS),
        "intervention_seed": INTERVENTION_SEED,
        "serialization_seed": SERIALIZATION_SEED,
        "masks": [[m.mask_id, list(m.visible_prefixes)] for m in bridge.ASM_001_MASKS],
        "intervention": bridge.ASM_001_INTERVENTION.as_record(),
        "thresholds": [MIN_CONDITIONAL_ENTROPY_BITS, MIN_MEANINGFUL_SPREAD, MIN_EFFECTIVE_FAMILIES],
    }
    if spec.families != (None,):
        body["families"] = [None if f is None else f.record() for f in spec.families]
        body["split_by_family"] = [list(item) for item in spec.split_by_family]
    return adapter.sha256_ref(body)


@dataclass(frozen=True)
class StreamResult:
    """One classified stream of the grid."""

    config: adapter.WorldRunConfig
    classification: str
    pairs: List[Pair]


def generate_grid(api: bridge.QsfeApi, options: bridge.StreamOptions, spec: GridSpec = ASM_001) -> List[StreamResult]:
    """Generate and replay-classify every grid stream."""
    results = []
    for config in grid_configs(spec):
        classification, pairs = bridge.generate_classified_stream(config, api, options)
        results.append(StreamResult(config, classification, pairs))
    return results


# --------------------------------------------------------------------------- G1.5 measurements


def _binary_entropy(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def _conditional_entropy(pairs: Sequence[Tuple[bool, bool]]) -> float:
    total = len(pairs)
    entropy = 0.0
    for previous in (False, True):
        following = [now for prev, now in pairs if prev == previous]
        if following:
            entropy += len(following) / total * _binary_entropy(sum(following) / len(following))
    return entropy


def _label_entropies(label: str, streams: Sequence[Sequence[List[str]]]) -> Tuple[float, float]:
    presence = [[label in labels for labels in stream] for stream in streams]
    flat = [bit for stream in presence for bit in stream]
    transitions = [(s[i - 1], s[i]) for s in presence for i in range(1, len(s))]
    return _binary_entropy(sum(flat) / len(flat)), _conditional_entropy(transitions)


def _vocabulary(streams: Sequence[Sequence[List[str]]]) -> List[str]:
    return sorted({label for stream in streams for labels in stream for label in labels})


def event_information(streams: Sequence[Sequence[List[str]]]) -> Dict[str, Any]:
    """Return per-atom joint and previous-turn conditional entropy of event-type presence."""
    vocabulary = _vocabulary(streams)
    if not vocabulary:
        return {"atom_count": None, "distinct_event_type_count": None, "joint": None, "conditional": None}
    entropies = [_label_entropies(label, streams) for label in vocabulary]
    return {
        "atom_count": len(vocabulary) * sum(map(len, streams)),
        "distinct_event_type_count": len(vocabulary),
        "joint": round(sum(j for j, _ in entropies) / len(entropies), 6),
        "conditional": round(sum(c for _, c in entropies) / len(entropies), 6),
    }


def macro_vector(world_state: Dict[str, Any]) -> List[float]:
    """Return the faction-mean of each macro field of a world slice."""
    factions = list(world_state["factions"].values())
    return [sum(f[name] for f in factions) / len(factions) for name in MACRO_FIELDS]


def trajectory_spread(streams: Sequence[Sequence[Dict[str, Any]]]) -> List[Dict[str, Any]]:
    """Return per-turn spread: mean over macro fields of the range across streams."""
    observations = []
    for turn in range(min(len(stream) for stream in streams)):
        vectors = [macro_vector(stream[turn]) for stream in streams]
        ranges = [max(column) - min(column) for column in zip(*vectors)]
        observations.append({"turn": turn + 1, "spread": round(sum(ranges) / len(ranges), 6)})
    return observations


def world_signature(episodes: Sequence[Dict[str, Any]]) -> str:
    """Return the canonical world-transition signature of one stream (before, delta, event types)."""
    return adapter.sha256_ref(
        [
            [e["input"]["world_state_before"], e["teacher"]["state_delta"], e["targets"]["event_labels"]]
            for e in episodes
        ]
    )


def unique_world_streams(results: Sequence[StreamResult]) -> List[List[Dict[str, Any]]]:
    """Return the distinct world trajectories (masks and epistemic seeds do not change the world)."""
    seen: Dict[str, List[Dict[str, Any]]] = {}
    for result in results:
        episodes = [episode for episode, _ in result.pairs]
        seen.setdefault(world_signature(episodes), episodes)
    return list(seen.values())


def family_signatures(results: Sequence[StreamResult]) -> Dict[str, frozenset]:
    """Return scenario_family -> the set of its world-transition signatures."""
    by_family: Dict[str, set] = {}
    for result in results:
        by_family.setdefault(result.config.scenario_family, set()).add(
            world_signature([episode for episode, _ in result.pairs])
        )
    return {family: frozenset(signatures) for family, signatures in by_family.items()}


def effective_family_count(results: Sequence[StreamResult]) -> int:
    """Return the number of families left after merging families with identical transition signatures."""
    return len(set(family_signatures(results).values()))


def _status(value: Optional[float], threshold: float) -> str:
    return "failed" if value is None or value < threshold else "passed"


def _diversity(results: Sequence[StreamResult]) -> Dict[str, Any]:
    declared = sorted({e["scenario"]["scenario_family"] for r in results for e, _ in r.pairs})
    effective = effective_family_count(results)
    return {
        "declared_family_count": len(declared),
        "effective_family_count": effective,
        "dedup_method": DEDUP_METHOD,
        "minimum_effective_family_count": MIN_EFFECTIVE_FAMILIES,
        "status": _status(effective, MIN_EFFECTIVE_FAMILIES),
    }


def _event_section(worlds: Sequence[List[Dict[str, Any]]]) -> Dict[str, Any]:
    info = event_information([[e["targets"]["event_labels"] for e in stream] for stream in worlds])
    return {
        "atom_count": info["atom_count"],
        "distinct_event_type_count": info["distinct_event_type_count"],
        "joint_entropy_bits_per_atom": info["joint"],
        "conditional_entropy_bits_per_atom": info["conditional"],
        "conditioning": "previous_turn",
        "baseline": "copy_previous_turn",
        "minimum_conditional_entropy_bits": MIN_CONDITIONAL_ENTROPY_BITS,
        "status": _status(info["conditional"], MIN_CONDITIONAL_ENTROPY_BITS),
    }


def _spread_section(worlds: Sequence[List[Dict[str, Any]]]) -> Dict[str, Any]:
    afters = [[e["teacher"]["world_state_after"] for e in stream] for stream in worlds]
    observations = trajectory_spread(afters)
    peak = max((item["spread"] for item in observations), default=None)
    return {
        "metric": SPREAD_METRIC,
        "observations": observations,
        "minimum_meaningful_spread": MIN_MEANINGFUL_SPREAD,
        "status": _status(peak, MIN_MEANINGFUL_SPREAD),
    }


def _report_limitations(spec: GridSpec, worlds: Sequence[List[Dict[str, Any]]]) -> List[str]:
    notes = [f"Unique world trajectories measured: {len(worlds)} (masks and epistemic seeds do not change the world)."]
    if spec.families == (None,):
        notes.append("ASM-001 has one scenario family by design; diversity routes to the ASM-002A compiler.")
    else:
        notes.append("Non-canonical families are ASM-002A generator choices (knob positions), not canon.")
    return notes


def teacher_report(results: Sequence[StreamResult], created_at: str, spec: GridSpec = ASM_001) -> Dict[str, Any]:
    """Return the G1.5 teacher-sufficiency report (schema v2) for the grid."""
    worlds = unique_world_streams(results)
    sections = {
        "event_information": _event_section(worlds),
        "trajectory_spread": _spread_section(worlds),
        "scenario_diversity": _diversity(results),
    }
    passed = all(section["status"] == "passed" for section in sections.values())
    return {
        "schema_version": 2,
        "record_type": "aurora_teacher_sufficiency_report",
        "report_id": f"asm.teacher-sufficiency.{spec.name}.{spec.version}",
        "authority": "simulation",
        "classification": "internal_simulation",
        "created_at": created_at,
        "source": {
            "dataset_id": spec.dataset_id,
            "generator_refs": [GENERATOR_VERSION, bridge.BRIDGE_VERSION, adapter.ADAPTER_VERSION],
            "measurement_window": {"turn_start": 0, "turn_end": TURNS},
        },
        "planned_generation_grid": {
            "world_seeds": list(WORLD_SEEDS),
            "scenario_parameter_sets": [f"{family_id}.default" for family_id in spec.family_ids()],
            "horizons": [TURNS],
        },
        **sections,
        "gate": {
            "id": "G1.5",
            "name": "teacher_sufficiency",
            "status": "passed" if passed else "failed",
            "required_before": "repo_local_adapter_expansion_or_training",
            "evidence_refs": ["GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_001_generator.py"],
        },
        "known_limitations": _report_limitations(spec, worlds),
        "promotion": {"eligible": False, "reason": adapter.PROMOTION_REASON},
    }


# --------------------------------------------------------------------------- shards and validation


def write_jsonl(path: Path, records: Iterable[Dict[str, Any]]) -> Tuple[str, int]:
    """Write canonical JSON lines and return (sha256 hex, record count)."""
    digest = hashlib.sha256()
    count = 0
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            line = adapter.canonical_json(record) + "\n"
            handle.write(line)
            digest.update(line.encode("utf-8"))
            count += 1
    return digest.hexdigest(), count


def _validity_counts(pairs: Sequence[Pair]) -> Dict[str, int]:
    return {
        "episodes_schema_valid": sum(1 for e, _ in pairs if e["validation"]["schema_valid"]),
        "traces_schema_valid": sum(1 for _, t in pairs if t["validation"]["schema_valid"]),
        "seed_consistency_matched": sum(1 for e, _ in pairs if e["validation"]["seed_consistency"] == "matched"),
    }


def stream_summary(result: StreamResult, semantic: Any) -> Dict[str, Any]:
    """Summarize one stream: validity, replay class, semantic rejections and its digest."""
    rejections = [r.to_dict() for e, t in result.pairs for r in semantic.validate_episode(e, t)]
    return {
        "episode_key_prefix": result.config.episode_key(1).rsplit(".", 1)[0],
        "world_seed": result.config.world_seed,
        "epistemic_seed": result.config.epistemic_seed,
        "mask_id": result.config.mask.mask_id,
        "turns": len(result.pairs),
        "replay_classification": result.classification,
        **_validity_counts(result.pairs),
        "semantic_rejections": rejections,
        "stream_digest": adapter.sha256_ref(bridge.stream_digest(result.pairs)),
    }


def epistemic_signal(results: Sequence[StreamResult]) -> Dict[str, Any]:
    """Return the spread of the epistemic targets across the grid (input to G1.5 notes)."""
    means = [e["targets"]["belief_delta_summary"]["all.belief_mean_delta"] for r in results for e, _ in r.pairs]
    tier1 = [
        t["probability"]
        for r in results
        for e, _ in r.pairs
        for t in e["targets"]["probability_targets"]
        if t["target_id"].startswith("qsfe.tier1.")
    ]
    return {
        "all_belief_mean_delta_range": [min(means), max(means)],
        "tier1_probability_range": [min(tier1), max(tier1)] if tier1 else None,
        "distinct_tier1_probabilities": len(set(tier1)),
    }


# --------------------------------------------------------------------------- manifest


def _source_repositories(revisions: Dict[str, str]) -> List[Dict[str, str]]:
    # The generator does not reach GitHub, so the head revision is recorded as unverified.
    return [
        {"repo": repo, "inspected_revision": sha, "github_head_revision": sha, "relation": "github_unverified"}
        for repo, sha in sorted(revisions.items())
    ]


def records_valid(summary: Dict[str, Any]) -> bool:
    """Return True when every record of a stream is schema-valid, seed-matched and semantically clean."""
    counts = (summary["episodes_schema_valid"], summary["traces_schema_valid"], summary["seed_consistency_matched"])
    return all(count == summary["turns"] for count in counts) and not summary["semantic_rejections"]


def _signature_splits(results: Sequence[StreamResult], split_of: Dict[str, str]) -> Dict[str, set]:
    signatures: Dict[str, set] = {}
    for result in results:
        split = split_of.get(result.config.scenario_family, "unassigned")
        signatures.setdefault(world_signature([e for e, _ in result.pairs]), set()).add(split)
    return signatures


def _leakage(results: Sequence[StreamResult], split_of: Dict[str, str], families: List[str]) -> Dict[str, Any]:
    shared = [sig for sig, splits in _signature_splits(results, split_of).items() if len(splits) > 1]
    unassigned = [family for family in families if family not in split_of]
    known = set(split_of.values()) <= set(SPLITS)
    passed = known and not shared and not unassigned
    return {"leakage_check": "passed" if passed else "failed", "shared": shared, "unassigned": unassigned}


def split_assignment(results: Sequence[StreamResult], spec: GridSpec) -> Dict[str, Any]:
    """Return the family-grouped split and its leakage check (system spec section 13)."""
    split_of = dict(spec.split_by_family)
    if effective_family_count(results) < MIN_EFFECTIVE_FAMILIES or not split_of:
        return {"leakage_check": "not_run", "families": {}, "reason": "fewer than two effective families"}
    families = sorted(family_signatures(results))
    leakage = _leakage(results, split_of, families)
    return {
        "leakage_check": leakage["leakage_check"],
        "families": {family: split_of.get(family, "unassigned") for family in families},
        "shared_signatures": len(leakage["shared"]),
        "unassigned_families": leakage["unassigned"],
        "group_keys": list(GROUP_KEYS),
    }


GROUP_KEYS = ("scenario_family", "generator_version", "intervention_lineage", "near_duplicate_content_hash")


@dataclass(frozen=True)
class GateInputs:
    """What the quality gates are computed from."""

    records_ok: bool
    report: Dict[str, Any]
    split: Dict[str, Any]
    licenses_ref: Optional[str]


def _g2_status(inputs: GateInputs) -> str:
    if inputs.split["leakage_check"] != "passed":
        return "failed" if inputs.split["leakage_check"] == "failed" else "not_run"
    return "passed" if inputs.licenses_ref and inputs.records_ok else "not_run"


def _quality_gates(
    results: Sequence[StreamResult], inputs: GateInputs, spec: GridSpec = ASM_001
) -> List[Dict[str, Any]]:
    g1 = all(r.classification == "byte_stable" for r in results) and inputs.records_ok
    receipt = f"{spec.receipt_dir}/generation_receipt.json"
    g2_refs = [receipt] if spec.families != (None,) else []
    g2_refs += [inputs.licenses_ref] if inputs.licenses_ref else []
    if spec.families == (None,):
        g2_refs = ["catalog/contracts/aurora_state_model_contract_v0_2.json#first_slice"]
    return [
        {"id": "G0", "status": "passed", "evidence_refs": ["tests/test_aurora_state_model_contract.py"]},
        {"id": "G1", "status": "passed" if g1 else "failed", "evidence_refs": [receipt]},
        {
            "id": "G1.5",
            "status": inputs.report["gate"]["status"],
            "evidence_refs": [f"{spec.receipt_dir}/teacher_sufficiency_report.json"],
        },
        {"id": "G2", "status": _g2_status(inputs), "evidence_refs": g2_refs},
    ]


SEED_POLICY: Dict[str, Any] = {
    "scopes": ["world", "epistemic", "intervention", "serialization"],
    "isolated_per_episode": True,
    "records_realized_seeds": True,
    "records_post_initialization_rng_state_fingerprint": True,
    "derivation": "Explicit grid seeds per scope; fresh GUMAS and QSFE engines per stream; no shared RNG.",
}

ASM_001_LIMITATIONS = [
    "One scenario family: G2 cannot pass and the split leakage check is not_run (contract first_slice, f1).",
    "Episode count is per turn record (12 streams x 20 turns); the 12 governed episodes are the streams.",
    "Traces are restricted_simulation, so the manifest takes that classification.",
    "Shards live outside Git at the owner-chosen data home; only hashes are committed.",
]

FAMILY_LIMITATIONS = [
    "Non-canonical scenario families are ASM-002A generator choices (knob positions and coefficients), not canon.",
    "Episode count is per turn record (streams x 20 turns).",
    "Traces are restricted_simulation, so the manifest takes that classification.",
    "Shards and splits.json live outside Git at the owner-chosen data home; only hashes are committed.",
    "One intervention family (mediation offer); counterfactual pairs are world-only and recorded in the receipt.",
]


@dataclass(frozen=True)
class ManifestInputs:
    """Values the manifest records from one generation run."""

    created_at: str
    revisions: Dict[str, str]
    artifacts: List[Dict[str, Any]]
    quality_gates: List[Dict[str, Any]]
    episode_count: int
    split: Dict[str, Any]
    licenses_ref: Optional[str] = None


def _governance(inputs: ManifestInputs) -> Dict[str, Any]:
    refs = ["reports/analysis/aurora_llm/ASM_TRAINING_READINESS_GATES__2026-12-12.md"]
    return {
        "classification": "restricted_simulation",
        "public_release_eligible": False,
        "training_mode": "offline_frozen_manifest",
        "telemetry_role": "observation_only",
        "licenses_resolved": inputs.licenses_ref is not None,
        "review_refs": refs + ([inputs.licenses_ref] if inputs.licenses_ref else []),
    }


def _manifest_status(inputs: ManifestInputs) -> Tuple[str, Dict[str, Any]]:
    g2 = next(gate["status"] for gate in inputs.quality_gates if gate["id"] == "G2")
    if g2 == "passed":
        return "frozen", {"eligible": False, "reason": "Frozen internal dataset; simulation authority, never canon."}
    return "draft", {
        "eligible": False,
        "reason": "Draft manifest; G2 has not passed, so this is not a training dataset.",
    }


def build_manifest(inputs: ManifestInputs, spec: GridSpec = ASM_001) -> Dict[str, Any]:
    """Return the v2 dataset manifest for the grid (frozen only when G2 passed)."""
    status, promotion = _manifest_status(inputs)
    keys = GROUP_KEYS if spec.families != (None,) else GROUP_KEYS[:3]
    return {
        "schema_version": 2,
        "record_type": "aurora_dataset_manifest",
        "dataset_id": spec.dataset_id,
        "version": spec.version,
        "status": status,
        "authority": "simulation",
        "created_at": inputs.created_at,
        "schemas": {
            "episode": "catalog/schemas/aurora_state_episode_v2.schema.json",
            "epistemic_trace": "catalog/schemas/aurora_epistemic_trace_v2.schema.json",
        },
        "source_repositories": _source_repositories(inputs.revisions),
        "generators": [
            {
                "component": GENERATOR_VERSION.split("/")[0],
                "version": GENERATOR_VERSION.split("/")[1],
                "config_hash": grid_hash(spec),
            },
        ],
        "episode_count": inputs.episode_count,
        "authority_counts": {"simulation": inputs.episode_count},
        "scenario_families": spec.family_ids(),
        "seed_policy": SEED_POLICY,
        "split_policy": {
            "strategy": "grouped_by_scenario_family",
            "group_keys": list(keys),
            "leakage_check": inputs.split["leakage_check"],
        },
        "artifacts": inputs.artifacts,
        "quality_gates": inputs.quality_gates,
        "governance": _governance(inputs),
        "known_limitations": ASM_001_LIMITATIONS if spec.families == (None,) else FAMILY_LIMITATIONS,
        "promotion": promotion,
    }


# --------------------------------------------------------------------------- counterfactual pairs


def world_content_digest(turn: adapter.WorldTurn) -> str:
    """Return the hash of a turn's world content only (states, delta, event types and payloads)."""
    # Unlike world_turn_digest this leaves out the episode key and the intervention record, which
    # carry the config hash, so runs with and without the intervention compare on what the world did.
    events = [[event.get("event_type"), event.get("payload")] for event in turn.events]
    return adapter.sha256_ref([turn.world_state_before, turn.world_state_after, turn.state_delta, events])


def _world_digests(config: adapter.WorldRunConfig) -> List[str]:
    return [world_content_digest(t) for t in adapter.iter_world_turns(adapter.start_world(config))]


def counterfactual_pairs(spec: GridSpec) -> List[Dict[str, Any]]:
    """Return the first turn where the world with the intervention departs from the world without it."""
    pairs = []
    for family in spec.families:
        for world in WORLD_SEEDS:
            config = _config(family, world, EPISTEMIC_SEEDS[0], bridge.ASM_001_MASKS[0])
            with_digest = _world_digests(config)
            bare_digest = _world_digests(replace(config, interventions=()))
            first = next((i + 1 for i, (a, b) in enumerate(zip(with_digest, bare_digest)) if a != b), None)
            pairs.append({"family": config.scenario_family, "world_seed": world, "first_divergent_turn": first})
    return pairs


# --------------------------------------------------------------------------- run


def write_shards(out: Path, results: Sequence[StreamResult], spec: GridSpec = ASM_001) -> List[Dict[str, Any]]:
    """Write the episode and trace shards and return their manifest artifact entries."""
    artifacts = []
    for name, index in (("episodes.jsonl", 0), ("traces.jsonl", 1)):
        sha, count = write_jsonl(out / name, (pair[index] for r in results for pair in r.pairs))
        artifacts.append(_artifact(spec, name, sha, count, "application/x-ndjson"))
    return artifacts


def _artifact(spec: GridSpec, name: str, sha: str, count: int, media_type: str) -> Dict[str, Any]:
    return {
        "path": f"{spec.name}/{spec.version}/{name}",
        "sha256": sha,
        "media_type": media_type,
        "record_count": count,
    }


def write_splits(out: Path, split: Dict[str, Any], spec: GridSpec) -> Dict[str, Any]:
    """Write splits.json (family -> split) and return its manifest artifact entry."""
    text = json.dumps(split, indent=2, sort_keys=True) + "\n"
    (out / "splits.json").write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return _artifact(spec, "splits.json", digest, max(1, len(split["families"])), "application/json")


@dataclass(frozen=True)
class RunOptions:
    """Inputs for one generation run."""

    out: Path
    created_at: str
    spec: GridSpec = ASM_001
    licenses_ref: Optional[str] = None


def _stream_options(api: bridge.QsfeApi, created_at: str) -> bridge.StreamOptions:
    return bridge.StreamOptions(
        source_revisions=bridge.source_revisions(api),
        created_at=created_at,
        episode_validator=bridge.schema_validator("aurora_state_episode_v2.schema.json"),
        trace_validator=bridge.schema_validator("aurora_epistemic_trace_v2.schema.json"),
    )


def run(api: bridge.QsfeApi, options: RunOptions, semantic: Any) -> Dict[str, Any]:
    """Generate the grid into options.out and return the generation receipt."""
    spec, stream_options = options.spec, _stream_options(api, options.created_at)
    results = generate_grid(api, stream_options, spec)
    streams = [stream_summary(r, semantic) for r in results]
    report = teacher_report(results, options.created_at, spec)
    split = split_assignment(results, spec)
    artifacts = write_shards(options.out, results, spec)
    if split["families"]:
        artifacts.append(write_splits(options.out, split, spec))
    gates = _quality_gates(
        results, GateInputs(all(map(records_valid, streams)), report, split, options.licenses_ref), spec
    )
    count = sum(len(r.pairs) for r in results)
    inputs = ManifestInputs(
        options.created_at, stream_options.source_revisions, artifacts, gates, count, split, options.licenses_ref
    )
    _write_json(options.out / "teacher_sufficiency_report.json", report)
    _write_json(options.out / "dataset_manifest.json", build_manifest(inputs, spec))
    receipt = {
        "record_type": "asm_001_generation_receipt",
        "grid": spec.name,
        "generator_version": GENERATOR_VERSION,
        "grid_hash": grid_hash(spec),
        "source_revisions": stream_options.source_revisions,
        "generator_paths_clean": bridge.generator_paths_clean(),
        "qsfe_version": api.version,
        "semantic_validator": semantic.VALIDATOR_VERSION,
        "training_authorized": False,
        "quality_gates": gates,
        "epistemic_signal": epistemic_signal(results),
        "streams": streams,
    }
    if spec.families != (None,):
        receipt["split"] = split
        receipt["counterfactual_pairs"] = counterfactual_pairs(spec)
    _write_json(options.out / "generation_receipt.json", receipt)
    return receipt


def _write_json(path: Path, value: Dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _load_semantic_validator() -> Any:
    tools = bridge.REPO_ROOT / "tools"
    if str(tools) not in sys.path:
        sys.path.insert(0, str(tools))
    import asm_episode_validator  # local import: tools/ is not a package

    return asm_episode_validator


def asm_002a_spec() -> GridSpec:
    """Return the multi-family grid: canonical plus the ASM-002A compiled families, one held-out family each."""
    import asm_scenario_families as families  # local import: ASM-001 does not need the L2 catalog

    compiled = families.compile_families()
    split = (
        (adapter.SCENARIO_FAMILY, "train"),
        (compiled[0].family_id, "train"),
        (compiled[1].family_id, "validation"),
        (compiled[2].family_id, "test"),
    )
    return GridSpec("asm-002a", "0.1.0", (None, *compiled), split)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Generate a grid for a CloudBank checkout; exit 0 when G1 passes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloudbank", type=Path, default=bridge.REPO_ROOT / bridge.REGISTRY_CLOUDBANK_PATH)
    parser.add_argument("--created-at", required=True, help="UTC timestamp recorded on every record")
    parser.add_argument("--out", type=Path, required=True, help="output directory (outside Git)")
    parser.add_argument("--grid", choices=("asm-001", "asm-002a"), default="asm-001")
    parser.add_argument("--licenses-ref", help="evidence ref for the owner's disclosure and license review (G2)")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    spec = ASM_001 if args.grid == "asm-001" else asm_002a_spec()
    options = RunOptions(args.out, args.created_at, spec, args.licenses_ref)
    receipt = run(bridge.load_qsfe(args.cloudbank), options, _load_semantic_validator())
    g1 = next(gate for gate in receipt["quality_gates"] if gate["id"] == "G1")
    return 0 if g1["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
