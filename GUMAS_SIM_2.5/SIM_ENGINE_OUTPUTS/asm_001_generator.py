"""ASM-001 generator: the 12-episode grid, its manifest, replay and validation receipts, and G1.5."""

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
# This module trains nothing (spec section 16 MUST NOT) and writes no QGIA ledger.
# G1.5 thresholds below are predeclared: they are fixed in code before the report is
# generated and may only change in a reviewed commit that says why.

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import asm_qsfe_bridge as bridge
import asm_world_adapter as adapter

GENERATOR_VERSION = "asm-001-generator/0.1.0"
DATASET_ID = "asm.dataset.asm-001"
DATASET_VERSION = "0.1.0"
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

Pair = Tuple[Dict[str, Any], Dict[str, Any]]


# --------------------------------------------------------------------------- grid


def grid_configs() -> List[adapter.WorldRunConfig]:
    """Return the 12 ASM-001 stream configs in a fixed order (world, epistemic, mask)."""
    return [
        adapter.WorldRunConfig(
            world_seed=world,
            epistemic_seed=epistemic,
            intervention_seed=INTERVENTION_SEED,
            serialization_seed=SERIALIZATION_SEED,
            mask=mask,
            interventions=(bridge.ASM_001_INTERVENTION,),
        )
        for world in WORLD_SEEDS
        for epistemic in EPISTEMIC_SEEDS
        for mask in bridge.ASM_001_MASKS
    ]


def grid_hash() -> str:
    """Return the sha256 ref of the generator grid (seeds, masks, intervention, thresholds)."""
    return adapter.sha256_ref(
        {
            "generator": GENERATOR_VERSION,
            "world_seeds": list(WORLD_SEEDS),
            "epistemic_seeds": list(EPISTEMIC_SEEDS),
            "intervention_seed": INTERVENTION_SEED,
            "serialization_seed": SERIALIZATION_SEED,
            "masks": [[m.mask_id, list(m.visible_prefixes)] for m in bridge.ASM_001_MASKS],
            "intervention": bridge.ASM_001_INTERVENTION.as_record(),
            "thresholds": [MIN_CONDITIONAL_ENTROPY_BITS, MIN_MEANINGFUL_SPREAD, MIN_EFFECTIVE_FAMILIES],
        }
    )


@dataclass(frozen=True)
class StreamResult:
    """One classified stream of the grid."""

    config: adapter.WorldRunConfig
    classification: str
    pairs: List[Pair]


def generate_grid(api: bridge.QsfeApi, options: bridge.StreamOptions) -> List[StreamResult]:
    """Generate and replay-classify every grid stream."""
    results = []
    for config in grid_configs():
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


def unique_world_streams(results: Sequence[StreamResult]) -> List[List[Dict[str, Any]]]:
    """Return the distinct world trajectories (masks and epistemic seeds do not change the world)."""
    seen: Dict[str, List[Dict[str, Any]]] = {}
    for result in results:
        episodes = [episode for episode, _ in result.pairs]
        signature = adapter.sha256_ref(
            [
                [e["input"]["world_state_before"], e["teacher"]["state_delta"], e["targets"]["event_labels"]]
                for e in episodes
            ]
        )
        seen.setdefault(signature, episodes)
    return list(seen.values())


def _status(value: Optional[float], threshold: float) -> str:
    return "failed" if value is None or value < threshold else "passed"


def _diversity(results: Sequence[StreamResult], worlds: Sequence[List[Dict[str, Any]]]) -> Dict[str, Any]:
    declared = sorted({e["scenario"]["scenario_family"] for r in results for e, _ in r.pairs})
    effective = len({stream[0]["scenario"]["scenario_family"] for stream in worlds})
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


def teacher_report(results: Sequence[StreamResult], created_at: str) -> Dict[str, Any]:
    """Return the G1.5 teacher-sufficiency report (schema v2) for the grid."""
    worlds = unique_world_streams(results)
    sections = {
        "event_information": _event_section(worlds),
        "trajectory_spread": _spread_section(worlds),
        "scenario_diversity": _diversity(results, worlds),
    }
    passed = all(section["status"] == "passed" for section in sections.values())
    return {
        "schema_version": 2,
        "record_type": "aurora_teacher_sufficiency_report",
        "report_id": f"asm.teacher-sufficiency.asm-001.{DATASET_VERSION}",
        "authority": "simulation",
        "classification": "internal_simulation",
        "created_at": created_at,
        "source": {
            "dataset_id": DATASET_ID,
            "generator_refs": [GENERATOR_VERSION, bridge.BRIDGE_VERSION, adapter.ADAPTER_VERSION],
            "measurement_window": {"turn_start": 0, "turn_end": TURNS},
        },
        "planned_generation_grid": {
            "world_seeds": list(WORLD_SEEDS),
            "scenario_parameter_sets": ["gumas_canonical_v1.default"],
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
        "known_limitations": [
            f"Unique world trajectories measured: {len(worlds)} (masks and epistemic seeds do not change the world).",
            "ASM-001 has one scenario family by design; diversity routes to the ASM-002A compiler.",
        ],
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


def _quality_gates(results: Sequence[StreamResult], report: Dict[str, Any], semantic_ok: bool) -> List[Dict[str, Any]]:
    g1 = all(r.classification == "byte_stable" for r in results) and semantic_ok
    receipt = "reports/analysis/aurora_llm/asm_001/generation_receipt.json"
    return [
        {"id": "G0", "status": "passed", "evidence_refs": ["tests/test_aurora_state_model_contract.py"]},
        {"id": "G1", "status": "passed" if g1 else "failed", "evidence_refs": [receipt]},
        {
            "id": "G1.5",
            "status": report["gate"]["status"],
            "evidence_refs": [receipt.replace("generation_receipt", "teacher_sufficiency_report")],
        },
        {
            "id": "G2",
            "status": "not_run",
            "evidence_refs": ["catalog/contracts/aurora_state_model_contract_v0_2.json#first_slice"],
        },
    ]


STATIC_POLICIES: Dict[str, Any] = {
    "seed_policy": {
        "scopes": ["world", "epistemic", "intervention", "serialization"],
        "isolated_per_episode": True,
        "records_realized_seeds": True,
        "records_post_initialization_rng_state_fingerprint": True,
        "derivation": "Explicit grid seeds per scope; fresh GUMAS and QSFE engines per stream; no shared RNG.",
    },
    "split_policy": {
        "strategy": "grouped_by_scenario_family",
        "group_keys": ["scenario_family", "generator_version", "intervention_lineage"],
        "leakage_check": "not_run",
    },
}

STATIC_GOVERNANCE: Dict[str, Any] = {
    "governance": {
        "classification": "restricted_simulation",
        "public_release_eligible": False,
        "training_mode": "offline_frozen_manifest",
        "telemetry_role": "observation_only",
        "licenses_resolved": False,
        "review_refs": ["reports/analysis/aurora_llm/ASM_TRAINING_READINESS_GATES__2026-12-12.md"],
    },
    "known_limitations": [
        "One scenario family: G2 cannot pass and the split leakage check is not_run (contract first_slice, f1).",
        "Episode count is per turn record (12 streams x 20 turns); the 12 governed episodes are the streams.",
        "Traces are restricted_simulation, so the manifest takes that classification.",
        "Shards live outside Git at the owner-chosen data home; only hashes are committed.",
    ],
    "promotion": {"eligible": False, "reason": "Draft ASM-001 manifest; G2 not run and not a training dataset."},
}


@dataclass(frozen=True)
class ManifestInputs:
    """Values the manifest records from one generation run."""

    created_at: str
    revisions: Dict[str, str]
    artifacts: List[Dict[str, Any]]
    quality_gates: List[Dict[str, Any]]
    episode_count: int


def build_manifest(inputs: ManifestInputs) -> Dict[str, Any]:
    """Return the draft v2 dataset manifest for the grid."""
    return {
        "schema_version": 2,
        "record_type": "aurora_dataset_manifest",
        "dataset_id": DATASET_ID,
        "version": DATASET_VERSION,
        "status": "draft",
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
                "config_hash": grid_hash(),
            },
        ],
        "episode_count": inputs.episode_count,
        "authority_counts": {"simulation": inputs.episode_count},
        "scenario_families": ["gumas_canonical_v1"],
        **STATIC_POLICIES,
        "artifacts": inputs.artifacts,
        "quality_gates": inputs.quality_gates,
        **STATIC_GOVERNANCE,
    }


# --------------------------------------------------------------------------- run


def write_shards(out: Path, results: Sequence[StreamResult]) -> List[Dict[str, Any]]:
    """Write the episode and trace shards and return their manifest artifact entries."""
    artifacts = []
    for name, index in (("episodes.jsonl", 0), ("traces.jsonl", 1)):
        sha, count = write_jsonl(out / name, (pair[index] for r in results for pair in r.pairs))
        artifacts.append(
            {
                "path": f"asm-001/{DATASET_VERSION}/{name}",
                "sha256": sha,
                "media_type": "application/x-ndjson",
                "record_count": count,
            }
        )
    return artifacts


def run(api: bridge.QsfeApi, out: Path, created_at: str, semantic: Any) -> Dict[str, Any]:
    """Generate the grid into out and return the generation receipt."""
    revisions = bridge.source_revisions(api)
    options = bridge.StreamOptions(
        source_revisions=revisions,
        created_at=created_at,
        episode_validator=bridge.schema_validator("aurora_state_episode_v2.schema.json"),
        trace_validator=bridge.schema_validator("aurora_epistemic_trace_v2.schema.json"),
    )
    results = generate_grid(api, options)
    streams = [stream_summary(r, semantic) for r in results]
    semantic_ok = all(records_valid(s) for s in streams)
    report = teacher_report(results, created_at)
    artifacts = write_shards(out, results)
    gates = _quality_gates(results, report, semantic_ok)
    manifest = build_manifest(
        ManifestInputs(created_at, revisions, artifacts, gates, sum(len(r.pairs) for r in results))
    )
    _write_json(out / "teacher_sufficiency_report.json", report)
    _write_json(out / "dataset_manifest.json", manifest)
    receipt = {
        "record_type": "asm_001_generation_receipt",
        "generator_version": GENERATOR_VERSION,
        "grid_hash": grid_hash(),
        "source_revisions": revisions,
        "generator_paths_clean": bridge.generator_paths_clean(),
        "qsfe_version": api.version,
        "semantic_validator": semantic.VALIDATOR_VERSION,
        "training_authorized": False,
        "quality_gates": gates,
        "epistemic_signal": epistemic_signal(results),
        "streams": streams,
    }
    _write_json(out / "generation_receipt.json", receipt)
    return receipt


def _write_json(path: Path, value: Dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _load_semantic_validator() -> Any:
    tools = bridge.REPO_ROOT / "tools"
    if str(tools) not in sys.path:
        sys.path.insert(0, str(tools))
    import asm_episode_validator  # local import: tools/ is not a package

    return asm_episode_validator


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Generate ASM-001 for a CloudBank checkout; exit 0 when G1 passes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloudbank", type=Path, default=bridge.REPO_ROOT / bridge.REGISTRY_CLOUDBANK_PATH)
    parser.add_argument("--created-at", required=True, help="UTC timestamp recorded on every record")
    parser.add_argument("--out", type=Path, required=True, help="output directory (outside Git)")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    receipt = run(bridge.load_qsfe(args.cloudbank), args.out, args.created_at, _load_semantic_validator())
    g1 = next(gate for gate in receipt["quality_gates"] if gate["id"] == "G1")
    return 0 if g1["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
