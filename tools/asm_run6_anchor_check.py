#!/usr/bin/env python3
"""Run-6 design check: the frozen run-5 model re-anchored on the turn clock, with no weight changed."""

# Queue item aurora-llm-asm-run6-g4-design. Run 5 predicts a full increment and full event odds each turn, so its
# average error for a given turn repeats and adds up in a rollout. This check keeps run 5's weights and replaces its
# per-turn averages with the train averages (the clock of tools/asm_origin_rollout.py):
#     increment = clock increment(turn) + damping^(step-1) * (run-5 increment - run-5 mean increment(turn))
#     odds      = clock rate(turn)      + damping^(step-1) * (run-5 odds      - run-5 mean odds(turn))
# The run-5 means are averages of frozen predictions over the asm-002d train split. Inference only, on families that
# earlier runs already scored; it exists to test the run-6 design before any training is requested.

from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402
import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run4_rollout as run4_rollout  # noqa: E402
import asm_run4_train as run4  # noqa: E402
import asm_run5_model as changes  # noqa: E402
import asm_run5_rollout as run5_rollout  # noqa: E402

BATCH = 500
TOTAL_TURNS = 20
ODDS_FLOOR = 0.001

Record = Dict[str, Any]


@dataclass(frozen=True)
class Anchor:
    """Per-turn clock values and run-5 means, in the frozen vocabulary's column order."""

    clock_inc: Dict[int, Any]
    clock_odds: Dict[int, Any]
    mean_inc: Dict[int, Any]
    mean_odds: Dict[int, Any]


def train_episodes(path: Path, families: Dict[str, str]) -> Iterator[Record]:
    """Yield belief-stripped train episodes one at a time."""
    for episode in origins.iter_jsonl(path):
        if families[episode["scenario"]["scenario_family"]] == "train":
            yield run4.l2_only(episode)


def _with_prior(episodes: Iterator[Record]) -> Iterator[Tuple[Record, Optional[Record]]]:
    """Pair each episode with the previous turn of its stream (the shard is in stream and turn order)."""
    last: Optional[Record] = None
    for episode in episodes:
        follows = (last is not None and harness.stream_key(last) == harness.stream_key(episode)
                   and last["scenario"]["turn_index"] + 1 == episode["scenario"]["turn_index"])
        yield episode, last if follows else None
        last = episode


def _predict(frozen: run5_rollout.Frozen, pairs: Sequence[Tuple[Record, Optional[Record]]]) -> Tuple[Any, Any]:
    """Return run-5 (increments, odds) for (episode, previous turn) pairs."""
    vocab = frozen.vocab
    width = len(vocab.increment_paths) + len(vocab.labels) + len(vocab.belief_keys)
    rows = [{"episode_id": e["episode_id"], "x": feats.features(e, prior, vocab), "y": [0.0] * width}
            for e, prior in pairs]
    by_id = {e["episode_id"]: e for e, _ in pairs}
    inc, _, odds = run5_rollout._predict_rows(frozen, rows, by_id)  # noqa: SLF001
    return inc, odds


class _Means:
    """Per-turn sums of frozen predictions."""

    def __init__(self) -> None:
        self.count: Dict[int, int] = defaultdict(int)
        self.inc: Dict[int, Any] = defaultdict(float)
        self.odds: Dict[int, Any] = defaultdict(float)

    def add(self, frozen: run5_rollout.Frozen, pairs: Sequence[Tuple[Record, Optional[Record]]]) -> None:
        """Add one batch of train episodes."""
        inc, odds = _predict(frozen, pairs)
        for row, (episode, _) in enumerate(pairs):
            turn = episode["scenario"]["turn_index"]
            self.count[turn] += 1
            self.inc[turn] = self.inc[turn] + inc[row]
            self.odds[turn] = self.odds[turn] + odds[row]


def _batches(pairs: Iterator[Any]) -> Iterator[List[Any]]:
    """Yield lists of at most BATCH pairs."""
    while True:
        batch = list(itertools.islice(pairs, BATCH))
        if not batch:
            return
        yield batch


def _columns(clock: Record, section: str, names: Sequence[str]) -> Dict[int, Any]:
    """Return turn -> the clock's values for names, in order (0 where the clock has none)."""
    np = run1._np()  # noqa: SLF001
    return {int(turn): np.array([values[section].get(name, 0.0) for name in names])
            for turn, values in clock["by_turn"].items()}


def fit_anchor(frozen: run5_rollout.Frozen, episodes: Iterator[Record], clock: Record) -> Anchor:
    """Return the clock columns and the run-5 per-turn means over the train split."""
    means = _Means()
    for batch in _batches(_with_prior(episodes)):
        means.add(frozen, batch)
    return Anchor(_columns(clock, "increments", frozen.vocab.increment_paths),
                  _columns(clock, "label_rates", frozen.vocab.labels),
                  {turn: total / means.count[turn] for turn, total in means.inc.items()},
                  {turn: total / means.count[turn] for turn, total in means.odds.items()})


def _prior_targets(item: Record) -> Optional[Record]:
    """Return the observed turn before the origin as a prior episode (warm origins only)."""
    previous = item["previous"]
    if previous is None:
        return None
    before, after = harness.leaves(previous["world_state_before"]), harness.leaves(item["initial_world_state"])
    ops = []
    for path, value in after.items():
        change = _change(before.get(path), value)
        if change:
            ops.append({"op": "increment", "path": path, "value": change})
    return {"targets": {"state_delta": ops, "event_labels": previous["event_labels"], "belief_delta_summary": {}}}


def _change(before: Any, after: Any) -> float:
    if feats._is_number(before) and feats._is_number(after):  # noqa: SLF001
        return round(after - before, 6)
    return 0.0


def _combine(anchor: Optional[Anchor], turn: int, weight: float, raw: Tuple[Any, Any]) -> Tuple[Any, Any]:
    """Return raw run-5 outputs, or the anchored and damped ones."""
    if anchor is None:
        return raw
    np = run1._np()  # noqa: SLF001
    inc = anchor.clock_inc[turn] + weight * (raw[0] - anchor.mean_inc[turn])
    odds = anchor.clock_odds[turn] + weight * (raw[1] - anchor.mean_odds[turn])
    return inc, np.clip(odds, ODDS_FLOOR, 1.0 - ODDS_FLOOR)


def rollout_item(frozen: run5_rollout.Frozen, item: Record, anchor: Optional[Anchor], damping: float) -> List[Record]:
    """Return the self-fed rollout of one origin input record."""
    state, prior, records = item["initial_world_state"], _prior_targets(item), []
    for step, turn in enumerate(item["turns"], start=1):
        episode = run4_rollout._synthetic(  # noqa: SLF001
            item["stream_id"], turn, TOTAL_TURNS, state, item["interventions"][str(turn)])
        raw = _predict(frozen, [(episode, prior)])
        inc, odds = _combine(anchor, turn, damping ** (step - 1), (raw[0][0], raw[1][0]))
        present = harness.leaves(state)
        ops = changes.bound_ops(model._vocab_ops(inc, present, frozen.vocab), present)  # noqa: SLF001
        labels = [label for label, p in zip(frozen.vocab.labels, odds) if p >= frozen.head.threshold]
        records.append({"stream_id": item["stream_id"], "origin": item["origin"], "step": step, "state_delta": ops,
                        "event_probabilities": {x: round(float(p), 6) for x, p in zip(frozen.vocab.labels, odds)}})
        state = validator.apply_delta(state, ops)
        prior = {"targets": {"state_delta": ops, "event_labels": labels, "belief_delta_summary": {}}}
    return records


def one_step_predictions(frozen: run5_rollout.Frozen, episodes: Sequence[Record],
                         anchor: Anchor) -> List[Record]:
    """Return anchored one-step predictions (teacher inputs, no damping) in the G3 harness format."""
    vocab, persistence = frozen.vocab, harness.persistence_predictor(episodes)
    prior = feats.previous_turns(episodes)
    pairs = [(e, prior.get(e["episode_id"])) for e in episodes]
    inc, odds = _predict(frozen, pairs)
    out = []
    for row, (episode, _) in enumerate(pairs):
        chosen = _combine(anchor, episode["scenario"]["turn_index"], 1.0, (inc[row], odds[row]))
        flags = [float(p >= frozen.head.threshold) for p in chosen[1]]
        record = model.assemble(episode, persistence(episode), chosen[0], flags, vocab)
        present = harness.leaves(episode["input"]["world_state_before"])
        record["state_delta"] = changes.bound_ops(record["state_delta"], present)
        record.update(event_probabilities={x: round(float(p), 6) for x, p in zip(vocab.labels, chosen[1])},
                      belief_delta_summary={}, probability_targets=[])
        out.append(record)
    return out


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--run-dir", "--train-manifest", "--train-episodes", "--train-splits", "--clock", "--inputs", "--out"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--clock-sha256", required=True)
    parser.add_argument("--damping", type=float, action="append",
                        help="anchored rollout with this damping (repeatable)")
    parser.add_argument("--eval-episodes", type=Path, help="also write anchored one-step predictions for --family")
    parser.add_argument("--family", help="scenario family of the one-step predictions")
    return parser.parse_args(argv)


def load_model(args: argparse.Namespace) -> Tuple[run5_rollout.Frozen, Anchor]:
    """Load the frozen run-5 model (hash-checked) and fit its anchor on the sealed train split."""
    manifest = json.loads(args.train_manifest.read_text(encoding="utf-8"))
    harness.verify_shard(manifest, args.train_episodes)
    harness.verify_artifact(manifest, args.train_splits, "splits.json")
    families = json.loads(args.train_splits.read_text(encoding="utf-8"))["families"]
    provenance = json.loads((args.run_dir / "provenance.json").read_text(encoding="utf-8"))
    vocab = feats.fit_vocabulary(train_episodes(args.train_episodes, families))
    frozen = run5_rollout.load_frozen(args.run_dir, vocab, provenance)
    clock = origins.load_clock(args.clock, args.clock_sha256)
    return frozen, fit_anchor(frozen, train_episodes(args.train_episodes, families), clock)


def _write_one_step(args: argparse.Namespace, frozen: run5_rollout.Frozen, anchor: Anchor) -> None:
    rows = [run4.l2_only(e) for e in origins.iter_jsonl(args.eval_episodes)
            if e["scenario"]["scenario_family"] == args.family]
    records = one_step_predictions(frozen, rows, anchor)
    print("one_step", run4_rollout._write_jsonl(args.out / "one_step.jsonl", records))  # noqa: SLF001


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write raw and anchored rollouts of the frozen run-5 model, one file per variant."""
    args = _parse(argv)
    run1.check_output_dir(args.out)
    args.out.mkdir(parents=True, exist_ok=True)
    frozen, anchor = load_model(args)
    if args.eval_episodes:
        _write_one_step(args, frozen, anchor)
    items = harness.read_jsonl(args.inputs)
    variants = [("raw", None, 1.0)] + [(f"anchored_{d:g}", anchor, d) for d in args.damping or ()]
    for name, chosen, damping in variants:
        records = [r for item in items for r in rollout_item(frozen, item, chosen, damping)]
        print(name, run4_rollout._write_jsonl(args.out / f"{name}.jsonl", records))  # noqa: SLF001
    return 0


if __name__ == "__main__":
    sys.exit(main())
