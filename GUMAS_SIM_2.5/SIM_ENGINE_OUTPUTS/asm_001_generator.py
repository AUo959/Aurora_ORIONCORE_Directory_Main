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
# Grid "asm-002b" (run 2) trains on all ASM-002A families and holds out two fresh Core-set
# families (SCN-0005 validation, SCN-0009 test); receipts under reports/analysis/aurora_llm/asm_002b/.
#
# This module trains nothing (spec section 16 MUST NOT) and writes no QGIA ledger.
# G1.5 thresholds below are predeclared: they are fixed in code before the report is
# generated and may only change in a reviewed commit that says why.

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import math
import multiprocessing
import platform
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import asm_family_split as family_split
import asm_qsfe_bridge as bridge
import asm_world_adapter as adapter
from asm_family_split import GROUP_KEYS, MIN_EFFECTIVE_FAMILIES, effective_family_count, unique_world_streams

GENERATOR_VERSION = "asm-001-generator/0.1.0"
WORLD_SEEDS = (42, 1042)
EPISTEMIC_SEEDS = (2201, 2202)
INTERVENTION_SEED = 3301
SERIALIZATION_SEED = 4401
TURNS = 20

# Predeclared G1.5 thresholds (implementation plan Phase 3: fixed before evaluation).
MIN_CONDITIONAL_ENTROPY_BITS = 0.05
MIN_MEANINGFUL_SPREAD = 0.02
MACRO_FIELDS = ("military_strength", "economic_strength", "population_stability", "reputation")
SPREAD_METRIC = "mean_over_faction_macro_fields_of_range_across_unique_world_streams"
DEDUP_METHOD = "canonical_world_transition_signature (before, delta, event types) then distinct scenario_family"


@dataclass(frozen=True)
class GridSpec:
    """One dataset grid: id, version, scenario families and the held-out split per family."""

    name: str
    version: str
    families: Tuple[Optional[adapter.ScenarioFamily], ...]
    split_by_family: Tuple[Tuple[str, str], ...] = ()
    world_seeds: Tuple[int, ...] = WORLD_SEEDS
    epistemic_seeds: Tuple[int, ...] = EPISTEMIC_SEEDS
    masks: Tuple[Any, ...] = bridge.ASM_001_MASKS
    # Evaluation-only grids name the training grid they are checked against (asm_evaluation_split).
    evaluation_reference: Optional[str] = None
    # Drawn grids (asm-003) pair family i with world seed i and schedule i, instead of crossing families and seeds.
    drawn_interventions: Tuple[Tuple[adapter.InterventionSpec, ...], ...] = ()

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


def _config(
    family: Optional[adapter.ScenarioFamily],
    world: int,
    epistemic: int,
    mask: Any,
    interventions: Tuple[adapter.InterventionSpec, ...] = (bridge.ASM_001_INTERVENTION,),
) -> adapter.WorldRunConfig:
    return adapter.WorldRunConfig(
        world_seed=world,
        epistemic_seed=epistemic,
        intervention_seed=INTERVENTION_SEED,
        serialization_seed=SERIALIZATION_SEED,
        mask=mask,
        scenario_id=adapter.SCENARIO_FAMILY if family is None else family.family_id,
        interventions=interventions,
        family=family,
    )


def _worlds(spec: GridSpec) -> List[Tuple[Any, ...]]:
    """Return (family, world seed, interventions) for every world of the grid, in a fixed order."""
    if spec.drawn_interventions:
        if not len(spec.families) == len(spec.world_seeds) == len(spec.drawn_interventions):
            raise ValueError("a drawn grid needs one world seed and one schedule per family")
        return list(zip(spec.families, spec.world_seeds, spec.drawn_interventions))
    fixed = (bridge.ASM_001_INTERVENTION,)
    return [(family, world, fixed) for family in spec.families for world in spec.world_seeds]


def grid_configs(spec: GridSpec = ASM_001) -> List[adapter.WorldRunConfig]:
    """Return the grid's stream configs in a fixed order (family, world, epistemic, mask)."""
    return [
        _config(family, world, epistemic, mask, interventions)
        for family, world, interventions in _worlds(spec)
        for epistemic in spec.epistemic_seeds
        for mask in spec.masks
    ]


def _family_records(spec: GridSpec) -> List[Optional[Dict[str, Any]]]:
    return [None if family is None else family.record() for family in spec.families]


def _optional_hash_parts(spec: GridSpec) -> Dict[str, Any]:
    """Return the parts only some grids have; leaving them out keeps the hashes of earlier grids."""
    parts: Dict[str, Any] = {}
    if spec.families != (None,):
        parts["families"] = _family_records(spec)
        parts["split_by_family"] = [list(item) for item in spec.split_by_family]
    if spec.evaluation_reference:
        parts["evaluation_reference"] = spec.evaluation_reference
    if spec.drawn_interventions:
        parts["drawn_interventions"] = [[item.as_record() for item in items] for items in spec.drawn_interventions]
    return parts


def grid_hash(spec: GridSpec = ASM_001) -> str:
    """Return the sha256 ref of the generator grid (seeds, masks, intervention, thresholds, families)."""
    body: Dict[str, Any] = {
        "generator": GENERATOR_VERSION,
        "world_seeds": list(spec.world_seeds),
        "epistemic_seeds": list(spec.epistemic_seeds),
        "intervention_seed": INTERVENTION_SEED,
        "serialization_seed": SERIALIZATION_SEED,
        "masks": [[m.mask_id, list(m.visible_prefixes)] for m in spec.masks],
        "intervention": bridge.ASM_001_INTERVENTION.as_record(),
        "thresholds": [MIN_CONDITIONAL_ENTROPY_BITS, MIN_MEANINGFUL_SPREAD, MIN_EFFECTIVE_FAMILIES],
    }
    body.update(_optional_hash_parts(spec))
    if spec.drawn_interventions:
        del body["intervention"]
    return adapter.sha256_ref(body)


@dataclass(frozen=True)
class StreamResult:
    """One classified stream of the grid."""

    config: adapter.WorldRunConfig
    classification: str
    pairs: List[Pair]


def _generate_stream(config: adapter.WorldRunConfig) -> StreamResult:
    api, options = _WORKER["inputs"]
    return StreamResult(config, *bridge.generate_classified_stream(config, api, options))


# Set just before the pool forks: the QSFE module and the validators cannot be pickled.
_WORKER: Dict[str, Any] = {}


def generate_grid(
    api: bridge.QsfeApi, options: bridge.StreamOptions, spec: GridSpec = ASM_001, workers: int = 1
) -> List[StreamResult]:
    """Generate and replay-classify every grid stream; streams share no state, so workers never change a record."""
    _WORKER["inputs"] = (api, options)
    configs = grid_configs(spec)
    if workers == 1:
        return [_generate_stream(config) for config in configs]
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(_generate_stream, configs, chunksize=4))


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


def _entropy(counts: Iterable[int], total: int) -> float:
    return -sum(n / total * math.log2(n / total) for n in counts if n)


def _tier_vector(episode: Dict[str, Any]) -> Tuple[float, ...]:
    targets = sorted(episode["targets"]["probability_targets"], key=lambda t: t["target_id"])
    return tuple(round(float(t["probability"]), 6) for t in targets)


Vector = Tuple[float, ...]


def _turn_pairs(streams: Sequence[Sequence[Vector]]) -> List[Tuple[Vector, Vector]]:
    return [(s[i - 1], s[i]) for s in streams for i in range(1, len(s))]


def _conditional_bits(pairs: Sequence[Tuple[Vector, Vector]]) -> float:
    if not pairs:
        return 0.0
    previous = Counter(before for before, _ in pairs)
    return -sum(n / len(pairs) * math.log2(n / previous[k[0]]) for k, n in Counter(pairs).items())


def _mask_information(streams: Sequence[Sequence[Vector]]) -> Dict[str, Any]:
    flat = [v for s in streams for v in s]
    pairs = _turn_pairs(streams)
    counts = Counter(flat)
    return {
        "turn_records": len(flat),
        "distinct_vectors": len(counts),
        "joint_entropy_bits": round(_entropy(counts.values(), len(flat)), 6) + 0.0,
        "conditional_entropy_bits": round(_conditional_bits(pairs), 6) + 0.0,
        "changed_turns": sum(1 for before, now in pairs if before != now),
        "transitions": len(pairs),
    }


# Per evidence mask, the entropy of the QSFE tier-probability vector (queue F1 / G1.5). Joint entropy is over all
# turn records; conditional entropy is given the same stream's previous turn, the same baseline as
# event_information. Values are rounded to 6 dp before counting.
def probability_target_information(streams_by_mask: Dict[str, Sequence[Sequence[Vector]]]) -> Dict[str, Any]:
    """Return the per-mask entropy of the QSFE tier-probability vector."""
    return {mask: _mask_information(streams) for mask, streams in sorted(streams_by_mask.items())}


def _probability_section(results: Sequence[StreamResult]) -> Dict[str, Any]:
    by_mask: Dict[str, List[List[Tuple[float, ...]]]] = {}
    for result in results:
        by_mask.setdefault(result.config.mask.mask_id, []).append([_tier_vector(e) for e, _ in result.pairs])
    return probability_target_information(by_mask)


def probability_target_decision(info: Dict[str, Any]) -> str:
    """Route F1: keep probability targets only under masks that clear the predeclared G1.5 floor."""
    keep = [m for m, row in info.items() if row["conditional_entropy_bits"] >= MIN_CONDITIONAL_ENTROPY_BITS]
    drop = [m for m in info if m not in keep]
    measured = "; ".join(
        f"{m} {row['conditional_entropy_bits']:.4f} bits given previous turn "
        f"({row['distinct_vectors']} distinct of {row['turn_records']})"
        for m, row in info.items()
    )
    return (
        f"Probability targets (QSFE tiers): {measured}. Decision against the {MIN_CONDITIONAL_ENTROPY_BITS} bit floor: "
        f"use as a signal under {', '.join(keep) or 'no mask'}; under {', '.join(drop) or 'no mask'} the target "
        "carries no teacher signal, so it is not a training target there and probability_mae there is not "
        "evidence of skill. No QSFE change: the L2 learner drops these targets from run 4 on "
        "(RULING-2026-12-13-AURORA-LLM-LAYERS), and a fix would be a QSFE major bump that re-seals every dataset."
    )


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


def _status(value: Optional[float], threshold: float) -> str:
    return "failed" if value is None or value < threshold else "passed"


def _diversity(results: Sequence[StreamResult], spec: GridSpec = ASM_001) -> Dict[str, Any]:
    declared = sorted({e["scenario"]["scenario_family"] for r in results for e, _ in r.pairs})
    effective = effective_family_count(results)
    # Diversity is a training-data requirement; an evaluation-only grid never trains, so it is not evaluated.
    if spec.evaluation_reference:
        return dict(_diversity_counts(declared, effective), status="not_evaluated",
                    evaluation_only_reference=spec.evaluation_reference)
    return dict(_diversity_counts(declared, effective), status=_status(effective, MIN_EFFECTIVE_FAMILIES))


def _diversity_counts(declared: Sequence[str], effective: int) -> Dict[str, Any]:
    return {
        "declared_family_count": len(declared),
        "effective_family_count": effective,
        "dedup_method": DEDUP_METHOD,
        "minimum_effective_family_count": MIN_EFFECTIVE_FAMILIES,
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


def _report_limitations(
    spec: GridSpec, worlds: Sequence[List[Dict[str, Any]]], results: Sequence[StreamResult] = ()
) -> List[str]:
    notes = [f"Unique world trajectories measured: {len(worlds)} (masks and epistemic seeds do not change the world)."]
    if spec.families == (None,):
        notes.append("ASM-001 has one scenario family by design; diversity routes to the ASM-002A compiler.")
    elif spec.drawn_interventions:
        notes.append("Every family is one drawn start world (asm_drawn_worlds, generator choice), not canon.")
    else:
        notes.append("Non-canonical families are ASM-002A generator choices (knob positions), not canon.")
    if spec.evaluation_reference:
        notes.append(f"Evaluation only: scenario diversity is not evaluated; leakage is checked against "
                     f"{spec.evaluation_reference}.")
    if results:
        notes.append(probability_target_decision(_probability_section(results)))
    return notes


def teacher_report(results: Sequence[StreamResult], created_at: str, spec: GridSpec = ASM_001) -> Dict[str, Any]:
    """Return the G1.5 teacher-sufficiency report (schema v2) for the grid."""
    worlds = unique_world_streams(results)
    sections = {
        "event_information": _event_section(worlds),
        "trajectory_spread": _spread_section(worlds),
        "scenario_diversity": _diversity(results, spec),
    }
    passed = all(section["status"] in ("passed", "not_evaluated") for section in sections.values())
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
            "world_seeds": list(spec.world_seeds),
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
        "known_limitations": _report_limitations(spec, worlds, results),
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


def split_assignment(results: Sequence[StreamResult], spec: GridSpec) -> Dict[str, Any]:
    """Return the family-grouped split and its leakage check for the grid (system spec section 13)."""
    if spec.evaluation_reference:
        return evaluation_split_assignment(spec)
    split = family_split.split_assignment(results, spec.split_by_family)
    return family_split.with_start_world_check(split, results) if spec.drawn_interventions else split


def evaluation_split_assignment(spec: GridSpec) -> Dict[str, Any]:
    """Return the split of an evaluation-only grid, checked against its reference training grid."""
    import asm_evaluation_split as evaluation  # local import: only evaluation-only grids need it

    reference = GRIDS[spec.evaluation_reference]()
    mask = spec.masks[0]
    record = {
        "name": reference.name,
        "grid_hash": grid_hash(reference),
        "signatures": evaluation.grid_signatures(reference.families, reference.world_seeds, mask),
    }
    evaluated = evaluation.grid_signatures(spec.families, spec.world_seeds, mask)
    return evaluation.evaluation_split(spec.split_by_family, evaluated, record)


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

# Traces hash per platform: numpy's Generator.beta reaches the platform libm, which can move a QSFE
# population draw by one ulp (ASM trace determinism receipt, 2026-12-21). Episodes and splits do not.
TRACE_PLATFORM_LIMITATION = (
    "traces.jsonl sha256 is platform-scoped (see generation_receipt host); another platform's traces may differ "
    "in the network hash and float last places only. Check with tools/asm_trace_compare.py."
)

ASM_001_LIMITATIONS = [
    "One scenario family: G2 cannot pass and the split leakage check is not_run (contract first_slice, f1).",
    "Episode count is per turn record (12 streams x 20 turns); the 12 governed episodes are the streams.",
    "Traces are restricted_simulation, so the manifest takes that classification.",
    "Shards live outside Git at the owner-chosen data home; only hashes are committed.",
    TRACE_PLATFORM_LIMITATION,
]

FAMILY_LIMITATIONS = [
    "Non-canonical scenario families are ASM-002A generator choices (knob positions and coefficients), not canon.",
    "Episode count is per turn record (streams x 20 turns).",
    "Traces are restricted_simulation, so the manifest takes that classification.",
    "Shards and splits.json live outside Git at the owner-chosen data home; only hashes are committed.",
    "One intervention family (mediation offer); counterfactual pairs are world-only and recorded in the receipt.",
    TRACE_PLATFORM_LIMITATION,
]


DRAWN_LIMITATIONS = [
    "Every scenario family is one drawn start world with one stream (generator choice, no scenario card), not canon.",
    "Half the streams have no intervention and half have one; an injected event also appears in that turn's labels.",
    *FAMILY_LIMITATIONS[1:4],
    TRACE_PLATFORM_LIMITATION,
]


def _limitations(spec: GridSpec) -> List[str]:
    if spec.drawn_interventions:
        return DRAWN_LIMITATIONS
    return ASM_001_LIMITATIONS if spec.families == (None,) else FAMILY_LIMITATIONS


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
        "known_limitations": _limitations(spec),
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
    for family, world, interventions in _worlds(spec):
        config = _config(family, world, spec.epistemic_seeds[0], spec.masks[0], interventions)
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
    workers: int = 1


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
    results = generate_grid(api, stream_options, spec, options.workers)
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
        "host": host_platform(),
        "quality_gates": gates,
        "epistemic_signal": epistemic_signal(results),
        "streams": streams,
    }
    if spec.families != (None,):
        receipt["split"] = split
        receipt["counterfactual_pairs"] = counterfactual_pairs(spec)
    _write_json(options.out / "generation_receipt.json", receipt)
    return receipt


def host_platform() -> Dict[str, str]:
    """Return the platform facts that scope the traces hash."""
    import numpy

    return {
        "system": platform.system(),
        "machine": platform.machine(),
        "python": platform.python_version(),
        "numpy": numpy.__version__,
    }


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


def asm_002b_spec() -> GridSpec:
    """Return the run-2 grid: all ASM-002A families train; two fresh Core-set families validate and test."""
    import asm_scenario_families as families  # local import: ASM-001 does not need the L2 catalog

    compiled = families.compile_families(families.ASM_002A_FAMILIES + families.ASM_002B_HELD_OUT)
    roles = ("train", "train", "train", "validation", "test")
    split = ((adapter.SCENARIO_FAMILY, "train"),) + tuple((f.family_id, r) for f, r in zip(compiled, roles))
    return GridSpec("asm-002b", "0.1.0", (None, *compiled), split)


def asm_002c_spec() -> GridSpec:
    """Return the run-3 grid: SCN-0009 joins train, SCN-0005 validates, fresh SCN-0006 tests."""
    import asm_scenario_families as families

    held = families.ASM_002B_HELD_OUT
    compiled = families.compile_families(families.ASM_002A_FAMILIES + (held[1], held[0]) + families.ASM_002C_TEST)
    roles = ("train", "train", "train", "train", "validation", "test")
    split = ((adapter.SCENARIO_FAMILY, "train"),) + tuple((f.family_id, r) for f, r in zip(compiled, roles))
    return GridSpec("asm-002c", "0.1.0", (None, *compiled), split)


GRIDS = {
    "asm-001": lambda: ASM_001,
    "asm-002a": asm_002a_spec,
    "asm-002b": asm_002b_spec,
    "asm-002c": asm_002c_spec,
    "asm-002d": lambda: importlib.import_module("asm_002d_grid").spec(),
    "asm-002e": lambda: importlib.import_module("asm_002e_grid").spec(),
    "asm-002f": lambda: importlib.import_module("asm_002f_grid").spec(),
    "asm-002g": lambda: importlib.import_module("asm_002g_grid").spec(),
    "asm-002h": lambda: importlib.import_module("asm_002h_grid").spec(),
    "asm-002i": lambda: importlib.import_module("asm_002i_grid").spec(),
    "asm-003": lambda: importlib.import_module("asm_003_grid").spec(),
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Generate a grid for a CloudBank checkout; exit 0 when G1 passes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloudbank", type=Path, default=bridge.REPO_ROOT / bridge.REGISTRY_CLOUDBANK_PATH)
    parser.add_argument("--created-at", required=True, help="UTC timestamp recorded on every record")
    parser.add_argument("--out", type=Path, required=True, help="output directory (outside Git)")
    parser.add_argument("--grid", choices=tuple(GRIDS), default="asm-001")
    parser.add_argument("--licenses-ref", help="evidence ref for the owner's disclosure and license review (G2)")
    parser.add_argument("--workers", type=int, default=1, help="processes; records do not depend on it")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    spec = GRIDS[args.grid]()
    options = RunOptions(args.out, args.created_at, spec, args.licenses_ref, args.workers)
    receipt = run(bridge.load_qsfe(args.cloudbank), options, _load_semantic_validator())
    g1 = next(gate for gate in receipt["quality_gates"] if gate["id"] == "G1")
    return 0 if g1["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
