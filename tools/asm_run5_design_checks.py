#!/usr/bin/env python3
"""Run-5 design checks on a teacher shard: intervention flag, bounded-field saturation, value of previous labels."""

# Queue item aurora-llm-asm-run5-rollout-design. Reads one sealed episode shard (asm-002d validation, SCN-0004) and
# measures, from the teacher alone, the three failures run 4 showed on asm-002e
# (asm_run4/generalization_002e/ASM_RUN4_GENERALIZATION_RESULT__2026-12-19.md section 4). It runs no model and
# trains nothing; the proxy rollout in bounds_check uses a single mean increment as a stand-in for a residual
# that keeps adding a learned increment.

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple

NO_INTERVENTION = "gumas.none"
SATURATING_FIELD = "technology_level"
HORIZONS = (1, 5, 10, 20)

Episode = Dict[str, Any]


def load_streams(path: Path) -> Dict[str, List[Episode]]:
    streams: Dict[str, List[Episode]] = defaultdict(list)
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            episode = json.loads(line)
            streams[episode["episode_id"].rsplit(".", 1)[0]].append(episode)
    for stream in streams.values():
        stream.sort(key=lambda e: e["scenario"]["turn_index"])
    return dict(streams)


def intervention_check(episodes: Sequence[Episode]) -> Dict[str, Any]:
    """Compare run 1's truthiness flag with a flag that is 1 only for a real (non no-op) intervention."""
    run1 = Counter(1 if e["input"].get("intervention") else 0 for e in episodes)
    proposed = Counter(int(_intervention_type(e) not in (None, NO_INTERVENTION)) for e in episodes)
    return {"turns": len(episodes), "run1_flag_on": run1[1], "proposed_flag_on": proposed[1]}


def _intervention_type(episode: Episode) -> Optional[str]:
    return (episode["input"].get("intervention") or {}).get("intervention_type")


def _leaves(value: Any, path: str = "") -> Iterator[Tuple[str, float]]:
    if isinstance(value, dict):
        for key, item in value.items():
            yield from _leaves(item, f"{path}/{key}")
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        yield path, float(value)


def _field(state: Dict[str, Any]) -> Dict[str, float]:
    return {p: v for p, v in _leaves(state) if p.endswith("/" + SATURATING_FIELD)}


def _mean_increment(episodes: Sequence[Episode]) -> float:
    values = [d["value"] for e in episodes for d in e["targets"]["state_delta"]
              if d.get("op") == "increment" and d["path"].endswith("/" + SATURATING_FIELD)]
    return statistics.mean(values) if values else 0.0


def _proxy_rollout(stream: Sequence[Episode], increment: float, clamp: bool) -> List[Tuple[bool, float]]:
    values = _field(stream[0]["input"]["world_state_before"])
    out = []
    for episode in stream:
        values = {p: (min(1.0, max(0.0, v + increment)) if clamp else v + increment) for p, v in values.items()}
        teacher = _field(episode["teacher"]["world_state_after"])
        out.append((any(v > 1.0 for v in values.values()), statistics.mean(abs(values[p] - teacher[p]) for p in values)))
    return out


def _horizon_table(runs: Sequence[List[Tuple[bool, float]]]) -> Dict[str, Dict[str, Any]]:
    table = {}
    for h in HORIZONS:
        at = [run[h - 1] for run in runs]
        table[f"h{h}"] = {"streams_out_of_bounds": sum(out for out, _ in at),
                          "field_mae": round(statistics.mean(err for _, err in at), 4)}
    return table


def bounds_check(streams: Dict[str, List[Episode]]) -> Dict[str, Any]:
    """Saturation of the field, and a proxy rollout with and without a bounds-aware update."""
    episodes = [e for s in streams.values() for e in s]
    at_cap = [v >= 1.0 for e in episodes for v in _field(e["input"]["world_state_before"]).values()]
    increment = _mean_increment(episodes)
    return {
        "field": SATURATING_FIELD,
        "share_at_cap": round(sum(at_cap) / len(at_cap), 4),
        "proxy_increment": round(increment, 4),
        "unclamped": _horizon_table([_proxy_rollout(s, increment, False) for s in streams.values()]),
        "clamped": _horizon_table([_proxy_rollout(s, increment, True) for s in streams.values()]),
    }


def _transitions(streams: Dict[str, List[Episode]]) -> List[Tuple[set, set]]:
    return [(set(s[i - 1]["targets"]["event_labels"]), set(s[i]["targets"]["event_labels"]))
            for s in streams.values() for i in range(1, len(s))]


def _brier(rows: Sequence[Tuple[Dict[str, float], set]], vocab: Sequence[str]) -> float:
    return sum((probs[label] - (label in now)) ** 2 for probs, now in rows for label in vocab) / (len(rows) * len(vocab))


def event_check(streams: Dict[str, List[Episode]]) -> Dict[str, Any]:
    """Brier of per-label rates: unconditional, given the true previous labels, and fed its own guesses."""
    pairs = _transitions(streams)
    vocab = sorted({label for _, now in pairs for label in now})
    rate = {label: sum(label in now for _, now in pairs) / len(pairs) for label in vocab}
    cond = {label: _conditional_rates(pairs, label, rate[label]) for label in vocab}

    def given(prev: set) -> Dict[str, float]:
        return {label: cond[label][0] if label in prev else cond[label][1] for label in vocab}

    unconditional = _brier([(rate, now) for _, now in pairs], vocab)
    true_prev = _brier([(given(prev), now) for prev, now in pairs], vocab)
    self_fed = _brier(_self_fed_rows(streams, given), vocab)
    return {
        "labels": len(vocab), "transitions": len(pairs),
        "brier_unconditional": round(unconditional, 5),
        "brier_given_true_previous_labels": round(true_prev, 5),
        "brier_fed_own_thresholded_labels": round(self_fed, 5),
        "skill_of_true_previous_labels": round(1 - true_prev / unconditional, 4),
        "skill_when_self_fed": round(1 - self_fed / unconditional, 4),
    }


def _conditional_rates(pairs: Sequence[Tuple[set, set]], label: str, fallback: float) -> Tuple[float, float]:
    after_on = [label in now for prev, now in pairs if label in prev]
    after_off = [label in now for prev, now in pairs if label not in prev]
    return (sum(after_on) / len(after_on) if after_on else fallback,
            sum(after_off) / len(after_off) if after_off else fallback)


def _self_fed_rows(streams: Dict[str, List[Episode]], given: Any) -> List[Tuple[Dict[str, float], set]]:
    rows = []
    for stream in streams.values():
        prev = set(stream[0]["targets"]["event_labels"])
        for episode in stream[1:]:
            probs = given(prev)
            rows.append((probs, set(episode["targets"]["event_labels"])))
            prev = {label for label, p in probs.items() if p >= 0.5}
    return rows


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episodes", type=Path, help="episodes.jsonl of one family (outside Git)")
    args = parser.parse_args(argv)
    streams = load_streams(args.episodes)
    episodes = [e for s in streams.values() for e in s]
    report = {"streams": len(streams), "intervention": intervention_check(episodes),
              "bounds": bounds_check(streams), "events": event_check(streams)}
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
