#!/usr/bin/env python3
"""ASM run-4 event head: ridge regression from L2 features to replicate-rollout event odds."""

# The head reads the event-odds sidecar (GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_event_odds.py): for every
# episode, the share of K replicate one-step rollouts that emit each label. Those odds are far less noisy
# than one realized coin flip per turn, so the head regresses on them, clips to (0, 1) and emits a label
# when its odds clear one threshold chosen on validation by micro-F1. The alpha is chosen on validation
# Brier. Layer: L2 only; features carry no belief values (RULING-2026-12-13-AURORA-LLM-LAYERS).

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import asm_run1_train as run1

HEAD_VERSION = "asm-run4-event-head/0.1.0"
CLIP = 1e-3


def load_odds(path: Path, expected_sha256: str) -> Dict[str, Dict[str, float]]:
    """Return episode_id -> event probabilities after checking the sidecar hash."""
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != expected_sha256:
        raise ValueError(f"event odds sha256 {digest} does not match the config's {expected_sha256}")
    records = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    return {r["episode_id"]: r["event_probabilities"] for r in records}


def odds_matrix(ids: Sequence[str], odds: Dict[str, Dict[str, float]], labels: Sequence[str]) -> Any:
    """Return the rows x labels odds matrix; an episode missing from the sidecar is an error."""
    missing = [episode_id for episode_id in ids if episode_id not in odds]
    if missing:
        raise ValueError(f"{len(missing)} episodes have no event odds, e.g. {missing[0]}")
    return run1._np().array([[odds[i].get(label, 0.0) for label in labels] for i in ids])  # noqa: SLF001


@dataclass
class OddsHead:
    """Fitted odds regression plus the emit threshold."""

    model: Any
    labels: Tuple[str, ...]
    alpha: float
    threshold: float = 0.5

    def probabilities(self, x: Any) -> Any:
        """Return clipped event probabilities for feature rows."""
        return run1._np().clip(self.model.predict(x), CLIP, 1.0 - CLIP)  # noqa: SLF001

    def record(self) -> Dict[str, Any]:
        """Return the head's settings for the gates record."""
        return {"head_version": HEAD_VERSION, "alpha": self.alpha, "threshold": self.threshold,
                "labels": list(self.labels)}


def save_head(head: OddsHead, path: Path) -> None:
    """Write the fitted odds head (ridge parameters, labels, alpha, threshold) to an .npz checkpoint."""
    np = run1._np()  # noqa: SLF001
    np.savez(path, mean=head.model.mean, scale=head.model.scale, weights=head.model.weights,
             intercept=head.model.intercept, labels=np.array(head.labels, dtype=str),
             alpha=np.array(head.alpha), threshold=np.array(head.threshold))


def load_head(path: Path) -> OddsHead:
    """Read an odds head written by save_head."""
    data = run1._np().load(path)  # noqa: SLF001
    alpha = float(data["alpha"])
    model = run1.RidgeModel(data["mean"], data["scale"], data["weights"], data["intercept"], alpha)
    return OddsHead(model, tuple(str(x) for x in data["labels"]), alpha, float(data["threshold"]))


def brier(probs: Any, truth: Any) -> float:
    """Return the mean squared error of probabilities against 0/1 outcomes."""
    return float(((probs - truth) ** 2).mean())


def micro_f1(probs: Any, truth: Any, threshold: float) -> float:
    """Return micro-F1 of the labels emitted at threshold."""
    emitted = probs >= threshold
    tp = float((emitted & (truth > 0.5)).sum())
    wrong = float((emitted != (truth > 0.5)).sum())
    return 2 * tp / (2 * tp + wrong) if tp + wrong else 0.0


def select_alpha(train: Tuple[Any, Any], select: Tuple[Any, Any], labels: Sequence[str],
                 grid: Sequence[float]) -> Tuple[OddsHead, List[Dict[str, float]]]:
    """Fit one head per alpha on train odds; keep the lowest validation Brier against realized labels."""
    sweep, best = [], None
    for alpha in grid:
        head = OddsHead(run1.fit_ridge(train[0], train[1], alpha), tuple(labels), alpha)
        score = brier(head.probabilities(select[0]), select[1])
        sweep.append({"alpha": alpha, "brier": round(score, 6)})
        if best is None or score < best[0]:
            best = (score, head)
    return best[1], sweep


def choose_threshold(head: OddsHead, select: Tuple[Any, Any], grid: Sequence[float]) -> List[Dict[str, float]]:
    """Set the head's threshold to the highest validation micro-F1 (earliest on ties); return the sweep."""
    probs = head.probabilities(select[0])
    sweep = [{"threshold": t, "micro_f1": round(micro_f1(probs, select[1], t), 6)} for t in grid]
    head.threshold = max(sweep, key=lambda item: (item["micro_f1"], -item["threshold"]))["threshold"]
    return sweep
