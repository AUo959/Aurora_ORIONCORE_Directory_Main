#!/usr/bin/env python3
"""Score-ready outputs of the trained run-5 model on asm-002f: one-step predictions and open-loop rollouts."""

# Inference only (RULING-2026-12-23-ASM-RUN5-GO covers the run; this step fits nothing). The checkpoint, event head
# and state gates are loaded from the run-5 output directory and checked against run 5's provenance record; the
# vocabulary is rebuilt from asm-002d and must reproduce run 5's serialization hash. Rollouts read only
# `asm_rollout_harness.py inputs` records. The state model is fed its own previous increments and labels, as in run
# 4; the event head reads only state, the corrected intervention flag and the turn fraction, and every increment on
# a [0, 1] field is bounds-aware (asm_run5_model.py). Outputs stay outside Git; asm_rollout_harness.py score scores
# them against the frozen asm-002d reference statistics.

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402
import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run4_rollout as run4_rollout  # noqa: E402
import asm_run4_train as run4  # noqa: E402
import asm_run5_model as changes  # noqa: E402
import asm_run5_train as run5  # noqa: E402

RUNNER_VERSION = "asm-run5-rollout/0.1.0"

Episode = Dict[str, Any]
Record = Dict[str, Any]


@dataclass(frozen=True)
class Frozen:
    """The trained run-5 model: state ridge, state gates, column event head and vocabulary."""

    ridge: run1.RidgeModel
    state_gates: Dict[str, str]
    head: changes.ColumnHead
    vocab: feats.Vocabulary


def _sha256(path: Path) -> str:
    """Return a file's sha256 hex digest."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check(path: Path, expected: str) -> None:
    """Raise unless the file's sha256 equals the expected value."""
    digest = _sha256(path)
    if digest != expected:
        raise ValueError(f"{path.name} sha256 {digest} does not match run 5's provenance {expected}")


def load_frozen(run_dir: Path, vocab: feats.Vocabulary, provenance: Record) -> Frozen:
    """Load the run-5 checkpoint, gates and event head after checking them against provenance."""
    checkpoint, head_path = run_dir / "checkpoint.npz", run_dir / "event_head.npz"
    _check(checkpoint, provenance["checkpoint_sha256"])
    _check(head_path, provenance["event_head_sha256"])
    data = run1._np().load(checkpoint)  # noqa: SLF001
    ridge = run1.RidgeModel(data["mean"], data["scale"], data["weights"], data["intercept"],
                            float(provenance["selected_alpha"]))
    gates = json.loads((run_dir / "gates.json").read_text(encoding="utf-8"))
    if gates["state"] != provenance["gates"]["state"]:
        raise ValueError("gates.json state gates differ from run 5's provenance; refusing to evaluate")
    head = changes.load_column_head(head_path)
    if head.columns != changes.head_columns(vocab):
        raise ValueError("event head input columns do not match the rebuilt vocabulary")
    return Frozen(ridge, dict(provenance["gates"]["state"]), head, vocab)


def run5_vocabulary(manifest: Path, episodes: Path, splits: Path, provenance: Record) -> feats.Vocabulary:
    """Rebuild the vocabulary from asm-002d and check it reproduces run 5's serialization hash."""
    prep = run4.prepare(manifest, episodes, splits)
    if prep.data.serialization_sha256 != provenance["serialization_sha256"]:
        raise ValueError("asm-002d serialization does not reproduce run 5's; refusing to evaluate")
    return prep.data.vocab


def _predict_rows(frozen: Frozen, rows: List[Record], episodes: Dict[str, Episode]) -> Tuple[Any, Any, Any]:
    """Return (bounds-aware gated increments, label flags, event probabilities) for serialized rows."""
    block = changes.corrected_blocks(model.blocks(rows, frozen.vocab), episodes, frozen.vocab)
    inc = changes.gated_increments(frozen.ridge, block, frozen.state_gates, episodes, frozen.vocab)
    probs = frozen.head.probabilities(block.x)
    return inc, probs >= frozen.head.threshold, probs


def _odds(frozen: Frozen, row: Any) -> Dict[str, float]:
    """Return label -> rounded probability for one row."""
    return {label: round(float(p), 6) for label, p in zip(frozen.head.labels, row)}


def one_step_predictions(frozen: Frozen, episodes: Sequence[Episode]) -> Dict[str, Record]:
    """Return G3 one-step predictions (teacher inputs) for belief-stripped episodes."""
    stripped = [run4.l2_only(e) for e in episodes]
    by_id = {e["episode_id"]: e for e in stripped}
    rows = feats._rows(stripped, feats.previous_turns(stripped), frozen.vocab)  # noqa: SLF001
    inc, flags, probs = _predict_rows(frozen, rows, by_id)
    block = model.blocks(rows, frozen.vocab)
    preds = model.predict_split(block, (inc, flags), by_id, harness.persistence_predictor(stripped), frozen.vocab)
    for index, episode_id in enumerate(block.ids):
        present = harness.leaves(by_id[episode_id]["input"]["world_state_before"])
        preds[episode_id]["state_delta"] = changes.bound_ops(preds[episode_id]["state_delta"], present)
        preds[episode_id].update(event_probabilities=_odds(frozen, probs[index]), belief_delta_summary={},
                                 probability_targets=[])
    return preds


def _step(frozen: Frozen, episode: Episode, prior: Optional[Episode]) -> Record:
    """Return one rollout step: increment ops, labels and odds for a synthetic episode."""
    vocab = frozen.vocab
    width = len(vocab.increment_paths) + len(vocab.labels) + len(vocab.belief_keys)
    row = {"episode_id": episode["episode_id"], "x": feats.features(episode, prior, vocab), "y": [0.0] * width}
    inc, flags, probs = _predict_rows(frozen, [row], {episode["episode_id"]: episode})
    present = harness.leaves(episode["input"]["world_state_before"])
    ops = changes.bound_ops(model._vocab_ops(inc[0], present, vocab), present)  # noqa: SLF001
    labels = [label for label, flag in zip(vocab.labels, flags[0]) if flag]
    return {"state_delta": ops, "event_labels": labels, "event_probabilities": _odds(frozen, probs[0])}


def rollout_stream(frozen: Frozen, inputs: Record, counterfactual: bool = False) -> List[Record]:
    """Return the self-fed rollout records of one stream (factual or with interventions removed)."""
    turns, total = inputs["turns"], max(inputs["turns"])
    state, prior, records = inputs["initial_world_state"], None, []
    for step, turn in enumerate(turns, start=1):
        intervention = inputs["interventions"][str(turn)]
        if counterfactual:
            intervention = run4_rollout._no_op(intervention, turn)  # noqa: SLF001
        episode = run4_rollout._synthetic(inputs["stream_id"], turn, total, state, intervention)  # noqa: SLF001
        record = _step(frozen, episode, prior)
        records.append(dict(record, stream_id=inputs["stream_id"], step=step,
                            variant="counterfactual" if counterfactual else "factual"))
        state = validator.apply_delta(state, record["state_delta"])
        prior = {"targets": {"state_delta": record["state_delta"], "event_labels": record["event_labels"],
                             "belief_delta_summary": {}}}
    return records


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    """Parse the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True, help="run-5 output directory (checkpoint, head, gates)")
    parser.add_argument("--provenance", type=Path, help="run-5 provenance.json (default: <run-dir>/provenance.json)")
    for name in ("--train-manifest", "--train-episodes", "--train-splits", "--eval-manifest", "--eval-episodes",
                 "--eval-splits", "--inputs"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write predictions.jsonl, rollouts.jsonl and a runner record for the trained run-5 model."""
    args = _parse(argv)
    run1.check_output_dir(args.out)
    args.out.mkdir(parents=True, exist_ok=True)
    provenance = json.loads((args.provenance or args.run_dir / "provenance.json").read_text(encoding="utf-8"))
    vocab = run5_vocabulary(args.train_manifest, args.train_episodes, args.train_splits, provenance)
    frozen = load_frozen(args.run_dir, vocab, provenance)
    _, grouped = feats.load_sealed(args.eval_manifest, args.eval_episodes, args.eval_splits)
    episodes = [e for split in harness.EVAL_SPLITS for e in grouped.get(split, [])]
    preds = one_step_predictions(frozen, episodes)
    inputs = harness.read_jsonl(args.inputs)
    rollouts = [r for item in inputs for cf in (False, True) for r in rollout_stream(frozen, item, cf)]
    record = {
        "record_type": "asm_run5_evaluation_outputs",
        "runner_version": RUNNER_VERSION,
        "trainer_version": run5.TRAINER_VERSION,
        "checkpoint_sha256": provenance["checkpoint_sha256"],
        "event_head_sha256": provenance["event_head_sha256"],
        "serialization_sha256": provenance["serialization_sha256"],
        "predictions_sha256": run4_rollout._write_jsonl(  # noqa: SLF001
            args.out / "predictions.jsonl", [preds[k] for k in sorted(preds)]),
        "rollouts_sha256": run4_rollout._write_jsonl(args.out / "rollouts.jsonl", rollouts),  # noqa: SLF001
        "streams": len(inputs),
        "weights_changed": False,
    }
    (args.out / "runner_record.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
