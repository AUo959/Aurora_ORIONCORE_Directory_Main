#!/usr/bin/env python3
"""Train ASM run 5 on asm-002d (run 4 plus the three predeclared changes), only when authorized."""

# Design and predeclaration: reports/analysis/aurora_llm/asm_run5/ASM_RUN5_DESIGN__2026-12-21.md. Same data, model
# family, alpha grids and selection rules as run 4 (asm_run4_train.py); the only differences are the three
# transforms in asm_run5_model.py. Run 5 must still pass G3 on validation (SCN-0004): if it does not, it stops there
# (exit 1) and is reported, not re-tuned. The asm-002d test family (SCN-0010) was scored by run 4, so its G3 result
# is reported, not gating. The gating evaluation (G3 and G4 on the fresh asm-002f family) is asm_run5_rollout.py plus
# asm_rollout_harness.py score.
#
# Hard guard: the same as runs 1 to 4 (asm_run1_train.check_authorization). Checkpoints stay outside Git.

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run2_train as run2  # noqa: E402
import asm_run4_events as events  # noqa: E402
import asm_run4_train as run4  # noqa: E402
import asm_run5_model as changes  # noqa: E402

TRAINER_VERSION = "asm-run5-trainer/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG = REPO_ROOT / "catalog/asm_run5_config.json"


def prepare(manifest_path: Path, episodes_path: Path, splits_path: Path) -> run2.Prepared:
    """Load asm-002d as run 4 does (beliefs stripped), then apply the corrected intervention flag to every block."""
    prep = run4.prepare(manifest_path, episodes_path, splits_path)
    vocab = prep.data.vocab
    blocks = {split: changes.corrected_blocks(block, prep.episodes, vocab) for split, block in prep.blocks.items()}
    return run2.Prepared(prep.data, blocks, prep.episodes, prep.persistence)


def fit_events(prep: run2.Prepared, odds: Dict[str, Dict[str, float]],
               config: Dict[str, Any]) -> Tuple[changes.ColumnHead, Dict[str, Any]]:
    """Fit the odds head on state, flag and turn columns only; alpha by validation Brier, threshold by F1."""
    labels = prep.data.vocab.labels
    columns = changes.head_columns(prep.data.vocab)
    train, select = prep.blocks["train"], prep.blocks[config["selection_split"]]
    train_xy = (train.x[:, columns], events.odds_matrix(train.ids, odds, labels))
    select_xy = (select.x[:, columns], select.y_lab)
    head, alpha_sweep = events.select_alpha(train_xy, select_xy, labels, config["event_head"]["alpha_grid"])
    threshold_sweep = events.choose_threshold(head, select_xy, config["event_head"]["threshold_grid"])
    return changes.ColumnHead(head, columns), {"alpha_sweep": alpha_sweep, "threshold_sweep": threshold_sweep}


def fit_and_gate(prep: run2.Prepared, alpha: float, select_split: str) -> Tuple[Any, Dict[str, str]]:
    """Fit the state correction on train; choose state gates on validation with bounds-aware candidates."""
    vocab = prep.data.vocab
    fitted = model.fit_correction(prep.blocks["train"], alpha)
    select = prep.blocks[select_split]
    increments, _ = model.candidates(fitted, select)
    increments = model.masked(increments, model.presence_mask(select, prep.episodes, vocab))
    increments = changes.clamp_modes(increments, select.ids, prep.episodes, vocab)
    weights = model.leaf_weights(select, prep.episodes)
    return fitted, model.choose_state_gates(increments, select.y_inc, weights, model.path_groups(vocab))


def split_predictions(prep: run2.Prepared, state: Tuple[Any, Dict[str, str]], head: changes.ColumnHead,
                      split: str) -> Dict[str, Any]:
    """Return run-5 predictions for one split: bounds-aware gated increments plus event odds and labels."""
    fitted, gates = state
    block = prep.blocks[split]
    inc = changes.gated_increments(fitted, block, gates, prep.episodes, prep.data.vocab)
    probs = head.probabilities(block.x)
    preds = model.predict_split(block, (inc, probs >= head.threshold), prep.episodes, prep.persistence,
                                prep.data.vocab)
    for row, episode_id in enumerate(block.ids):
        odds = {label: round(float(p), 6) for label, p in zip(head.labels, probs[row])}
        preds[episode_id].update(event_probabilities=odds, belief_delta_summary={}, probability_targets=[])
    return preds


def select_state_alpha(prep: run2.Prepared, config: Dict[str, Any], head: changes.ColumnHead):
    """Return the alpha with the lowest gated state MAE on the selection split, and the sweep (as run 4)."""
    split = config["selection_split"]
    episodes = [prep.episodes[i] for i in prep.blocks[split].ids]
    sweep = []
    for alpha in config["alpha_grid"]:
        state = fit_and_gate(prep, alpha, split)
        preds = split_predictions(prep, state, head, split)
        sweep.append({"alpha": alpha, **harness.evaluate(episodes, lambda e, p=preds: p.get(e["episode_id"]))})
    best = min(sweep, key=lambda item: (item["state_mae"], item["alpha"]))
    return best["alpha"], sweep


def validation_g3(report: Dict[str, Any]) -> Dict[str, Any]:
    """Return G3 computed on the validation split (the predeclared stop rule) from an evaluation report."""
    scores = report["scores"]["validation"]
    best = harness.best_baseline(scores["baselines"])
    checks = harness.g3_checks(scores["candidate"], best)
    return {"id": "G3", "split": "validation", "status": "passed" if all(checks.values()) else "failed",
            "best_baseline": best, "candidate_event_brier_skill": harness.brier_skill(scores["candidate"], best),
            "checks": checks}


def train_and_evaluate(inputs: run4.Run4Inputs) -> Dict[str, Any]:
    """Run 5 end to end on asm-002d: guard, prepare, fit head, select alpha, fit, predict, score."""
    base = inputs.base
    authorization = run1.check_authorization(base.authorization, base.config, base.manifest)
    run1.check_output_dir(base.out)
    started = time.time()
    prep = prepare(base.manifest, base.episodes, base.splits)
    odds = events.load_odds(inputs.odds, base.config["event_odds"]["sha256"])
    head, event_sweeps = fit_events(prep, odds, base.config)
    alpha, sweep = select_state_alpha(prep, base.config, head)
    state = fit_and_gate(prep, alpha, base.config["selection_split"])
    preds: Dict[str, Any] = {}
    for split in harness.EVAL_SPLITS:
        preds.update(split_predictions(prep, state, head, split))
    record_gates = {"state": state[1], "events": head.record()}
    report = run2.write_outputs(base, state[0], record_gates, preds)
    changes.save_column_head(head, base.out / "event_head.npz")
    facts = {"authorization": authorization, "data": prep.data, "alpha": alpha, "sweep": sweep,
             "gates": record_gates, "report": report, "seconds": round(time.time() - started, 3)}
    record = run2.provenance(base, facts)
    train_rows = [prep.episodes[i] for i in prep.blocks["train"].ids]
    record.update({
        "trainer_version": TRAINER_VERSION, "event_head_version": events.HEAD_VERSION,
        "event_head_sha256": run2._sha256(base.out / "event_head.npz"),  # noqa: SLF001
        "event_sweeps": event_sweeps, "layer_scope": "L2", "belief_inputs": "stripped",
        "run5_changes": changes.summary(prep.data.vocab, train_rows),
        "validation_g3": validation_g3(report),
        "seen_family_test_g3": dict(report["quality_gate"], role="reported_not_gating (SCN-0010 scored by run 4)"),
    })
    return record


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    """Parse the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--odds"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    parser.add_argument("--authorization", type=Path, help="owner authorization record for this run")
    parser.add_argument("--config", type=Path, default=CONFIG)
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train run 5 when authorized; exit 2 when the guard refuses, 1 when validation G3 fails (stop rule)."""
    args = _parse(argv)
    config = json.loads(args.config.read_text(encoding="utf-8"))
    base = run2.RunInputs(args.manifest, args.episodes, args.splits, args.out, args.authorization, config)
    try:
        record = train_and_evaluate(run4.Run4Inputs(base, args.odds))
    except PermissionError as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    (args.out / "provenance.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(record["validation_g3"], indent=2))
    return 0 if record["validation_g3"]["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
