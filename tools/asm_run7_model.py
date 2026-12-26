#!/usr/bin/env python3
"""ASM run-7 event head: ridge regression of event odds minus the turn clock, read directly per horizon."""

# Design: reports/analysis/aurora_llm/asm_run7/ASM_RUN7_DESIGN__2026-12-26.md section 4. One ridge per step k predicts
# (one-step odds at turn played + k) - (clock rate of that turn) from the origin only: numeric state fields as
# deviations from the train mean after the same number of turns, the phase of each named conflict, the previous turn's
# label residual and the turn fraction (feature set A), plus hinge terms on low faction stability and economy (set B).
# Belief values are never read. State needs no weights: it is the phase table of tools/asm_run7_tables.py.

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, NamedTuple, Optional, Sequence, Set, Tuple

import asm_run1_train as run1
import asm_run7_tables as tables

HEAD_VERSION = "asm-run7-event-head/0.1.0"
TURNS = 20
HINGE_FIELDS = ("economic_strength", "population_stability")
HINGE_QUANTILES = (0.10, 0.25)
FEATURE_SETS = ("A", "B")

Record = Dict[str, Any]
Odds = Dict[str, float]


class Row(NamedTuple):
    """What the learner sees of one origin, plus the training target of the turn that follows it."""

    stream: str
    played: int
    leaves: Dict[str, float]
    phases: Dict[str, str]
    previous: Optional[Tuple[str, ...]]
    odds: Odds
    labels: Tuple[str, ...]


def origin_row(state: Record, played: int, previous: Optional[Sequence[str]], stream: str = "") -> Row:
    """Return the input part of a row: the origin state and the labels of the turn before it."""
    return Row(stream, played, tables._numeric(state), tables._phases(state),  # noqa: SLF001
               None if previous is None else tuple(previous), {}, ())


@dataclass(frozen=True)
class Encoder:
    """Feature order and train statistics; everything here is fitted on the train split only."""

    paths: List[str]
    means: List[Dict[str, float]]
    phases: List[Tuple[str, str]]
    labels: List[str]
    clock: List[Odds]
    hinges: List[Tuple[str, float]]

    def width_a(self) -> int:
        """Return the number of feature-set A columns."""
        return len(self.paths) + len(self.phases) + len(self.labels) + 1

    def features(self, row: Row) -> List[float]:
        """Return the feature-set B row; its first width_a() columns are feature set A."""
        mean = self.means[row.played]
        values = [row.leaves[p] - mean[p] if p in row.leaves and p in mean else 0.0 for p in self.paths]
        values += [float(row.phases.get(name) == phase) for name, phase in self.phases]
        values += self._previous(row) + [row.played / TURNS]
        return values + [max(0.0, limit - row.leaves[path]) if path in row.leaves else 0.0
                         for path, limit in self.hinges]

    def _previous(self, row: Row) -> List[float]:
        if row.previous is None or row.played == 0:
            return [0.0] * len(self.labels)
        rates, seen = self.clock[row.played - 1], set(row.previous)
        return [float(label in seen) - rates.get(label, 0.0) for label in self.labels]

    def clock_odds(self, turn: int) -> List[float]:
        """Return the clock's event rates of a turn (1 to 20) in label order."""
        return [self.clock[turn - 1].get(label, 0.0) for label in self.labels]


def _turn_means(rows: Sequence[Row]) -> List[Dict[str, float]]:
    sums: List[Dict[str, float]] = [defaultdict(float) for _ in range(TURNS)]
    counts: List[Dict[str, int]] = [defaultdict(int) for _ in range(TURNS)]
    for row in rows:
        for path, value in row.leaves.items():
            sums[row.played][path] += value
            counts[row.played][path] += 1
    return [{path: total / count[path] for path, total in turn.items()} for turn, count in zip(sums, counts)]


def _hinges(rows: Sequence[Row], paths: Sequence[str]) -> List[Tuple[str, float]]:
    np = run1._np()  # noqa: SLF001
    chosen = [p for p in paths if p.startswith("/factions/") and p.rsplit("/", 1)[-1] in HINGE_FIELDS]
    found = []
    for path in chosen:
        values = [row.leaves[path] for row in rows if path in row.leaves]
        found += [(path, float(limit)) for limit in np.quantile(values, HINGE_QUANTILES)]
    return found


def fit_encoder(rows: Sequence[Row], clock: Record) -> Encoder:
    """Return the encoder of the train rows and the pinned clock."""
    rates = [dict(clock["by_turn"][str(turn)]["label_rates"]) for turn in range(1, TURNS + 1)]
    paths = sorted({path for row in rows for path in row.leaves})
    labels: Set[str] = set().union(*rates, *(row.odds for row in rows))
    phases = sorted({item for row in rows for item in row.phases.items()})
    return Encoder(paths, _turn_means(rows), phases, sorted(labels), rates, _hinges(rows, paths))


@dataclass(frozen=True)
class StepHead:
    """The ridge of one step and the feature set it reads."""

    feature_set: str
    ridge: run1.RidgeModel


@dataclass(frozen=True)
class EventModel:
    """The encoder, one head per step and the label threshold of the one-step gate."""

    encoder: Encoder
    heads: List[StepHead]
    threshold: float

    def odds(self, row: Row, step: int) -> Odds:
        """Return the event odds of the turn a number of steps after the origin."""
        np = run1._np()  # noqa: SLF001
        x = np.array([self.encoder.features(row)])
        values = head_odds(self.heads[step - 1], x, np.array([self.encoder.clock_odds(row.played + step)]),
                           self.encoder.width_a())[0]
        return {label: round(float(p), 6) for label, p in zip(self.encoder.labels, values)}


def head_odds(head: StepHead, x: Any, clock: Any, width_a: int) -> Any:
    """Return clock rates plus the head's residual, clipped to [0, 1]."""
    used = x[:, :width_a] if head.feature_set == "A" else x
    return run1._np().clip(clock + head.ridge.predict(used), 0.0, 1.0)  # noqa: SLF001


# --------------------------------------------------------------------------- training data


@dataclass(frozen=True)
class StepData:
    """Aligned arrays of one step: features, clock rates and one-step odds of the target turn."""

    x: Any
    clock: Any
    odds: Any


def step_data(rows: Sequence[Row], encoder: Encoder, x: Any) -> List[StepData]:
    """Return the arrays of every step, pooled over the origins whose target turn exists."""
    odds = {(row.stream, row.played): [row.odds.get(label, 0.0) for label in encoder.labels] for row in rows}
    return [_one_step(rows, encoder, x, odds, step) for step in range(1, TURNS + 1)]


def _one_step(rows: Sequence[Row], encoder: Encoder, x: Any, odds: Dict[Tuple[str, int], List[float]],
              step: int) -> StepData:
    np = run1._np()  # noqa: SLF001
    keep = [i for i, row in enumerate(rows) if row.played + step <= TURNS]
    return StepData(x[keep], np.array([encoder.clock_odds(rows[i].played + step) for i in keep]),
                    np.array([odds[(rows[i].stream, rows[i].played + step - 1)] for i in keep]))


def matrix(rows: Iterable[Row], encoder: Encoder) -> Any:
    """Return the feature-set B matrix of rows."""
    return run1._np().array([encoder.features(row) for row in rows])  # noqa: SLF001


def select_head(train: StepData, select: StepData, width_a: int,
                grid: Sequence[float]) -> Tuple[StepHead, List[Record]]:
    """Return the head with the lowest squared error against the selection odds (first on ties), and the sweep."""
    sweep, best = [], None
    for name in FEATURE_SETS:
        x = train.x[:, :width_a] if name == "A" else train.x
        for alpha in grid:
            head = StepHead(name, run1.fit_ridge(x, train.odds - train.clock, alpha))
            error = float(((head_odds(head, select.x, select.clock, width_a) - select.odds) ** 2).mean())
            sweep.append({"feature_set": name, "alpha": alpha, "squared_error": round(error, 9)})
            if best is None or error < best[0]:
                best = (error, head)
    return best[1], sweep


# --------------------------------------------------------------------------- checkpoint


def save(model: EventModel, out: Path) -> List[Path]:
    """Write the encoder (JSON) and the ridge weights (npz); return both paths."""
    encoder = dict(vars(model.encoder), version=HEAD_VERSION, threshold=model.threshold,
                   feature_sets=[head.feature_set for head in model.heads])
    encoder_path, weights_path = out / "event_encoder.json", out / "event_heads.npz"
    encoder_path.write_text(json.dumps(encoder, sort_keys=True) + "\n", encoding="utf-8")
    arrays = {f"{name}_{i}": getattr(head.ridge, name) for i, head in enumerate(model.heads)
              for name in ("mean", "scale", "weights", "intercept", "alpha")}
    run1._np().savez(weights_path, **arrays)  # noqa: SLF001
    return [encoder_path, weights_path]


def load(out: Path) -> EventModel:
    """Read a model written by save."""
    raw = json.loads((out / "event_encoder.json").read_text(encoding="utf-8"))
    if raw["version"] != HEAD_VERSION:
        raise ValueError(f"unknown event head version {raw['version']}")
    encoder = Encoder(raw["paths"], raw["means"], [tuple(p) for p in raw["phases"]], raw["labels"], raw["clock"],
                      [(path, limit) for path, limit in raw["hinges"]])
    data = run1._np().load(out / "event_heads.npz")  # noqa: SLF001
    heads = []
    for i, name in enumerate(raw["feature_sets"]):
        parts = [data[f"{part}_{i}"] for part in ("mean", "scale", "weights", "intercept")]
        heads.append(StepHead(name, run1.RidgeModel(*parts, float(data[f"alpha_{i}"]))))
    return EventModel(encoder, heads, raw["threshold"])
