#!/usr/bin/env python3
"""Train and evaluate ASM run 4 (L2 only: run-2 state model plus the event-odds head), only when authorized."""

# Run 4 is the L2 learner (RULING-2026-12-13-AURORA-LLM-LAYERS). Belief values, which the generator builds by
# running QSFE on GUMAS evidence, are stripped before serialization, so they are neither features nor
# outputs. The state side is run 2's (persistence plus a ridge correction gated per field group on
# validation). Events come from asm_run4_events.py: a ridge head fitted to replicate-rollout odds, judged by
# the metric 0.2.0 gate (Brier skill plus F1 non-inferiority). The test family is scored once, at the end.
#
# Hard guard: the same as runs 1 to 3 (asm_run1_train.check_authorization). Nothing is fitted unless the
# contract flag is true AND an authorization record names this run, dataset and manifest hash with the
# owner's ruling. Checkpoints and predictions stay outside Git.

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run2_train as run2  # noqa: E402
import asm_run4_events as events  # noqa: E402

TRAINER_VERSION = "asm-run4-trainer/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG = REPO_ROOT / "catalog/asm_run4_config.json"


def l2_only(episode: Dict[str, Any]) -> Dict[str, Any]:
    """Return a copy of an episode with the QSFE belief targets removed (L2 learner input)."""
    targets = dict(episode["targets"], belief_delta_summary={}, probability_targets=[])
    return dict(episode, targets=targets)


def prepare(manifest_path: Path, episodes_path: Path, splits_path: Path) -> run2.Prepared:
    """Load the sealed dataset, strip beliefs, and build the row blocks."""
    manifest, grouped = feats.load_sealed(manifest_path, episodes_path, splits_path)
    stripped = {split: [l2_only(e) for e in rows] for split, rows in grouped.items()}
    data = feats.serialize_grouped(manifest, stripped)
    everything = [episode for rows in stripped.values() for episode in rows]
    blocks = {split: model.blocks(rows, data.vocab) for split, rows in data.rows.items() if rows}
    return run2.Prepared(data, blocks, {e["episode_id"]: e for e in everything},
                         harness.persistence_predictor(everything))


def fit_events(prep: run2.Prepared, odds: Dict[str, Dict[str, float]],
               config: Dict[str, Any]) -> Tuple[events.OddsHead, Dict[str, Any]]:
    """Fit the odds head on train; choose alpha by validation Brier and the threshold by validation F1."""
    labels = prep.data.vocab.labels
    train, select = prep.blocks["train"], prep.blocks[config["selection_split"]]
    train_xy = (train.x, events.odds_matrix(train.ids, odds, labels))
    select_xy = (select.x, select.y_lab)
    head, alpha_sweep = events.select_alpha(train_xy, select_xy, labels, config["event_head"]["alpha_grid"])
    threshold_sweep = events.choose_threshold(head, select_xy, config["event_head"]["threshold_grid"])
    return head, {"alpha_sweep": alpha_sweep, "threshold_sweep": threshold_sweep}


def split_predictions(prep: run2.Prepared, state: Tuple[Any, Dict[str, str]], head: events.OddsHead,
                      split: str) -> Dict[str, Any]:
    """Return run-4 predictions for one split: gated state increments plus event odds and labels."""
    fitted, state_gates = state
    block = prep.blocks[split]
    increments, labels = model.candidates(fitted, block)
    increments = model.masked(increments, model.presence_mask(block, prep.episodes, prep.data.vocab))
    inc, _ = model.gated(increments, labels, {"state": state_gates, "events": {}}, prep.data.vocab)
    probs = head.probabilities(block.x)
    preds = model.predict_split(block, (inc, probs >= head.threshold), prep.episodes, prep.persistence,
                                prep.data.vocab)
    for row, episode_id in enumerate(block.ids):
        odds = {label: round(float(p), 6) for label, p in zip(head.labels, probs[row])}
        preds[episode_id].update(event_probabilities=odds, belief_delta_summary={}, probability_targets=[])
    return preds


def select_state_alpha(prep: run2.Prepared, config: Dict[str, Any], head: events.OddsHead):
    """Return the alpha with the lowest gated state MAE on the selection split, and the sweep."""
    split = config["selection_split"]
    episodes = [prep.episodes[i] for i in prep.blocks[split].ids]
    sweep = []
    for alpha in config["alpha_grid"]:
        fitted, gates = run2.fit_and_gate(prep, alpha, split)
        preds = split_predictions(prep, (fitted, gates["state"]), head, split)
        sweep.append({"alpha": alpha, **harness.evaluate(episodes, lambda e, p=preds: p.get(e["episode_id"]))})
    best = min(sweep, key=lambda item: (item["state_mae"], item["alpha"]))
    return best["alpha"], sweep


@dataclass(frozen=True)
class Run4Inputs:
    """Files and settings one run-4 run reads (run 2's inputs plus the event-odds sidecar)."""

    base: run2.RunInputs
    odds: Path


def train_and_evaluate(inputs: Run4Inputs) -> Dict[str, Any]:
    """Run 4 end to end: guard, load and strip, fit the odds head, select alpha, fit, predict, score."""
    base = inputs.base
    authorization = run1.check_authorization(base.authorization, base.config, base.manifest)
    run1.check_output_dir(base.out)
    started = time.time()
    prep = prepare(base.manifest, base.episodes, base.splits)
    odds = events.load_odds(inputs.odds, base.config["event_odds"]["sha256"])
    head, event_sweeps = fit_events(prep, odds, base.config)
    alpha, sweep = select_state_alpha(prep, base.config, head)
    fitted, gates = run2.fit_and_gate(prep, alpha, base.config["selection_split"])
    preds: Dict[str, Any] = {}
    for split in harness.EVAL_SPLITS:
        preds.update(split_predictions(prep, (fitted, gates["state"]), head, split))
    record_gates = {"state": gates["state"], "events": head.record()}
    report = run2.write_outputs(base, fitted, record_gates, preds)
    events.save_head(head, base.out / "event_head.npz")
    facts = {"authorization": authorization, "data": prep.data, "alpha": alpha, "sweep": sweep,
             "gates": record_gates, "report": report, "seconds": round(time.time() - started, 3)}
    record = run2.provenance(base, facts)
    record.update({"trainer_version": TRAINER_VERSION, "event_head_version": events.HEAD_VERSION,
                   "event_sweeps": event_sweeps, "layer_scope": "L2", "belief_inputs": "stripped"})
    return record


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--odds"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    parser.add_argument("--authorization", type=Path, help="owner authorization record for this run")
    parser.add_argument("--config", type=Path, default=CONFIG)
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train run 4 when authorized; exit 2 when the guard refuses, 1 when G3 fails."""
    args = _parse(argv)
    config = json.loads(args.config.read_text(encoding="utf-8"))
    base = run2.RunInputs(args.manifest, args.episodes, args.splits, args.out, args.authorization, config)
    try:
        record = train_and_evaluate(Run4Inputs(base, args.odds))
    except PermissionError as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    (args.out / "provenance.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(record["quality_gate"], indent=2))
    return 0 if record["quality_gate"]["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
