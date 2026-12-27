#!/usr/bin/env python3
"""Measure what hiding part of the state costs the untrained tables, and how much visible clues could win back."""

# Queue item aurora-llm-asm-003-generate-and-measure, design section 6. Train split of asm-003 only: nothing here is
# trained, and no validation or test stream is read. The start worlds are cut into two halves; everything is measured
# on one half with statistics of the other, both ways, and averaged. Three scenes
# hide all factions, every second faction or all conflicts; the first and last match the contract's evidence masks.
#     table cost:  a table adds the median change (by turn and horizon) to a field it can see. For a hidden field it
#                  can only say the median value at the target turn.
#     clue share:  the share of the spread between worlds that one visible clue explains, with the clue and its line
#                  picked on the other half. Averages of a field over the visible factions or conflicts are clues
#                  too. One clue is the least a trained model should reach, not the most.
#     knob limit:  the share a reader who knew all six drawn knobs exactly could explain before turn 1. The rest is
#                  per-faction jitter, which no visible field carries at the start.
#     event odds:  the same clue share for the one-step event odds, net of the noise of 32 copies.

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter
from dataclasses import dataclass
from operator import mul
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Optional, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_ROOT = REPO_ROOT / "GUMAS_SIM_2.5"
sys.path[:0] = [str(REPO_ROOT / "tools"), str(SIM_ROOT / "SIM_ENGINE_OUTPUTS"),
                str(SIM_ROOT / "FORGE__GUMAS_v3.0__2026-02-19")]

import asm_eval_harness as harness  # noqa: E402
import asm_run7_tables as tables  # noqa: E402

CHECK_VERSION = "asm-hidden-state-check/0.1.0"
GROUPS = ("factions", "conflicts")
# scene -> (group with hidden members, hide every nth member)
SCENES = {"nothing_hidden": ("", 1), "all_factions_hidden": ("factions", 1),
          "every_second_faction_hidden": ("factions", 2), "all_conflicts_hidden": ("conflicts", 1)}
WINDOWS = ((0, 1), (0, 5), (0, 10), (0, 20), (5, 1), (5, 5), (5, 10), (10, 1), (10, 5), (10, 10))
ORIGINS = (0, 5, 10)
FLAT = 1e-9

Vector = List[float]
Columns = Dict[str, Vector]


@dataclass(frozen=True)
class World:
    """One train stream: a snapshot per turn boundary, labels and odds per turn, and the injection turns."""

    family: str
    snaps: List[tables.Snapshot]
    labels: List[List[str]]
    odds: List[Dict[str, float]]
    injected: Tuple[int, ...] = ()


def _group(path: str) -> str:
    return path.split("/", 2)[1]


def _field(path: str) -> str:
    return tables._field(path)  # noqa: SLF001


def hidden_paths(paths: Iterable[str], scene: str) -> FrozenSet[str]:
    """Return the paths a scene hides."""
    group, every = SCENES[scene]
    names = sorted({path.split("/")[2] for path in paths if _group(path) == group})
    chosen = set(names[every - 1::every])
    return frozenset(path for path in paths if _group(path) == group and path.split("/")[2] in chosen)


def _mean(values: Sequence[float]) -> float:
    return sum(values) / len(values)


# --------------------------------------------------------------------------- table cost


def _median_levels(worlds: Sequence[World], turn: int) -> Dict[str, float]:
    return {path: statistics.median(world.snaps[turn].leaves[path] for world in worlds)
            for path in worlds[0].snaps[turn].leaves}


def _fit(worlds: Sequence[World]) -> tables.Tables:
    """Return the run-7 median tables for the reported windows."""
    streams = [world.snaps for world in worlds]

    def medians(changes: Callable[..., Any], least: int) -> Dict[Tuple[int, int], Dict[Any, float]]:
        return {window: tables._medians(streams, window, changes, least) for window in WINDOWS}  # noqa: SLF001

    return tables.Tables(medians(tables._path_changes, 1),  # noqa: SLF001
                         medians(tables._named_changes, tables.MIN_NAMED_SAMPLES),  # noqa: SLF001
                         medians(tables._phase_changes, tables.MIN_PHASE_SAMPLES))  # noqa: SLF001


def _clamped(path: str, value: float) -> float:
    return value if _field(path) == tables.COUNTER else min(1.0, max(0.0, value))


def _window_errors(worlds: Sequence[World], fitted: tables.Tables, levels: Dict[str, float],
                   window: Tuple[int, int]) -> Dict[str, List[float]]:
    """Return path -> its mean absolute error when it is seen and when it is hidden."""
    totals = {path: [0.0, 0.0] for path in levels}
    for world in worlds:
        before, after = world.snaps[window[0]], world.snaps[sum(window)]
        phases = {"conflicts": {name: {"phase": phase} for name, phase in before.phases.items()}}
        changes = tables._changes(phases, window, fitted, "phase")  # noqa: SLF001
        for path, truth in after.leaves.items():
            guess = _clamped(path, before.leaves[path] + changes.get(path, 0.0))
            totals[path][0] += abs(guess - truth) / len(worlds)
            totals[path][1] += abs(levels[path] - truth) / len(worlds)
    return totals


def _scene_cost(sides: Sequence[Dict[str, List[float]]], scene: str) -> Dict[str, float]:
    """Return a scene's error over the whole state, and over its hidden fields if they were seen and as hidden."""
    hidden = hidden_paths(sides[0], scene)
    cost = {"state": _mean([errors[path in hidden] for side in sides for path, errors in side.items()])}
    if hidden:
        for kind, name in enumerate(("hidden_fields_if_seen", "hidden_fields")):
            cost[name] = _mean([side[path][kind] for side in sides for path in hidden])
    return {name: round(value, 6) for name, value in cost.items()}


def table_cost(halves: Sequence[Sequence[World]]) -> Dict[str, Any]:
    """Return the table's state error per window and scene."""
    fits = [_fit(half) for half in halves]
    report = {}
    for window in WINDOWS:
        sides = [_window_errors(halves[1 - side], fits[side], _median_levels(halves[side], sum(window)), window)
                 for side in (0, 1)]
        report[f"turn_{window[0] + 1}_step_{window[1]}"] = {scene: _scene_cost(sides, scene) for scene in SCENES}
    return report


# --------------------------------------------------------------------------- clues


def clue_columns(worlds: Sequence[World], turn: int, scene: str) -> Columns:
    """Return every clue visible before a turn: fields and their averages, conflict phases, and events so far."""
    paths = list(worlds[0].snaps[0].leaves)
    seen = sorted(set(paths) - hidden_paths(paths, scene))
    columns: Columns = {}
    for name, at in (("now", turn), ("start", 0)):
        fields = _levels(worlds, at, seen)
        for clues in (fields, _averages(fields)):
            columns.update({f"{name}{path}": column for path, column in clues.items()})
    if SCENES[scene][0] != "conflicts":
        columns.update(_phase_columns(worlds, turn))
    columns.update(_event_columns(worlds, turn))
    return columns


def _levels(worlds: Sequence[World], turn: int, paths: Iterable[str]) -> Columns:
    return {path: [world.snaps[turn].leaves[path] for world in worlds] for path in paths}


def _averages(fields: Columns) -> Columns:
    """Return, per field name, its average over the visible factions or conflicts."""
    found: Dict[str, List[Vector]] = {}
    for path, column in fields.items():
        found.setdefault(_field(path), []).append(column)
    return {f"/average/{field}": [_mean(row) for row in zip(*columns)] for field, columns in found.items()}


def _event_columns(worlds: Sequence[World], turn: int) -> Columns:
    """Return how often each label has occurred so far."""
    counts = [Counter(label for seen in world.labels[:turn] for label in seen) for world in worlds]
    return {f"events/{label}": [float(count[label]) for count in counts] for label in sorted(set().union(*counts))}


def _phase_columns(worlds: Sequence[World], turn: int) -> Columns:
    pairs = sorted({pair for world in worlds for pair in world.snaps[turn].phases.items()})
    return {f"phase/{name}/{phase}": [float(world.snaps[turn].phases.get(name) == phase) for world in worlds]
            for name, phase in pairs}


@dataclass(frozen=True)
class Standard:
    """A column's mean and length on the picking half, and the centred column on both halves."""

    norm: float
    fitted: Vector
    scored: Vector


def _standard(column: Vector, cut: int) -> Standard:
    """Centre a column on the mean of its first cut values."""
    centre = _mean(column[:cut])
    fitted, scored = [v - centre for v in column[:cut]], [v - centre for v in column[cut:]]
    return Standard(sum(map(mul, fitted, fitted)) ** 0.5, fitted, scored)


def _best_line(target: Standard, clues: Dict[str, Standard]) -> Tuple[Optional[str], float]:
    """Return the clue most correlated with the target on the picking half, and the slope of its line."""
    best, slope, strength = None, 0.0, 0.0
    for name, clue in clues.items():
        dot = sum(map(mul, target.fitted, clue.fitted))
        if abs(dot) / clue.norm > strength:
            best, slope, strength = name, dot / clue.norm**2, abs(dot) / clue.norm
    return best, slope


def explained(target: Vector, clues: Dict[str, Standard], cut: int) -> Tuple[float, float, Optional[str]]:
    """Return the held-out squared error with one clue, the squared error without any, and the clue."""
    centred = _standard(target, cut)
    name, slope = _best_line(centred, clues)
    total = sum(map(mul, centred.scored, centred.scored))
    if name is None:
        return total, total, None
    left = [value - slope * clue for value, clue in zip(centred.scored, clues[name].scored)]
    return sum(map(mul, left, left)), total, name


def _usable(columns: Columns, cut: int) -> Dict[str, Standard]:
    clues = {name: _standard(column, cut) for name, column in columns.items()}
    return {name: clue for name, clue in clues.items() if clue.norm > FLAT}


def _clue_shares(halves: Sequence[Sequence[World]], turn: int, scene: str,
                 targets: Callable[[Sequence[World]], Columns], scale: Callable[[str], str]) -> Dict[str, Any]:
    """Return, per kind of target, the summed squared errors with and without one clue, both ways round."""
    sums: Dict[str, List[float]] = {}
    for side in (0, 1):
        worlds, cut = [*halves[side], *halves[1 - side]], len(halves[side])
        clues = _usable(clue_columns(worlds, turn, scene), cut)
        for name, column in targets(worlds).items():
            left, total, _ = explained(column, clues, cut)
            row = sums.setdefault(scale(name), [0.0, 0.0])
            row[0] += left
            row[1] += total
    return sums


def _share(left: float, total: float) -> float:
    return round(1 - left / total, 3)


def hidden_field_clues(halves: Sequence[Sequence[World]], turn: int, scene: str) -> Dict[str, float]:
    """Return, per hidden field, the share of its spread between worlds that one visible clue explains."""
    def targets(worlds: Sequence[World]) -> Columns:
        return _levels(worlds, turn, sorted(hidden_paths(worlds[0].snaps[0].leaves, scene)))

    sums = _clue_shares(halves, turn, scene, targets, _field)
    return {field: _share(left, total) for field, (left, total) in sorted(sums.items()) if total > FLAT}


# --------------------------------------------------------------------------- event odds


def _odds_noise(worlds: Sequence[World], turn: int, label: str, copies: int) -> float:
    """Return the squared error that a finite number of copies alone adds to a label's odds."""
    shares = [world.odds[turn].get(label, 0.0) for world in worlds]
    return sum(share * (1 - share) for share in shares) / (copies - 1)


def event_clues(halves: Sequence[Sequence[World]], turn: int, copies: int) -> Dict[str, Any]:
    """Return the share of the true spread of next-turn event odds that one visible clue explains."""
    # An injected event is certain on its own turn, which says nothing about the state, so those worlds are left out.
    halves = [[world for world in half if turn + 1 not in world.injected] for half in halves]
    worlds = [*halves[0], *halves[1]]
    labels = sorted({label for world in worlds for label in world.odds[turn]})
    noise = sum(_odds_noise(worlds, turn, label, copies) for label in labels)

    def targets(chosen: Sequence[World]) -> Columns:
        return {label: [world.odds[turn].get(label, 0.0) for world in chosen] for label in labels}

    entry: Dict[str, Any] = {"worlds": len(worlds)}
    for scene in SCENES:
        left, total = _clue_shares(halves, turn, scene, targets, lambda _: "all")["all"]
        entry[scene] = round((total - left) / (total - noise), 3)
        entry["true_variance_per_world"] = round((total - noise) / len(worlds), 6)
    return entry


# --------------------------------------------------------------------------- knob limit


def _spread(rows: Sequence[Dict[str, float]]) -> Dict[str, float]:
    """Return field -> variance between worlds, summed over the paths of that field."""
    found: Dict[str, float] = {}
    for path in rows[0]:
        found[_field(path)] = found.get(_field(path), 0.0) + statistics.pvariance([row[path] for row in rows])
    return found


def _missed(actual: Dict[str, float], known: Dict[str, float]) -> Dict[str, float]:
    return {path: value - known[path] for path, value in actual.items()}


def _absolute_error(rows: Sequence[Dict[str, float]]) -> float:
    """Return the mean absolute distance of the faction fields from their medians."""
    paths = [path for path in rows[0] if _group(path) == "factions"]
    centres = {path: statistics.median(row[path] for row in rows) for path in paths}
    return round(_mean([abs(row[path] - centres[path]) for row in rows for path in paths]), 6)


def knob_limit(families: Sequence[str], grid: Any) -> Dict[str, Any]:
    """Return what knowing the six knobs exactly would explain of the start: spread per field, and faction error."""
    drawn = [world for _, world in grid.worlds() if world.family_id in set(families)]
    actual = [_start_leaves(world) for world in drawn]
    missed = [_missed(row, _start_leaves(type(world)(world.draw_seed, 0.0))) for row, world in zip(actual, drawn)]
    total, left = _spread(actual), _spread(missed)
    return {"share": {field: _share(left[field], value) for field, value in sorted(total.items()) if value > FLAT},
            "faction_error_without_knobs": _absolute_error(actual), "faction_error_with_knobs": _absolute_error(missed)}


def _start_leaves(world: Any) -> Dict[str, float]:
    import asm_world_adapter as adapter

    state = adapter.world_slice(world.build_state(world.draw_seed))
    return _tracked(tables._numeric(state))  # noqa: SLF001


# --------------------------------------------------------------------------- loading


def _tracked(leaves: Dict[str, float]) -> Dict[str, float]:
    """Keep faction and conflict fields."""
    return {path: value for path, value in leaves.items() if _group(path) in GROUPS}


def _start_fields_only(snaps: Sequence[tables.Snapshot]) -> List[tables.Snapshot]:
    """Keep the fields present at the start: treaties and new conflicts differ per world and have no fixed column."""
    start = _tracked(snaps[0].leaves)
    return [tables.Snapshot({path: snap.leaves[path] for path in start},
                            {name: snap.phases[name] for name in snaps[0].phases}) for snap in snaps]


def _world(stream: Any, odds: Dict[str, Dict[str, float]]) -> World:
    injected = [turn for turn, item in zip(stream.turns, stream.interventions)
                if item.get("intervention_type") != "gumas.none"]
    snaps = _start_fields_only(tables.snapshots(stream))
    return World(stream.family, snaps, [sorted(set(labels)) for labels in stream.labels],
                 [odds[f"{stream.stream_id}.t{turn:02d}"] for turn in stream.turns], tuple(injected))


def load_worlds(manifest: Path, episodes: Path, splits: Path, odds: Path) -> Tuple[Dict[str, Any], List[World]]:
    """Return the sealed manifest and the train worlds; no held-out stream is kept."""
    sealed = json.loads(manifest.read_text(encoding="utf-8"))
    harness.verify_shard(sealed, episodes)
    harness.verify_artifact(sealed, splits, "splits.json")
    families = json.loads(splits.read_text(encoding="utf-8"))["families"]
    with odds.open(encoding="utf-8") as handle:
        by_episode = {row["episode_id"]: row["event_probabilities"] for row in map(json.loads, handle)}
    streams = tables._streams(episodes, lambda family: families[family] == "train")  # noqa: SLF001
    return sealed, [_world(stream, by_episode) for stream in streams]


def split_halves(worlds: Sequence[World]) -> List[List[World]]:
    """Cut the worlds in two by position in pairs, so each half has streams with and without an intervention."""
    return [[world for index, world in enumerate(worlds) if index // 2 % 2 == side] for side in (0, 1)]


def _hidden_shares(halves: Sequence[Sequence[World]], turn: int) -> Dict[str, Dict[str, float]]:
    return {scene: hidden_field_clues(halves, turn, scene) for scene, (group, _) in SCENES.items() if group}


def build_report(worlds: Sequence[World], copies: int) -> Dict[str, Any]:
    """Return every measurement on the train worlds."""
    halves = split_halves(worlds)
    return {
        "record_type": "asm_hidden_state_check", "check_version": CHECK_VERSION, "training_performed": False,
        "split": "train", "layer": "L2", "worlds": len(worlds),
        "table_state_error": table_cost(halves),
        "hidden_field_share_one_clue": {f"before_turn_{turn + 1}": _hidden_shares(halves, turn) for turn in ORIGINS},
        "event_odds_share_one_clue": {f"turn_{turn + 1}": event_clues(halves, turn, copies) for turn in ORIGINS},
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Measure the train split of a sealed drawn-world dataset and write the report."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--odds", "--out"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--copies", type=int, default=32, help="engine copies behind each odds record")
    args = parser.parse_args(argv)
    sealed, worlds = load_worlds(args.manifest, args.episodes, args.splits, args.odds)
    import asm_003_grid as grid

    report = {"dataset_id": sealed["dataset_id"], "odds_sha256": harness.sha256_file(args.odds),
              **build_report(worlds, args.copies),
              "start_if_knobs_known": knob_limit([world.family for world in worlds], grid)}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
