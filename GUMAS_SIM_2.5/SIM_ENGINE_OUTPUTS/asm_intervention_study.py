"""Measure what injected events and varied start worlds change in GUMAS, for the varied-intervention dataset design."""

# Design evidence only: engine rollouts on families that are already seen, no episodes, no QSFE, no model. Every
# expected value is estimated twice from separate dice (halves A and B), and squared sizes are read as A times B, so
# sampling noise averages to zero instead of looking like an effect. The "sham" arm injects nothing and uses other
# dice: its size should be about zero. Start-world jitter is a generator choice, not canon. L2 only.

from __future__ import annotations

import argparse
import json
import pickle
import random
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_event_odds as event_odds
import asm_rollout_branches as branches
import asm_scenario_families as families
import asm_world_adapter as adapter
from models import ConflictPhase, EventType

STUDY_VERSION = "asm-intervention-study/0.1.0"
SEVERITY = 0.6
HORIZON = 5
ORIGINS = (5, 11)
START_ORIGINS = (1, 6, 11)
FIRST_SEED = 10_000
COPY_SEED_BASE = 9_000_000_011
JITTER = 0.15
START_PHASES = (ConflictPhase.TENSION, ConflictPhase.ESCALATION, ConflictPhase.OPEN_CONFLICT)
LEVELS = ("economic_strength", "population_stability", "military_strength", "reputation")
# A turn counter in whole turns would drown every 0-to-1 field in a squared size.
SKIPPED_LEAF = "/turns_active"
TRAIN = (None, *grid_002d.TRAIN[:7])
HELD_OUT = (
    families.ASM_002D_VALIDATION + families.ASM_002D_TEST + families.ASM_002H_EVALUATION + families.ASM_002I_EVALUATION
)
Arm = Tuple[EventType, Optional[str], Optional[str], Dict[str, Any]]
ARMS: Dict[str, Arm] = {
    "military_escalation/existing": (EventType.MILITARY_ESCALATION, "velar_imperium", "galactic_union", {}),
    "military_escalation/new": (EventType.MILITARY_ESCALATION, "crimson_pact", "outer_colonies", {}),
    "diplomatic_overture/plain": (EventType.DIPLOMATIC_OVERTURE, "galactic_union", "velar_imperium", {}),
    "diplomatic_overture/mediated": (EventType.DIPLOMATIC_OVERTURE, "galactic_union", "ai_warlord",
                                     {"mediator_id": "kaelar_orders"}),
    "economic_shock/strong": (EventType.ECONOMIC_SHOCK, None, "galactic_union", {}),
    "economic_shock/weak": (EventType.ECONOMIC_SHOCK, None, "separatist_confed", {}),
    "espionage_exposure/enemy": (EventType.ESPIONAGE_EXPOSURE, "velar_imperium", "galactic_union", {}),
    "espionage_exposure/neutral": (EventType.ESPIONAGE_EXPOSURE, "pmc_syndicate", "zyphari_compact", {}),
    "treaty_violation/first_active": (EventType.TREATY_VIOLATION, None, None, {}),
    "mediation_offer/asm_001": (EventType.MEDIATION_OFFER, "zyphari_compact", "velar_imperium",
                                {"conflict_id": "union_imperium_border"}),
    "mediation_offer/ai_crisis": (EventType.MEDIATION_OFFER, "kaelar_orders", "ai_warlord",
                                  {"conflict_id": "ai_sovereignty_crisis"}),
    "trade_agreement": (EventType.TRADE_AGREEMENT, "galactic_union", "outer_colonies", {}),
    "economic_boom": (EventType.ECONOMIC_BOOM, None, "separatist_confed", {}),
    "technology_breakthrough": (EventType.TECHNOLOGY_BREAKTHROUGH, None, "galactic_union", {}),
    "cultural_movement": (EventType.CULTURAL_MOVEMENT, None, "separatist_confed", {}),
    "infrastructure_investment": (EventType.INFRASTRUCTURE_INVESTMENT, None, "separatist_confed", {}),
}
CONTROL, SHAM = "control", "sham"


@dataclass(frozen=True)
class Plan:
    """Copies per arm, steps per copy, and on how many consecutive turns the arm's event is injected."""

    copies: int = 32
    horizon: int = HORIZON
    repeat: int = 1
    origins: Tuple[int, ...] = ORIGINS


# --------------------------------------------------------------------------- rollouts


def _spec(name: str, state: Any, turn: int) -> Optional[adapter.InterventionSpec]:
    """Return the arm's event, or None when it does not apply (no arm, or no active treaty to violate)."""
    if name in (CONTROL, SHAM):
        return None
    event_type, source, target, parameters = ARMS[name]
    if event_type is EventType.TREATY_VIOLATION:
        active = sorted(key for key, treaty in state.treaties.items() if treaty.is_active)
        if not active:
            return None
        source, parameters = state.treaties[active[0]].parties[0], {"treaty_id": active[0]}
    return adapter.InterventionSpec(f"study.{name}", turn, event_type, source, target, SEVERITY, parameters)


def _leaves(state: Any) -> Dict[str, float]:
    leaves = branches._numeric_leaves(adapter.world_slice(state))  # noqa: SLF001
    return {path: value for path, value in leaves if not path.endswith(SKIPPED_LEAF)}


def _copy_sums(frozen: bytes, specs: Sequence[adapter.InterventionSpec], seed: int, totals: List[Any]) -> None:
    twin = pickle.loads(frozen)  # noqa: S301 - bytes made by rollout_half, never read from disk
    twin._rng.seed(seed)  # noqa: SLF001 - copy only
    for step, (counts, sums) in enumerate(totals):
        if step < len(specs):
            twin.inject_event(specs[step].as_event())
        for label in event_odds._labels(twin.step()):  # noqa: SLF001
            counts[label] = counts.get(label, 0) + 1
        for path, value in _leaves(twin.get_state()).items():
            sums[path] = sums.get(path, 0.0) + value


def rollout_half(engine: Any, specs: Sequence[adapter.InterventionSpec], seeds: Sequence[int],
                 horizon: int) -> List[Tuple[Dict[str, float], Dict[str, float]]]:
    """Return per step the label odds and the mean of every leaf that all copies hold, over one set of dice."""
    totals: List[Any] = [({}, {}) for _ in range(horizon)]
    frozen = pickle.dumps(engine)
    for seed in seeds:
        _copy_sums(frozen, specs, seed, totals)
    known = set(_leaves(engine.get_state()))
    count = len(seeds)
    return [({k: v / count for k, v in counts.items()}, {k: v / count for k, v in sums.items() if k in known})
            for counts, sums in totals]


def copy_seeds(world: int, origin: int, arm: str, copies: int) -> Tuple[List[int], List[int]]:
    """Return the dice of halves A and B; the sham arm gets its own, all others share the control's."""
    base = COPY_SEED_BASE + world * 1_000_000 + origin * 10_000 + (5_000 if arm == SHAM else 0)
    half = copies // 2
    return list(range(base, base + half)), list(range(base + half, base + 2 * half))


def _halves(engine: Any, name: str, where: Tuple[int, int], plan: Plan) -> List[Any]:
    spec = _spec(name, engine.get_state(), where[1])
    specs = [] if spec is None else [spec] * plan.repeat
    return [rollout_half(engine, specs, seeds, plan.horizon) for seeds in copy_seeds(*where, name, plan.copies)]


def effects_world(job: Tuple[Optional[str], int, Plan]) -> List[Dict[str, Any]]:
    """Return every arm's rollouts from each origin of one bare world (no scheduled event)."""
    family_id, world, plan = job
    family = None if family_id is None else families.compile_family(family_id, families.load_cards())
    config = generator._config(family, world, 0, grid_002d.MASKS[0])  # noqa: SLF001
    engine = adapter.start_world(config).engine
    records = []
    for turn in range(1, max(plan.origins) + 1):
        if turn in plan.origins:
            arms = {name: _halves(engine, name, (world, turn), plan)
                    for name in (CONTROL, SHAM, *ARMS)
                    if name in (CONTROL, SHAM) or _spec(name, engine.get_state(), turn) is not None}
            records.append({"family": family_id, "origin": turn, "before": _leaves(engine.get_state()), "arms": arms})
        engine.step()
    return records


# --------------------------------------------------------------------------- start worlds


def _jittered(rng: random.Random, value: float) -> float:
    return min(1.0, max(0.0, value + rng.uniform(-JITTER, JITTER)))


def jitter_state(state: Any, rng: random.Random) -> None:
    """Shift each faction's levels and trust, and draw each conflict's phase, in place."""
    for faction in state.factions.values():
        for level in LEVELS:
            setattr(faction, level, _jittered(rng, getattr(faction, level)))
        faction.trust_scores = {other: _jittered(rng, score) for other, score in faction.trust_scores.items()}
    for conflict in state.conflicts.values():
        conflict.phase = rng.choice(START_PHASES)


def start_state(source: str, world: int) -> Any:
    """Return a start world: a used family in turn, random knobs, or random knobs plus per-faction jitter."""
    rng = random.Random(world)
    if source == "families":
        ids = (*grid_002d.TRAIN, *HELD_OUT)
        return families.compile_family(ids[world % len(ids)], families.load_cards()).build_state(world)
    state = families.build_default_scenario(scenario_id=f"study.{source}", seed=world)
    if source != "one_family":
        families.apply_positions(state, {knob: round(rng.random(), 3) for knob in families.NUMERIC_KNOBS})
    if source == "knobs_and_jitter":
        jitter_state(state, rng)
    return state


def starts_world(job: Tuple[str, int, Plan]) -> List[Dict[str, Any]]:
    """Return the label odds after each origin of one bare world built from the named source."""
    source, world, plan = job
    engine = adapter.GUMASAdvancedEngine(seed=world)
    engine.init_scenario(state=start_state(source, world), scenario_id=f"study.{source}")
    records = []
    for turn in range(1, max(START_ORIGINS) + 1):
        if turn in START_ORIGINS:
            halves = _halves(engine, CONTROL, (world, turn), plan)
            records.append({"source": source, "origin": turn, "halves": halves})
        engine.step()
    return records


# --------------------------------------------------------------------------- sizes


def _matrix(rows: Sequence[Dict[str, float]], keys: Sequence[str]) -> np.ndarray:
    return np.array([[row.get(key, 0.0) for key in keys] for row in rows])


def _size(first: np.ndarray, second: np.ndarray) -> float:
    """Return the mean over worlds of the noise-free squared length (half A times half B)."""
    return float((first * second).sum(axis=1).mean())


def _shares(train: Sequence[np.ndarray], held: Sequence[np.ndarray]) -> Dict[str, float]:
    """Return the held-out size of a quantity and the part its training mean leaves unexplained."""
    table = (train[0].mean(axis=0) + train[1].mean(axis=0)) / 2
    return {"size": _size(*held), "after_table": _size(held[0] - table, held[1] - table)}


def _pair(records: Sequence[Dict[str, Any]], arm: str, step: int, part: int, keys: Sequence[str]) -> List[np.ndarray]:
    return [_matrix([r["arms"][arm][half][step][part] for r in records], keys) for half in (0, 1)]


def _keys(records: Sequence[Dict[str, Any]], part: int) -> List[str]:
    """Return every label seen (part 0), or the leaves every origin state holds (part 1)."""
    if part == 1:
        return sorted(set.intersection(*(set(r["before"]) for r in records)))
    steps = (step[0] for r in records for halves in r["arms"].values() for half in halves for step in half)
    return sorted(set().union(*steps))


def _effect(groups: Dict[str, List[Any]], arm: str, step: int, part: int, keys: Sequence[str]) -> Dict[str, float]:
    """Return the size of an arm's effect (arm minus control) at one step, without the injected event's own label"""
    if part == 0 and arm != SHAM:
        keys = [key for key in keys if key != f"gumas.{ARMS[arm][0].value}"]
    pairs = {}
    for role, records in groups.items():
        treated, control = (_pair(records, name, step, part, keys) for name in (arm, CONTROL))
        pairs[role] = [t - c for t, c in zip(treated, control)]
    return _shares(pairs["train"], pairs["held_out"])


def _reference(groups: Dict[str, List[Any]], step: int, part: int, keys: Sequence[str]) -> Dict[str, float]:
    """Return how much bare worlds differ from the training mean at one step: the signal state alone carries."""
    pairs = {}
    for role, records in groups.items():
        base = _matrix([r["before"] for r in records], keys) if part == 1 else 0.0
        pairs[role] = [half - base for half in _pair(records, CONTROL, step, part, keys)]
    return _shares(pairs["train"], pairs["held_out"])


def _split(records: Sequence[Dict[str, Any]], arm: str) -> Dict[str, List[Any]]:
    usable = [r for r in records if arm in r["arms"]]
    return {"train": [r for r in usable if r["family"] not in HELD_OUT],
            "held_out": [r for r in usable if r["family"] in HELD_OUT]}


def _curve(measure: Callable[[int], Dict[str, float]], horizon: int) -> Dict[str, List[float]]:
    rows = [measure(step) for step in range(horizon)]
    return {name: [round(row[name], 7) for row in rows] for name in rows[0]}


def _origin_effects(rows: Sequence[Dict[str, Any]], horizon: int) -> Dict[str, Any]:
    """Return one origin's bare-world reference and the size of every arm's effect on event odds and state."""
    parts = {"events": (0, _keys(rows, 0)), "state": (1, _keys(rows, 1))}
    bare = _split(rows, CONTROL)
    entry: Dict[str, Any] = {"arms": {}, "keys": {name: len(keys) for name, (_, keys) in parts.items()}}
    entry["bare_world"] = {name: _curve(lambda s, part=part: _reference(bare, s, *part), horizon)
                           for name, part in parts.items()}
    for arm in (SHAM, *ARMS):
        groups = _split(rows, arm)
        entry["arms"][arm] = {"worlds": {role: len(items) for role, items in groups.items()}}
        if all(groups.values()):
            entry["arms"][arm].update({name: _curve(lambda s, part=part: _effect(groups, arm, s, *part), horizon)
                                       for name, part in parts.items()})
    return entry


def summarise_effects(records: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Return the effect report of every origin."""
    horizon = len(records[0]["arms"][CONTROL][0])
    return {str(origin): _origin_effects([r for r in records if r["origin"] == origin], horizon)
            for origin in sorted({r["origin"] for r in records})}


def _start_skill(tensors: Tuple[np.ndarray, np.ndarray]) -> float:
    """Return how much odds differ between worlds, as a ceiling on Brier skill over the turn clock."""
    count, mean = len(tensors[0]), (tensors[0] + tensors[1]).mean(axis=0) / 2
    first, second = (half - half.mean(axis=0) for half in tensors)
    return float((first * second).sum() / (count - 1) / (mean * (1 - mean)).sum())


def _start_signal(rows: Sequence[Dict[str, Any]]) -> Dict[str, float]:
    """Return the skill ceiling of one source and origin with its jackknife standard error over worlds."""
    keys = sorted(set().union(*(step[0] for r in rows for half in r["halves"] for step in half)))
    first, second = (np.array([_matrix([step[0] for step in r["halves"][half]], keys) for r in rows])
                     for half in (0, 1))
    left_out = np.array([_start_skill((np.delete(first, i, 0), np.delete(second, i, 0))) for i in range(len(rows))])
    error = float(np.sqrt((len(rows) - 1) * left_out.var()))
    return {"worlds": len(rows), "ceiling_brier_skill": round(_start_skill((first, second)), 6),
            "standard_error": round(error, 6)}


def summarise_starts(records: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Return the skill ceiling per start-world source and origin."""
    sources = sorted({r["source"] for r in records})
    return {source: {str(origin): _start_signal([r for r in records if (r["source"], r["origin"]) == (source, origin)])
                     for origin in START_ORIGINS} for source in sources}


# --------------------------------------------------------------------------- command line


def _run(worker: Callable[[Any], List[Any]], jobs: Sequence[Any], workers: int) -> List[Any]:
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return [record for records in pool.map(worker, jobs) for record in records]


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one part of the study and write its aggregate report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=("effects", "starts"))
    parser.add_argument("--worlds", type=int, required=True, help="worlds per family (effects) or source (starts)")
    parser.add_argument("--copies", type=int, default=32)
    parser.add_argument("--horizon", type=int, default=HORIZON)
    parser.add_argument("--origins", type=int, nargs="+", default=list(ORIGINS), help="effects: injection turns")
    parser.add_argument("--repeat", type=int, default=1, help="effects: inject the event on this many turns in a row")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    plan = Plan(args.copies, args.horizon, args.repeat, tuple(args.origins))
    seeds = range(FIRST_SEED, FIRST_SEED + args.worlds)
    if args.part == "effects":
        jobs: List[Any] = [(family, seed, plan) for seed in seeds for family in (*TRAIN, *HELD_OUT)]
        body = summarise_effects(_run(effects_world, jobs, args.workers))
    else:
        sources = ("one_family", "families", "knobs", "knobs_and_jitter")
        body = summarise_starts(_run(starts_world, [(s, seed, plan) for s in sources for seed in seeds],
                                     args.workers))
    report = {"record_type": f"asm_intervention_study_{args.part}", "study_version": STUDY_VERSION, "layer": "L2",
              "worlds": args.worlds, "plan": asdict(plan), "severity": SEVERITY, "jitter": JITTER, "result": body}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
