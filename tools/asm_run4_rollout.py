#!/usr/bin/env python3
"""Run the frozen run-4 checkpoint on an evaluation dataset: one-step predictions and open-loop rollouts (step C)."""

# Plan step C (reports/analysis/aurora_llm/asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md), authorized once by
# RULING-2026-12-19-ASM-RUN4-EVAL-GO. Inference only: the checkpoint, the event head and the state gates are loaded
# from the run-4 output directory, their hashes are checked against the committed run-4 provenance, and nothing is
# fitted. The run-4 vocabulary is rebuilt from the asm-002d train split and must reproduce run 4's serialization hash.
#
# Rollouts read only `asm_rollout_harness.py inputs` records (initial state, turn indices, intervention schedule);
# the model is fed its own previous increments and labels as its persistence features. Counterfactual rollouts swap
# each scheduled intervention for the no-op record. Outputs stay outside Git (TR-10); asm_rollout_harness.py scores
# them.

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
import asm_run4_events as events  # noqa: E402
import asm_run4_train as run4  # noqa: E402

RUNNER_VERSION = "asm-run4-rollout/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
RUN4_PROVENANCE = REPO_ROOT / "reports/analysis/aurora_llm/asm_run4/provenance.json"
EVENT_HEAD_SHA256 = "49240c3c"
NO_INTERVENTION_TYPE = "gumas.none"

Episode = Dict[str, Any]
Record = Dict[str, Any]


@dataclass(frozen=True)
class Frozen:
    """The frozen run-4 model: state ridge, state gates, event head and vocabulary."""

    ridge: run1.RidgeModel
    state_gates: Dict[str, str]
    head: events.OddsHead
    vocab: feats.Vocabulary


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check(path: Path, expected: str) -> None:
    digest = _sha256(path)
    if not digest.startswith(expected):
        raise ValueError(f"{path.name} sha256 {digest} does not match the frozen run-4 value {expected}")


def load_frozen(run_dir: Path, vocab: feats.Vocabulary, provenance: Record) -> Frozen:
    """Load the run-4 checkpoint, gates and event head after checking their hashes."""
    checkpoint, head_path = run_dir / "checkpoint.npz", run_dir / "event_head.npz"
    _check(checkpoint, provenance["checkpoint_sha256"])
    _check(head_path, EVENT_HEAD_SHA256)
    data = run1._np().load(checkpoint)  # noqa: SLF001
    ridge = run1.RidgeModel(data["mean"], data["scale"], data["weights"], data["intercept"],
                            float(provenance["selected_alpha"]))
    gates = json.loads((run_dir / "gates.json").read_text(encoding="utf-8"))
    if gates["state"] != provenance["gates"]["state"]:
        raise ValueError("gates.json state gates differ from the committed run-4 provenance; refusing to evaluate")
    return Frozen(ridge, dict(provenance["gates"]["state"]), events.load_head(head_path), vocab)


def run4_vocabulary(manifest: Path, episodes: Path, splits: Path, provenance: Record) -> feats.Vocabulary:
    """Rebuild the run-4 vocabulary from asm-002d and check it reproduces run 4's serialization hash."""
    prep = run4.prepare(manifest, episodes, splits)
    if prep.data.serialization_sha256 != provenance["serialization_sha256"]:
        raise ValueError("asm-002d serialization does not reproduce run 4's; refusing to evaluate")
    return prep.data.vocab


# --------------------------------------------------------------------------- one step


def _predict_rows(frozen: Frozen, rows: List[Record], episodes: Dict[str, Episode]) -> Tuple[Any, Any, Any]:
    """Return (gated increments, label flags, event probabilities) for serialized rows."""
    block = model.blocks(rows, frozen.vocab)
    increments, labels = model.candidates(frozen.ridge, block)
    increments = model.masked(increments, model.presence_mask(block, episodes, frozen.vocab))
    inc, _ = model.gated(increments, labels, {"state": frozen.state_gates, "events": {}}, frozen.vocab)
    probs = frozen.head.probabilities(block.x)
    return inc, probs >= frozen.head.threshold, probs


def _odds(frozen: Frozen, row: Any) -> Dict[str, float]:
    return {label: round(float(p), 6) for label, p in zip(frozen.head.labels, row)}


def one_step_predictions(frozen: Frozen, episodes: Sequence[Episode]) -> Dict[str, Record]:
    """Return G3 one-step predictions (teacher inputs, as in run 4) for belief-stripped episodes."""
    stripped = [run4.l2_only(e) for e in episodes]
    by_id = {e["episode_id"]: e for e in stripped}
    rows = feats._rows(stripped, feats.previous_turns(stripped), frozen.vocab)  # noqa: SLF001
    inc, flags, probs = _predict_rows(frozen, rows, by_id)
    block = model.blocks(rows, frozen.vocab)
    preds = model.predict_split(block, (inc, flags), by_id, harness.persistence_predictor(stripped), frozen.vocab)
    for index, episode_id in enumerate(block.ids):
        preds[episode_id].update(event_probabilities=_odds(frozen, probs[index]), belief_delta_summary={},
                                 probability_targets=[])
    return preds


# --------------------------------------------------------------------------- rollout


def _no_op(intervention: Record, turn: int) -> Record:
    if intervention.get("intervention_type") == NO_INTERVENTION_TYPE:
        return intervention
    return {"intervention_id": f"none.t{turn:02d}", "intervention_type": NO_INTERVENTION_TYPE, "payload": {}}


def _synthetic(stream_id: str, turn: int, total: int, state: Dict[str, Any], intervention: Record) -> Episode:
    return {
        "episode_id": f"{stream_id}.t{turn:02d}",
        "scenario": {"turn_index": turn, "total_turns": total},
        "input": {"world_state_before": state, "intervention": intervention},
        "targets": {"state_delta": [], "event_labels": [], "belief_delta_summary": {}, "probability_targets": []},
    }


def _step(frozen: Frozen, episode: Episode, prior: Optional[Episode]) -> Record:
    """Return one rollout step: increment ops, labels and odds for a synthetic episode."""
    row = {"episode_id": episode["episode_id"], "x": feats.features(episode, prior, frozen.vocab),
           "y": [0.0] * (len(frozen.vocab.increment_paths) + len(frozen.vocab.labels) + len(frozen.vocab.belief_keys))}
    inc, flags, probs = _predict_rows(frozen, [row], {episode["episode_id"]: episode})
    present = harness.leaves(episode["input"]["world_state_before"])
    ops = model._vocab_ops(inc[0], present, frozen.vocab)  # noqa: SLF001
    labels = [label for label, flag in zip(frozen.vocab.labels, flags[0]) if flag]
    return {"state_delta": ops, "event_labels": labels, "event_probabilities": _odds(frozen, probs[0])}


def rollout_stream(frozen: Frozen, inputs: Record, counterfactual: bool = False) -> List[Record]:
    """Return the self-fed rollout records of one stream (factual or with interventions removed)."""
    turns, total = inputs["turns"], max(inputs["turns"])
    state, prior, records = inputs["initial_world_state"], None, []
    for step, turn in enumerate(turns, start=1):
        intervention = inputs["interventions"][str(turn)]
        if counterfactual:
            intervention = _no_op(intervention, turn)
        episode = _synthetic(inputs["stream_id"], turn, total, state, intervention)
        record = _step(frozen, episode, prior)
        records.append(dict(record, stream_id=inputs["stream_id"], step=step,
                            variant="counterfactual" if counterfactual else "factual"))
        state = validator.apply_delta(state, record["state_delta"])
        prior = {"targets": {"state_delta": record["state_delta"], "event_labels": record["event_labels"],
                             "belief_delta_summary": {}}}
    return records


# --------------------------------------------------------------------------- CLI


def _write_jsonl(path: Path, records: Sequence[Record]) -> str:
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, sort_keys=True) + "\n")
    return _sha256(path)


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True, help="run-4 output directory (checkpoint, gates, head)")
    for name in ("--train-manifest", "--train-episodes", "--train-splits", "--eval-manifest", "--eval-episodes",
                 "--eval-splits", "--inputs"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write predictions.jsonl, rollouts.jsonl and a run record for the frozen run-4 model."""
    args = _parse(argv)
    run1.check_output_dir(args.out)
    args.out.mkdir(parents=True, exist_ok=True)
    provenance = json.loads(RUN4_PROVENANCE.read_text(encoding="utf-8"))
    vocab = run4_vocabulary(args.train_manifest, args.train_episodes, args.train_splits, provenance)
    frozen = load_frozen(args.run_dir, vocab, provenance)
    _, grouped = feats.load_sealed(args.eval_manifest, args.eval_episodes, args.eval_splits)
    episodes = [e for split in harness.EVAL_SPLITS for e in grouped.get(split, [])]
    preds = one_step_predictions(frozen, episodes)
    inputs = harness.read_jsonl(args.inputs)
    rollouts = [r for item in inputs for cf in (False, True) for r in rollout_stream(frozen, item, cf)]
    record = {
        "record_type": "asm_run4_frozen_evaluation_outputs",
        "runner_version": RUNNER_VERSION,
        "checkpoint_sha256": provenance["checkpoint_sha256"],
        "serialization_sha256": provenance["serialization_sha256"],
        "predictions_sha256": _write_jsonl(args.out / "predictions.jsonl", [preds[k] for k in sorted(preds)]),
        "rollouts_sha256": _write_jsonl(args.out / "rollouts.jsonl", rollouts),
        "streams": len(inputs),
        "weights_changed": False,
    }
    (args.out / "runner_record.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
