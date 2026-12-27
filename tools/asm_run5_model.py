#!/usr/bin/env python3
"""ASM run-5 changes to the run-4 model: intervention flag, event-head inputs, bounds-aware increments."""

# Predeclared in reports/analysis/aurora_llm/asm_run5/ASM_RUN5_DESIGN__2026-12-21.md section 3. Run 5 is run 4 with
# exactly three changes, each a pure transform on serialized rows or increment matrices:
#   1. Intervention flag: the run-1 feature is truthiness, so the no-op record turned it on every turn. Run 5 sets
#      it to 1 only when the intervention type is not gumas.none.
#   2. Event head inputs: state, intervention flag and turn fraction only. No previous labels or increments, so the
#      head cannot drift on its own guesses in a rollout.
#   3. Bounds-aware increments: on the [0, 1] faction fields (asm_rollout_harness.BOUNDED_FIELDS and trust scores)
#      each predicted increment is applied as clamp(state + inc, 0, 1) - state.
# Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).

from __future__ import annotations

import dataclasses
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run4_events as events  # noqa: E402

MODEL_VERSION = "asm-run5-changes/0.1.0"
NO_INTERVENTION = "gumas.none"
BOUNDED_FIELDS = ("military_strength", "economic_strength", "technology_level", "population_stability", "reputation")
LOWER, UPPER = 0.0, 1.0

Episode = Dict[str, Any]


def intervention_flag(episode: Episode) -> float:
    """Return 1.0 only for a real intervention: present and not the gumas.none no-op record."""
    intervention = episode["input"].get("intervention") or {}
    kind = intervention.get("intervention_type")
    return 1.0 if kind not in (None, NO_INTERVENTION) else 0.0


def intervention_column(vocab: feats.Vocabulary) -> int:
    """Return the feature index of the intervention flag (after state, increments, labels and beliefs)."""
    return len(vocab.state_paths) + len(vocab.increment_paths) + len(vocab.labels) + len(vocab.belief_keys)


def head_columns(vocab: feats.Vocabulary) -> List[int]:
    """Return the event-head input columns: every state column, the intervention flag and the turn fraction."""
    flag = intervention_column(vocab)
    return list(range(len(vocab.state_paths))) + [flag, flag + 1]


def corrected_x(x: Any, ids: Sequence[str], episodes: Dict[str, Episode], vocab: feats.Vocabulary) -> Any:
    """Return a copy of feature rows with the intervention column replaced by intervention_flag."""
    fixed = x.copy()
    column = intervention_column(vocab)
    for row, episode_id in enumerate(ids):
        fixed[row, column] = intervention_flag(episodes[episode_id])
    return fixed


def corrected_blocks(block: model.Blocks, episodes: Dict[str, Episode], vocab: feats.Vocabulary) -> model.Blocks:
    """Return the block with the corrected intervention flag (persistence columns are unaffected)."""
    return dataclasses.replace(block, x=corrected_x(block.x, block.ids, episodes, vocab))


def is_bounded(path: str) -> bool:
    """Return True for /factions/<id>/<bounded field> and /factions/<id>/trust_scores/<other>."""
    parts = path.split("/")
    if len(parts) < 4 or parts[1] != "factions":
        return False
    return (len(parts) == 4 and parts[3] in BOUNDED_FIELDS) or (len(parts) == 5 and parts[3] == "trust_scores")


def bounded_columns(vocab: feats.Vocabulary) -> List[int]:
    """Return increment columns whose paths are bounded to [0, 1]."""
    return [index for index, path in enumerate(vocab.increment_paths) if is_bounded(path)]


def _before(ids: Sequence[str], episodes: Dict[str, Episode], vocab: feats.Vocabulary, columns: Sequence[int]) -> Any:
    """Return the before-values of the given increment columns per row (NaN where the path is absent)."""
    np = run1._np()  # noqa: SLF001
    rows = []
    for episode_id in ids:
        present = harness.leaves(episodes[episode_id]["input"]["world_state_before"])
        rows.append([_number(present.get(vocab.increment_paths[c])) for c in columns])
    return np.array(rows, dtype=float).reshape(len(ids), len(columns))


def _number(value: Any) -> float:
    """Return a numeric leaf as float, or NaN."""
    return float(value) if feats._is_number(value) else float("nan")  # noqa: SLF001


def clamp_increments(inc: Any, ids: Sequence[str], episodes: Dict[str, Episode], vocab: feats.Vocabulary) -> Any:
    """Return increments with bounded fields applied as clamp(before + inc, 0, 1) - before; absent paths unchanged."""
    np = run1._np()  # noqa: SLF001
    columns = bounded_columns(vocab)
    if not columns:
        return inc
    out = inc.copy()
    before = _before(ids, episodes, vocab, columns)
    block = out[:, columns]
    clamped = np.clip(before + block, LOWER, UPPER) - before
    out[:, columns] = np.where(np.isnan(before), block, clamped)
    return out


def landing_increment(before: float, value: float) -> float:
    """Return an increment that lands before + value inside [0, 1] exactly in float arithmetic."""
    target = before + value
    if LOWER <= target <= UPPER:
        return value
    landed = LOWER - before if target < LOWER else UPPER - before
    while before + landed > UPPER:
        landed = math.nextafter(landed, -math.inf)
    while before + landed < LOWER:
        landed = math.nextafter(landed, math.inf)
    return landed


def bound_ops(ops: Sequence[Dict[str, Any]], present: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Return state-delta ops whose bounded increments land inside [0, 1] when applied to present."""
    out = []
    for op in ops:
        before = present.get(op["path"])
        if op["op"] == "increment" and is_bounded(op["path"]) and feats._is_number(before):  # noqa: SLF001
            op = dict(op, value=landing_increment(float(before), float(op["value"])))
        out.append(op)
    return out


def clamp_modes(increments: Dict[str, Any], ids: Sequence[str], episodes: Dict[str, Episode],
                vocab: feats.Vocabulary) -> Dict[str, Any]:
    """Return every candidate mode's increments made bounds-aware."""
    return {mode: clamp_increments(values, ids, episodes, vocab) for mode, values in increments.items()}


@dataclasses.dataclass
class ColumnHead:
    """An odds head that reads only a fixed subset of feature columns."""

    head: events.OddsHead
    columns: List[int]

    @property
    def labels(self):
        """Return the head's label order."""
        return self.head.labels

    @property
    def threshold(self) -> float:
        """Return the emit threshold chosen on validation."""
        return self.head.threshold

    def probabilities(self, x: Any) -> Any:
        """Return clipped event probabilities from the selected columns of full feature rows."""
        return self.head.probabilities(x[:, self.columns])

    def record(self) -> Dict[str, Any]:
        """Return the head's settings, including its input columns, for the gates record."""
        return dict(self.head.record(), input_columns="state + intervention flag + turn fraction",
                    input_width=len(self.columns))


def save_column_head(head: ColumnHead, path: Path) -> None:
    """Write the head and its input columns to one .npz checkpoint."""
    np = run1._np()  # noqa: SLF001
    inner = head.head
    np.savez(path, mean=inner.model.mean, scale=inner.model.scale, weights=inner.model.weights,
             intercept=inner.model.intercept, labels=np.array(inner.labels, dtype=str),
             alpha=np.array(inner.alpha), threshold=np.array(inner.threshold),
             columns=np.array(head.columns, dtype=int))


def load_column_head(path: Path) -> ColumnHead:
    """Read a head written by save_column_head."""
    data = run1._np().load(path)  # noqa: SLF001
    alpha = float(data["alpha"])
    ridge = run1.RidgeModel(data["mean"], data["scale"], data["weights"], data["intercept"], alpha)
    inner = events.OddsHead(ridge, tuple(str(x) for x in data["labels"]), alpha, float(data["threshold"]))
    return ColumnHead(inner, [int(c) for c in data["columns"]])


def gated_increments(fitted: run1.RidgeModel, block: model.Blocks, gates: Dict[str, str],
                     episodes: Dict[str, Episode], vocab: feats.Vocabulary) -> Any:
    """Return gated, presence-masked, bounds-aware increments for a (corrected) block."""
    increments, labels = model.candidates(fitted, block)
    increments = model.masked(increments, model.presence_mask(block, episodes, vocab))
    increments = clamp_modes(increments, block.ids, episodes, vocab)
    inc, _ = model.gated(increments, labels, {"state": gates, "events": {}}, vocab)
    return inc


def summary(vocab: feats.Vocabulary, sample: Optional[Sequence[Episode]] = None) -> Dict[str, Any]:
    """Return a record of the three changes as applied to this vocabulary (for provenance)."""
    record = {
        "model_changes_version": MODEL_VERSION,
        "intervention_column": intervention_column(vocab),
        "event_head_columns": len(head_columns(vocab)),
        "bounded_increment_columns": len(bounded_columns(vocab)),
    }
    if sample is not None:
        record["intervention_flag_on"] = int(sum(intervention_flag(e) for e in sample))
        record["intervention_flag_turns"] = len(sample)
    return record
