#!/usr/bin/env python3
"""ASM run-2 model: persistence plus a validation-gated ridge correction, per field group and per label."""

# Run 2 design (diagnosis reports/analysis/aurora_llm/asm_run1/ASM_RUN1_DIAGNOSIS__2026-12-12.md).
# Run 1 emitted an increment for every vocabulary path and lost to persistence. Run 2 starts
# from persistence (repeat the previous turn's targets of the same stream) and learns only a
# correction to it. Validation then chooses, per state field group, between persistence, the
# corrected value and no change; and, per event label, between persistence, always, never and a
# ridge score. Beliefs and probability targets stay persistence. Everything here is pure
# arithmetic on serialized rows; the guard and file handling live in asm_run2_train.py.

from __future__ import annotations

import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
from asm_run_diagnostics import field_group  # noqa: E402

MODEL_VERSION = "asm-run2-gated-residual/0.1.0"
STATE_MODES = ("persistence", "residual", "zero")
EVENT_MODES = ("persistence", "always", "never", "ridge")
EMIT_MIN = 5e-7
EVENT_THRESHOLD = 0.5

Episode = Dict[str, Any]


@dataclass(frozen=True)
class Blocks:
    """Column slices of one split's serialized rows."""

    ids: Tuple[str, ...]
    x: Any
    y_inc: Any
    p_inc: Any
    y_lab: Any
    p_lab: Any


def blocks(rows: Sequence[Dict[str, Any]], vocab: feats.Vocabulary) -> Blocks:
    """Return targets and the persistence columns (previous turn) for rows of one split."""
    np = run1._np()  # noqa: SLF001
    x = np.array([row["x"] for row in rows], dtype=float).reshape(len(rows), vocab.feature_width())
    y = np.array([row["y"] for row in rows], dtype=float).reshape(len(rows), -1)
    n_state, n_inc, n_lab = len(vocab.state_paths), len(vocab.increment_paths), len(vocab.labels)
    return Blocks(
        ids=tuple(row["episode_id"] for row in rows),
        x=x,
        y_inc=y[:, :n_inc],
        p_inc=x[:, n_state:n_state + n_inc],
        y_lab=y[:, n_inc:n_inc + n_lab],
        p_lab=x[:, n_state + n_inc:n_state + n_inc + n_lab],
    )


def fit_correction(train: Blocks, alpha: float) -> run1.RidgeModel:
    """Fit one ridge on train: increment residuals against persistence, then label indicators."""
    np = run1._np()  # noqa: SLF001
    return run1.fit_ridge(train.x, np.hstack([train.y_inc - train.p_inc, train.y_lab]), alpha)


def candidates(model: run1.RidgeModel, split: Blocks) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Return per-mode increment matrices and per-mode label matrices for a split."""
    np = run1._np()  # noqa: SLF001
    out = model.predict(split.x)
    n_inc = split.y_inc.shape[1]
    increments = {"persistence": split.p_inc, "residual": split.p_inc + out[:, :n_inc],
                  "zero": np.zeros_like(split.p_inc)}
    labels = {"persistence": split.p_lab, "always": np.ones_like(split.p_lab),
              "never": np.zeros_like(split.p_lab), "ridge": (out[:, n_inc:] >= EVENT_THRESHOLD).astype(float)}
    return increments, labels


def presence_mask(split: Blocks, episodes: Dict[str, Episode], vocab: feats.Vocabulary) -> Any:
    """Return 1 where a vocabulary path exists in the episode's world_state_before, else 0."""
    np = run1._np()  # noqa: SLF001
    rows = []
    for episode_id in split.ids:
        present = harness.leaves(episodes[episode_id]["input"]["world_state_before"])
        rows.append([1.0 if path in present else 0.0 for path in vocab.increment_paths])
    return np.array(rows, dtype=float).reshape(len(split.ids), len(vocab.increment_paths))


def masked(increments: Dict[str, Any], mask: Any) -> Dict[str, Any]:
    """Zero every mode's increments on absent paths, as assembly drops them, so gate costs match decoding."""
    return {mode: values * mask for mode, values in increments.items()}


def path_groups(vocab: feats.Vocabulary) -> Dict[str, List[int]]:
    """Return field group -> increment column indices."""
    groups: Dict[str, List[int]] = defaultdict(list)
    for index, path in enumerate(vocab.increment_paths):
        groups[field_group(path)].append(index)
    return dict(groups)


def choose_state_gates(increments: Dict[str, Any], truth: Any, weights: Any,
                       groups: Dict[str, List[int]]) -> Dict[str, str]:
    """Return field group -> the state mode with the lowest leaf-weighted absolute error on this split."""
    gates = {}
    for group, columns in sorted(groups.items()):
        costs = {mode: float((abs(truth[:, columns] - increments[mode][:, columns]).sum(axis=1) * weights).sum())
                 for mode in STATE_MODES}
        gates[group] = min(STATE_MODES, key=lambda mode: (costs[mode], STATE_MODES.index(mode)))
    return gates


def choose_event_gates(labels: Dict[str, Any], truth: Any, vocab: feats.Vocabulary) -> Dict[str, str]:
    """Return label -> the event mode with the fewest false positives plus false negatives on this split."""
    gates = {}
    for index, label in enumerate(vocab.labels):
        costs = {mode: float(abs(truth[:, index] - labels[mode][:, index]).sum()) for mode in EVENT_MODES}
        gates[label] = min(EVENT_MODES, key=lambda mode: (costs[mode], EVENT_MODES.index(mode)))
    return gates


def gated(increments: Dict[str, Any], labels: Dict[str, Any], gates: Dict[str, Dict[str, str]],
          vocab: feats.Vocabulary) -> Tuple[Any, Any]:
    """Return the increment and label matrices that the chosen gates select."""
    inc = increments["zero"].copy()
    for group, columns in path_groups(vocab).items():
        inc[:, columns] = increments[gates["state"].get(group, "persistence")][:, columns]
    lab = labels["never"].copy()
    for index, label in enumerate(vocab.labels):
        lab[:, index] = labels[gates["events"].get(label, "persistence")][:, index]
    return inc, lab


def _true_after(episode: Episode) -> Dict[str, Any]:
    before = episode["input"]["world_state_before"]
    return harness.leaves(harness.validator.apply_delta(before, episode["targets"]["state_delta"]))


def leaf_weights(split: Blocks, episodes: Dict[str, Episode]) -> Any:
    """Return 1 / numeric leaf count of the true next state per row, as state_mae weights each episode."""
    np = run1._np()  # noqa: SLF001
    counts = []
    for episode_id in split.ids:
        after = _true_after(episodes[episode_id])
        counts.append(max(1, sum(1 for value in after.values() if feats._is_number(value))))  # noqa: SLF001
    return 1.0 / np.array(counts, dtype=float)


def _vocab_ops(row: Any, before: Dict[str, Any], vocab: feats.Vocabulary) -> List[Dict[str, Any]]:
    return [{"op": "increment", "path": path, "value": round(float(value), 6)}
            for path, value in zip(vocab.increment_paths, row) if abs(value) >= EMIT_MIN and path in before]


def assemble(episode: Episode, base: Dict[str, Any], inc_row: Any, lab_row: Any,
             vocab: feats.Vocabulary) -> Dict[str, Any]:
    """Return a harness prediction: persistence, with vocabulary increments and labels replaced by the gated model."""
    present = harness.leaves(episode["input"]["world_state_before"])
    known = set(vocab.increment_paths)
    kept = [op for op in base["state_delta"] if not (op["op"] == "increment" and op["path"] in known)]
    extra = [label for label in base["event_labels"] if label not in set(vocab.labels)]
    chosen = [label for label, flag in zip(vocab.labels, lab_row) if flag >= 0.5]
    return dict(base, episode_id=episode["episode_id"], state_delta=kept + _vocab_ops(inc_row, present, vocab),
                event_labels=sorted(set(extra + chosen)))


def predict_split(split: Blocks, matrices: Tuple[Any, Any], episodes: Dict[str, Episode],
                  persistence: Callable[[Episode], Dict[str, Any]], vocab: feats.Vocabulary) -> Dict[str, Any]:
    """Return episode_id -> prediction for one split."""
    inc, lab = matrices
    out = {}
    for row_index, episode_id in enumerate(split.ids):
        episode = episodes[episode_id]
        out[episode_id] = assemble(episode, persistence(episode), inc[row_index], lab[row_index], vocab)
    return out
