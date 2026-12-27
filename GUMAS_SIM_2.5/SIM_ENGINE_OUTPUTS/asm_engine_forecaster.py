"""Forecast GUMAS with its own engine from visible state only, drawing everything it cannot see."""

# Queue item aurora-llm-gumas-engine-forecast. Nothing is trained. The forecaster runs N engines ("guesses"). Each
# starts from a world drawn from the asm-drawn-worlds prior with a seed of its own, takes over every value the evidence
# shows and is stepped alongside the observed turns; after each turn the shown values are taken over again, so only what
# nobody can see (leaders, war costs, technology, spy networks, unrest, and any hidden factions or conflicts) stays a
# guess. A forecast copies the guesses, runs them ahead and reports event odds and medians.
# It may read: the visible part of the world slice at each turn boundary so far, and the event schedule, which is an
# input of the contract. It never gets the start world, its draw seed or knobs, the engine that made the data, or its
# dice. Knowing the engine's rules, its standing cast and the shape of the prior is assumed and stated in the design.
# L2 only.

from __future__ import annotations

import copy
import functools
import statistics
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, Iterable, List, Sequence, Set, Tuple, Type

import asm_drawn_worlds as drawn
import asm_world_adapter as adapter
import gumas_versions as versions
from engine_advanced import GUMASAdvancedEngine
from models import ConflictPhase, ConflictState, GUMASState, TreatyPhase, TreatyState

FORECASTER_VERSION = "asm-engine-forecaster/0.1.0"
DEFAULT_GUESSES = 64
# Prior draws and dice of the guesses; far from every world seed (up to 100,000s) and branch seed in use.
PRIOR_SEED_BASE = 900_000_000
DICE_SEED_BASE = 9_000_000_000_011
# Knob settings to choose the guesses from: those that fit the shown start best are kept.
CANDIDATES = 1024
# The engine's de-escalation formula: weight of internal pressure, and what an offered mediation adds.
PRESSURE_WEIGHT, MEDIATION_BONUS = 0.25, 0.2
# War costs of a conflict that broke out mid-run: the engine's 0.3 plus its rise at a middling severity of 0.5.
OUTBREAK_COSTS = (0.4, 0.45)

Slice = Dict[str, Any]
Schedule = Sequence[adapter.InterventionSpec]


def visible_part(world_slice: Slice, hidden_groups: FrozenSet[str], hidden_factions: FrozenSet[str]) -> Slice:
    """Return the slice without what is hidden; an absent group means unseen, an empty one means none."""
    shown = {group: dict(items) for group, items in world_slice.items() if group not in hidden_groups}
    if "factions" in shown:
        shown["factions"] = {name: item for name, item in shown["factions"].items() if name not in hidden_factions}
    return shown


# --------------------------------------------------------------------------- taking over what is shown


def _parties(entity_id: str, factions: Iterable[str]) -> List[str]:
    """Return the two factions named in an engine-made id such as conflict_a_b_7."""
    names, body = set(factions), entity_id.split("_", 1)[1].rsplit("_", 1)[0]
    for index, letter in enumerate(body):
        if letter == "_" and body[:index] in names and body[index + 1:] in names:
            return [body[:index], body[index + 1:]]
    raise ValueError(f"no two factions in id {entity_id!r}")


def _new_conflict(conflict_id: str, state: GUMASState) -> ConflictState:
    parties = _parties(conflict_id, state.factions)
    return ConflictState(conflict_id, parties, war_cost_estimate=dict(zip(parties, OUTBREAK_COSTS)))


def _new_treaty(treaty_id: str, state: GUMASState) -> TreatyState:
    return TreatyState(treaty_id, _parties(treaty_id, state.factions))


def _match_ids(held: Dict[str, Any], shown: Slice, state: GUMASState, make: Any) -> None:
    """Drop entities that are not there and add those that are, in the shown order."""
    kept = {name: held[name] if name in held else make(name, state) for name in shown}
    held.clear()
    held.update(kept)


def _set_fields(entity: Any, shown: Slice, phases: Any) -> None:
    for name, value in shown.items():
        setattr(entity, name, phases(value) if name == "phase" else value)


def take_over(state: GUMASState, shown: Slice) -> None:
    """Overwrite a guess with every value the evidence shows."""
    for name, fields in shown.get("factions", {}).items():
        _set_fields(state.factions[name], dict(fields, trust_scores=dict(fields["trust_scores"])), None)
    if "conflicts" in shown:
        _match_ids(state.conflicts, shown["conflicts"], state, _new_conflict)
        for name, fields in shown["conflicts"].items():
            _set_fields(state.conflicts[name], fields, ConflictPhase)
    if "treaties" in shown:
        _match_ids(state.treaties, shown["treaties"], state, _new_treaty)
        for name, fields in shown["treaties"].items():
            _set_fields(state.treaties[name], fields, TreatyPhase)


def learn_pressure(state: GUMASState, shown: Slice) -> None:
    """Correct each conflict's unseen mediation and pressure so that its de-escalation odds match the shown ones."""
    for name, fields in shown.get("conflicts", {}).items():
        conflict = state.conflicts.get(name)
        if conflict is None:
            continue
        gap = fields["deescalation_probability"] - conflict.deescalation_probability
        if abs(gap) > 0.75 * MEDIATION_BONUS and conflict.mediation_available == (gap < 0):
            conflict.mediation_available = gap > 0
            gap -= MEDIATION_BONUS if gap > 0 else -MEDIATION_BONUS
        for party, pressure in conflict.internal_pressure.items():
            conflict.internal_pressure[party] = min(1.0, max(0.0, pressure + gap / PRESSURE_WEIGHT))


# --------------------------------------------------------------------------- guesses


@functools.lru_cache(maxsize=None)
def _unshifted(seed: int) -> Dict[str, float]:
    """Return the faction fields of a prior world with its knobs set but no per-faction shift."""
    return dict(_faction_numbers(drawn.DrawnWorld(seed, 0.0).build_state(seed)))


def _misfit(seed: int, shown: Dict[str, float], jitter: float) -> float:
    """Return how far the shown start lies outside what a knob setting allows."""
    centre = _unshifted(seed)
    return sum(max(0.0, abs(value - centre[path]) - jitter) for path, value in shown.items())


def fitting_seeds(shown: Slice, guesses: int, jitter: float) -> List[int]:
    """Return the prior seeds whose knobs fit the shown factions best; ties go to the first ones."""
    seeds = range(PRIOR_SEED_BASE, PRIOR_SEED_BASE + CANDIDATES)
    numbers = {f"/factions/{name}/{field}": fields[field]
               for name, fields in shown.get("factions", {}).items() for field in drawn.LEVELS}
    numbers.update({f"/factions/{name}/trust_scores/{other}": trust
                    for name, fields in shown.get("factions", {}).items()
                    for other, trust in fields["trust_scores"].items()})
    return sorted(seeds, key=lambda seed: (round(_misfit(seed, numbers, jitter), 9), seed))[:guesses]


class _Quiet:
    """Leaves out an engine's audit trail, which no rule reads: about a third faster, same turns."""

    def _stable_payload_hash(self, payload: Dict[str, Any]) -> str:
        return ""

    def _build_event_atom(self, **_: Any) -> Dict[str, Any]:
        return {}


@functools.lru_cache(maxsize=None)
def quiet_engine(version: str) -> Type[GUMASAdvancedEngine]:
    """Return a GUMAS version's engine without its audit trail."""
    return type("QuietEngine", (_Quiet, versions.engine_class(version)), {})


def _forget_records(engine: GUMASAdvancedEngine) -> None:
    """Drop the engine's logs, which no rule reads, so that copies stay cheap."""
    engine.get_state().history.clear()
    engine._advanced_history.clear()  # noqa: SLF001
    engine._event_ledger_records.clear()  # noqa: SLF001


def _start_guess(seed: int, shown: Slice, jitter: float, version: str) -> GUMASAdvancedEngine:
    state = drawn.DrawnWorld(seed, jitter).build_state(seed)
    take_over(state, shown)
    engine = quiet_engine(version)(seed=seed)
    engine.init_scenario(state=state)
    engine.get_v3_state().l2_state = None  # a file listing that no rule reads
    return engine


def _labels(result: Any) -> Set[str]:
    base = result.base_result
    return {f"gumas.{event.event_type.value}" for event in (*base.events_processed, *base.events_generated)} | {
        f"gumas.v3.{event.get('type', 'UNKNOWN')}" for event in result.v3_result.v3_events}


def _step(engine: GUMASAdvancedEngine, schedule: Schedule) -> Set[str]:
    """Step a guess once with whatever is scheduled and return its event labels."""
    upcoming = engine.get_state().turn + 1
    for spec in schedule:
        if spec.turn == upcoming:
            engine.inject_event(spec.as_event())
    labels = _labels(engine.step())
    _forget_records(engine)
    return labels


@dataclass(frozen=True)
class StepForecast:
    """One step ahead: label -> odds, and leaf path -> median over the guesses that have it."""

    odds: Dict[str, float]
    medians: Dict[str, float]


def _faction_numbers(state: GUMASState) -> Iterable[Tuple[str, float]]:
    for name, faction in state.factions.items():
        for field in adapter.BOUNDED_FIELDS:
            yield f"/factions/{name}/{field}", getattr(faction, field)
        for other, trust in faction.trust_scores.items():
            yield f"/factions/{name}/trust_scores/{other}", trust


def _numbers(state: GUMASState) -> Iterable[Tuple[str, float]]:
    """Yield the numeric faction and conflict fields of the world slice."""
    yield from _faction_numbers(state)
    for name, conflict in state.conflicts.items():
        for field in adapter.CONFLICT_FIELDS[1:]:
            yield f"/conflicts/{name}/{field}", getattr(conflict, field)


def _summary(labelled: Sequence[Set[str]], states: Iterable[GUMASState]) -> StepForecast:
    odds: Dict[str, int] = {}
    values: Dict[str, List[float]] = {}
    for label in (label for labels in labelled for label in labels):
        odds[label] = odds.get(label, 0) + 1
    for state in states:
        for path, value in _numbers(state):
            values.setdefault(path, []).append(value)
    return StepForecast({label: count / len(labelled) for label, count in sorted(odds.items())},
                        {path: statistics.median(found) for path, found in sorted(values.items())})


class EngineForecaster:
    """Guesses that follow the evidence turn by turn and can be run ahead at any point."""

    def __init__(self, first: Slice, schedule: Schedule, guesses: int = DEFAULT_GUESSES,
                 jitter: float = drawn.JITTER, version: str = versions.PLAIN) -> None:
        """Start the guesses, played with one GUMAS version, from what the evidence shows before turn 1."""
        self._schedule = tuple(schedule)
        self._engines = [_start_guess(seed, first, jitter, version)
                         for seed in fitting_seeds(first, guesses, jitter)]
        self._turn = 0

    def _roll(self, engine: GUMASAdvancedEngine, index: int, ahead: int) -> None:
        versions.reseed(engine, DICE_SEED_BASE + self._turn * 1_000_000 + ahead * 100_000 + index)

    def observe(self, shown: Slice) -> None:
        """Play one turn on every guess, then take over what the evidence shows after it."""
        for index, engine in enumerate(self._engines):
            self._roll(engine, index, 0)
            _step(engine, self._schedule)
            learn_pressure(engine.get_state(), shown)
            take_over(engine.get_state(), shown)
        self._turn += 1

    def forecast(self, horizon: int) -> List[StepForecast]:
        """Return the next turns as the guesses play them; the guesses themselves do not move."""
        copies = [copy.deepcopy(engine) for engine in self._engines]
        for index, engine in enumerate(copies):
            self._roll(engine, index, 1)
        states = [engine.get_state() for engine in copies]
        return [_summary([_step(engine, self._schedule) for engine in copies], states) for _ in range(horizon)]
