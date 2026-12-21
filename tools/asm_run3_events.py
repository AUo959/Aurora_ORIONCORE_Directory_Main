#!/usr/bin/env python3
"""ASM run-3 event head: per-label Markov rates from train counts, pure turn rules and one shared threshold."""

# Run-2 result (reports/analysis/aurora_llm/asm_run2/ASM_RUN2_RESULT__2026-12-12.md): state passed G3,
# events failed. Run 2 chose one hard mode per label (persistence | always | never | ridge) on a single
# validation family by false positives plus false negatives; those choices did not transfer.
#
# Run 3 replaces that with counts pooled over every train family:
#   p(label | previous turn had it), p(label | previous turn lacked it), p(label | first turn),
# each with a Laplace prior, plus "pure turn rules": a (label, turn, previous state) cell seen at least
# min_rule_count times on train and always or never on is used as 0 or 1. A label is emitted when its
# probability exceeds one shared threshold, chosen on validation by micro-F1 (the G3 event metric).
# Diagnosis: reports/analysis/aurora_llm/asm_run2/ASM_RUN2_EVENT_DIAGNOSIS__2026-12-12.md.

from __future__ import annotations

import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_train as run1  # noqa: E402

HEAD_VERSION = "asm-run3-event-head/0.1.0"
PRIOR_HITS = 1.0
PRIOR_TOTAL = 2.0
FIRST, AFTER_ON, AFTER_OFF = "first", "after_on", "after_off"

Episode = Dict[str, Any]


@dataclass(frozen=True)
class EventHead:
    """Fitted event head: per-label rates, pure turn rules and the emit threshold."""

    labels: Tuple[str, ...]
    rates: Dict[str, Dict[str, float]]
    rules: Dict[str, float]
    threshold: float = 0.5

    def record(self) -> Dict[str, Any]:
        """Return the head as a plain mapping for gates.json and provenance."""
        return {"version": HEAD_VERSION, "threshold": self.threshold, "rates": self.rates, "rules": self.rules}


def previous_episodes(episodes: Sequence[Episode]) -> Dict[str, Optional[Episode]]:
    """Return episode_id -> the same stream's previous-turn episode, or None on its first turn."""
    by_turn = {(harness.stream_key(e), e["scenario"]["turn_index"]): e for e in episodes}
    return {e["episode_id"]: by_turn.get((harness.stream_key(e), e["scenario"]["turn_index"] - 1))
            for e in episodes}


def _labels(episode: Episode) -> set:
    return set(episode["targets"].get("event_labels", []))


def condition(label: str, prior: Optional[Episode]) -> str:
    """Return which Markov condition applies to label given the previous episode."""
    if prior is None:
        return FIRST
    return AFTER_ON if label in _labels(prior) else AFTER_OFF


def rule_key(label: str, turn: int, state: str) -> str:
    """Return the key of one (label, turn, previous state) cell."""
    return f"{label}|{turn}|{state}"


def _count(train: Sequence[Episode], labels: Sequence[str], previous: Dict[str, Optional[Episode]]):
    rates: Dict[Tuple[str, str], List[float]] = defaultdict(lambda: [PRIOR_HITS, PRIOR_TOTAL])
    cells: Dict[str, List[int]] = defaultdict(lambda: [0, 0])
    for episode in train:
        prior, truth, turn = previous[episode["episode_id"]], _labels(episode), episode["scenario"]["turn_index"]
        for label in labels:
            state, hit = condition(label, prior), int(label in truth)
            rates[(label, state)][0] += hit
            rates[(label, state)][1] += 1
            cells[rule_key(label, turn, state)][0] += hit
            cells[rule_key(label, turn, state)][1] += 1
    return rates, cells


def fit_head(train: Sequence[Episode], labels: Sequence[str], previous: Dict[str, Optional[Episode]],
             min_rule_count: int) -> EventHead:
    """Return the head fitted on train episodes; the threshold is set later on validation."""
    rates, cells = _count(train, labels, previous)
    table = {label: {state: round(rates[(label, state)][0] / rates[(label, state)][1], 6)
                     for state in (FIRST, AFTER_ON, AFTER_OFF)} for label in labels}
    rules = {key: float(hits == total) for key, (hits, total) in sorted(cells.items())
             if total >= min_rule_count and hits in (0, total)}
    return EventHead(tuple(labels), table, rules)


def probability(head: EventHead, episode: Episode, prior: Optional[Episode], label: str) -> float:
    """Return the head's probability that label fires on this episode."""
    state = condition(label, prior)
    rule = head.rules.get(rule_key(label, episode["scenario"]["turn_index"], state))
    return head.rates[label][state] if rule is None else rule


def probabilities(head: EventHead, ids: Sequence[str], episodes: Dict[str, Episode],
                  previous: Dict[str, Optional[Episode]]) -> Any:
    """Return a rows x labels probability matrix in the head's label order."""
    np = run1._np()  # noqa: SLF001
    rows = [[probability(head, episodes[i], previous[i], label) for label in head.labels] for i in ids]
    return np.array(rows, dtype=float).reshape(len(ids), len(head.labels))


def micro_f1(probs: Any, truth: Any, threshold: float) -> float:
    """Return micro-F1 of probs > threshold against a 0/1 truth matrix."""
    chosen = (probs > threshold).astype(float)
    true_positive = float((chosen * truth).sum())
    wrong = float(abs(chosen - truth).sum())
    denominator = 2.0 * true_positive + wrong
    return 2.0 * true_positive / denominator if denominator else 0.0


def choose_threshold(probs: Any, truth: Any, grid: Sequence[float]) -> Tuple[float, List[Dict[str, float]]]:
    """Return the grid threshold with the highest micro-F1 (earliest on ties) and the sweep."""
    sweep = [{"threshold": t, "event_micro_f1": round(micro_f1(probs, truth, t), 6)} for t in grid]
    best = max(sweep, key=lambda item: (item["event_micro_f1"], -grid.index(item["threshold"])))
    return best["threshold"], sweep


def with_threshold(head: EventHead, threshold: float) -> EventHead:
    """Return a copy of head that emits above threshold."""
    return EventHead(head.labels, head.rates, head.rules, threshold)


def label_matrix(head: EventHead, ids: Sequence[str], episodes: Dict[str, Episode],
                 previous: Dict[str, Optional[Episode]]) -> Any:
    """Return the 0/1 emitted-label matrix for rows ids."""
    return (probabilities(head, ids, episodes, previous) > head.threshold).astype(float)
