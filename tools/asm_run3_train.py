#!/usr/bin/env python3
"""Train and evaluate ASM run 3 (run-2 state model plus the count-based event head), only when authorized."""

# Run 3 keeps run 2's state side unchanged (persistence plus a ridge correction, gated per field group
# on validation; asm_run2_model.py) and replaces its per-label event gates with the event head in
# asm_run3_events.py: Markov rates pooled over the train families, pure turn rules and one threshold
# chosen on validation. The alpha is chosen on validation state MAE alone, since labels no longer come
# from the ridge. The test family is scored once, at the end, by the eval harness.
#
# Hard guard: the same as runs 1 and 2 (asm_run1_train.check_authorization). Nothing is fitted unless
# the contract flag first_slice.model_training_authorized is true AND an authorization record names this
# run, dataset and manifest hash with the owner's ruling. Checkpoints and predictions stay outside Git.

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run2_train as run2  # noqa: E402
import asm_run3_events as events  # noqa: E402

TRAINER_VERSION = "asm-run3-trainer/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG = REPO_ROOT / "catalog/asm_run3_config.json"


def fit_state(prep: run2.Prepared, alpha: float, select_split: str) -> Tuple[Any, Dict[str, str]]:
    """Fit the run-2 correction on train and keep only its state gates (chosen on the selection split)."""
    fitted, gates = run2.fit_and_gate(prep, alpha, select_split)
    return fitted, gates["state"]


def fit_events(prep: run2.Prepared, config: Dict[str, Any]) -> Tuple[events.EventHead, List[Dict[str, float]]]:
    """Fit the event head on train and choose its threshold on the selection split."""
    previous = events.previous_episodes(list(prep.episodes.values()))
    train = [prep.episodes[i] for i in prep.blocks["train"].ids]
    head = events.fit_head(train, prep.data.vocab.labels, previous, config["event_head"]["min_rule_count"])
    select = prep.blocks[config["selection_split"]]
    probs = events.probabilities(head, select.ids, prep.episodes, previous)
    threshold, sweep = events.choose_threshold(probs, select.y_lab, config["event_head"]["threshold_grid"])
    return events.with_threshold(head, threshold), sweep


def split_predictions(prep: run2.Prepared, fitted: Any, state_gates: Dict[str, str], head: events.EventHead,
                      split: str) -> Dict[str, Any]:
    """Return run-3 predictions for one split: gated state increments plus the event head's labels."""
    block = prep.blocks[split]
    increments, labels = model.candidates(fitted, block)
    increments = model.masked(increments, model.presence_mask(block, prep.episodes, prep.data.vocab))
    inc, _ = model.gated(increments, labels, {"state": state_gates, "events": {}}, prep.data.vocab)
    previous = events.previous_episodes(list(prep.episodes.values()))
    lab = events.label_matrix(head, block.ids, prep.episodes, previous)
    return model.predict_split(block, (inc, lab), prep.episodes, prep.persistence, prep.data.vocab)


def select_alpha(prep: run2.Prepared, config: Dict[str, Any], head: events.EventHead):
    """Return the alpha with the lowest gated state MAE on the selection split, and the sweep."""
    split = config["selection_split"]
    episodes = [prep.episodes[i] for i in prep.blocks[split].ids]
    sweep = []
    for alpha in config["alpha_grid"]:
        fitted, gates = fit_state(prep, alpha, split)
        preds = split_predictions(prep, fitted, gates, head, split)
        sweep.append({"alpha": alpha, **harness.evaluate(episodes, lambda e, p=preds: p.get(e["episode_id"]))})
    best = min(sweep, key=lambda item: (item["state_mae"], item["alpha"]))
    return best["alpha"], sweep


def train_and_evaluate(inputs: run2.RunInputs) -> Dict[str, Any]:
    """Run 3 end to end: guard, serialize, fit the event head, select alpha, fit, predict, score."""
    authorization = run1.check_authorization(inputs.authorization, inputs.config, inputs.manifest)
    run1.check_output_dir(inputs.out)
    started = time.time()
    prep = run2.prepare(inputs.manifest, inputs.episodes, inputs.splits)
    head, threshold_sweep = fit_events(prep, inputs.config)
    alpha, sweep = select_alpha(prep, inputs.config, head)
    fitted, state_gates = fit_state(prep, alpha, inputs.config["selection_split"])
    preds: Dict[str, Any] = {}
    for split in harness.EVAL_SPLITS:
        preds.update(split_predictions(prep, fitted, state_gates, head, split))
    gates = {"state": state_gates, "events": head.record()}
    report = run2.write_outputs(inputs, fitted, gates, preds)
    facts = {"authorization": authorization, "data": prep.data, "alpha": alpha, "sweep": sweep,
             "gates": gates, "report": report, "seconds": round(time.time() - started, 3)}
    record = run2.provenance(inputs, facts)
    record.update({"trainer_version": TRAINER_VERSION, "event_head_version": events.HEAD_VERSION,
                   "event_threshold_sweep": threshold_sweep})
    return record


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train run 3 when authorized; exit 2 when the guard refuses, 1 when G3 fails."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--episodes", type=Path, required=True)
    parser.add_argument("--splits", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    parser.add_argument("--authorization", type=Path, help="owner authorization record for this run")
    parser.add_argument("--config", type=Path, default=CONFIG)
    args = parser.parse_args(argv)
    config = json.loads(args.config.read_text(encoding="utf-8"))
    inputs = run2.RunInputs(args.manifest, args.episodes, args.splits, args.out, args.authorization, config)
    try:
        record = train_and_evaluate(inputs)
    except PermissionError as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    (args.out / "provenance.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(record["quality_gate"], indent=2))
    return 0 if record["quality_gate"]["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
