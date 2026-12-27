#!/usr/bin/env python3
"""Train and evaluate the ASM run-2 gated-residual model, only under a recorded owner authorization."""

# Run 2 (asm_run2_model.py): persistence plus a ridge correction, gated on the validation family
# per state field group and per event label. The alpha and every gate are chosen on validation
# only; the test family is scored once, at the end, by the eval harness.
#
# Hard guard: the same as run 1 (asm_run1_train.check_authorization). The trainer refuses to fit
# anything unless the contract flag first_slice.model_training_authorized is true AND an
# authorization record names this run, this dataset and this manifest hash with the owner's
# ruling. Checkpoints and predictions are written outside Git only.

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402

TRAINER_VERSION = "asm-run2-trainer/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG = REPO_ROOT / "catalog/asm_run2_config.json"


@dataclass(frozen=True)
class Prepared:
    """Serialized splits, their row blocks and the episode index for one run."""

    data: feats.SerializedDataset
    blocks: Dict[str, model.Blocks]
    episodes: Dict[str, Dict[str, Any]]
    persistence: Any


def prepare(manifest_path: Path, episodes_path: Path, splits_path: Path) -> Prepared:
    """Load the sealed dataset and build the run-2 row blocks."""
    manifest, grouped = feats.load_sealed(manifest_path, episodes_path, splits_path)
    data = feats.serialize_grouped(manifest, grouped)
    everything = [episode for split in grouped.values() for episode in split]
    blocks = {split: model.blocks(rows, data.vocab) for split, rows in data.rows.items() if rows}
    return Prepared(data, blocks, {e["episode_id"]: e for e in everything}, harness.persistence_predictor(everything))


def fit_and_gate(prep: Prepared, alpha: float, select_split: str) -> Tuple[Any, Dict[str, Dict[str, str]]]:
    """Fit the correction on train and choose every gate on the selection split."""
    fitted = model.fit_correction(prep.blocks["train"], alpha)
    select = prep.blocks[select_split]
    increments, labels = model.candidates(fitted, select)
    increments = model.masked(increments, model.presence_mask(select, prep.episodes, prep.data.vocab))
    weights = model.leaf_weights(select, prep.episodes)
    gates = {
        "state": model.choose_state_gates(increments, select.y_inc, weights, model.path_groups(prep.data.vocab)),
        "events": model.choose_event_gates(labels, select.y_lab, prep.data.vocab),
    }
    return fitted, gates


def split_predictions(prep: Prepared, fitted: Any, gates: Dict[str, Dict[str, str]], split: str) -> Dict[str, Any]:
    """Return the gated predictions for one split."""
    block = prep.blocks[split]
    increments, labels = model.candidates(fitted, block)
    increments = model.masked(increments, model.presence_mask(block, prep.episodes, prep.data.vocab))
    matrices = model.gated(increments, labels, gates, prep.data.vocab)
    return model.predict_split(block, matrices, prep.episodes, prep.persistence, prep.data.vocab)


def select_alpha(prep: Prepared, config: Dict[str, Any]) -> Tuple[float, List[Dict[str, Any]]]:
    """Return the alpha with the lowest gated state MAE on the selection split, and the sweep."""
    split = config["selection_split"]
    episodes = [prep.episodes[episode_id] for episode_id in prep.blocks[split].ids]
    sweep = []
    for alpha in config["alpha_grid"]:
        fitted, gates = fit_and_gate(prep, alpha, split)
        preds = split_predictions(prep, fitted, gates, split)
        sweep.append({"alpha": alpha, **harness.evaluate(episodes, lambda e, p=preds: p.get(e["episode_id"]))})
    best = min(sweep, key=lambda item: (item["state_mae"], -item["event_micro_f1"], item["alpha"]))
    return best["alpha"], sweep


@dataclass(frozen=True)
class RunInputs:
    """Files and settings one run reads."""

    manifest: Path
    episodes: Path
    splits: Path
    out: Path
    authorization: Optional[Path]
    config: Dict[str, Any]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_outputs(inputs: RunInputs, fitted: Any, gates: Dict[str, Any], preds: Dict[str, Any]) -> Dict[str, Any]:
    """Write checkpoint, gates, predictions and the evaluation report; return the report."""
    inputs.out.mkdir(parents=True, exist_ok=True)
    run1._np().savez(inputs.out / "checkpoint.npz", mean=fitted.mean, scale=fitted.scale,  # noqa: SLF001
                     weights=fitted.weights, intercept=fitted.intercept)
    (inputs.out / "gates.json").write_text(json.dumps(gates, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    run1._write_jsonl(inputs.out / "predictions.jsonl", preds)  # noqa: SLF001
    report = harness.build_report(harness.HarnessInputs(
        inputs.manifest, inputs.episodes, inputs.splits, inputs.out / "predictions.jsonl", inputs.config["run_id"]))
    (inputs.out / "evaluation_report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return report


def train_and_evaluate(inputs: RunInputs) -> Dict[str, Any]:
    """Run 2 end to end: guard, serialize, select alpha and gates on validation, fit, predict, score."""
    authorization = run1.check_authorization(inputs.authorization, inputs.config, inputs.manifest)
    run1.check_output_dir(inputs.out)
    started = time.time()
    prep = prepare(inputs.manifest, inputs.episodes, inputs.splits)
    alpha, sweep = select_alpha(prep, inputs.config)
    fitted, gates = fit_and_gate(prep, alpha, inputs.config["selection_split"])
    preds: Dict[str, Any] = {}
    for split in harness.EVAL_SPLITS:
        preds.update(split_predictions(prep, fitted, gates, split))
    report = write_outputs(inputs, fitted, gates, preds)
    facts = {"authorization": authorization, "data": prep.data, "alpha": alpha, "sweep": sweep,
             "gates": gates, "report": report, "seconds": round(time.time() - started, 3)}
    return provenance(inputs, facts)


def provenance(inputs: RunInputs, facts: Dict[str, Any]) -> Dict[str, Any]:
    """Return the run-2 provenance record, filled from the committed template."""
    record = json.loads(run1.PROVENANCE_TEMPLATE.read_text(encoding="utf-8"))
    record.update({
        "run_id": inputs.config["run_id"],
        "trainer_version": TRAINER_VERSION,
        "model_version": model.MODEL_VERSION,
        "serializer_version": feats.SERIALIZER_VERSION,
        "dataset_id": facts["data"].dataset_id,
        "manifest_sha256": _sha256(inputs.manifest),
        "serialization_sha256": facts["data"].serialization_sha256,
        "config_sha256": hashlib.sha256(json.dumps(inputs.config, sort_keys=True).encode()).hexdigest(),
        "authorization": facts["authorization"],
        "host": {"machine": platform.machine(), "system": platform.system(), "python": platform.python_version()},
        "wall_clock_seconds": facts["seconds"],
        "selected_alpha": facts["alpha"],
        "alpha_sweep": facts["sweep"],
        "gates": facts["gates"],
        "checkpoint_sha256": _sha256(inputs.out / "checkpoint.npz"),
        "evaluation_report_sha256": _sha256(inputs.out / "evaluation_report.json"),
        "quality_gate": facts["report"]["quality_gate"],
    })
    return record


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train run 2 when authorized; exit 2 when the guard refuses, 1 when G3 fails."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--episodes", type=Path, required=True)
    parser.add_argument("--splits", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    parser.add_argument("--authorization", type=Path, help="owner authorization record for this run")
    parser.add_argument("--config", type=Path, default=CONFIG)
    args = parser.parse_args(argv)
    config = json.loads(args.config.read_text(encoding="utf-8"))
    inputs = RunInputs(args.manifest, args.episodes, args.splits, args.out, args.authorization, config)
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
