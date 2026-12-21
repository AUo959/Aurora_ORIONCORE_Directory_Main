#!/usr/bin/env python3
"""Train and evaluate the ASM run-1 baseline, only under a recorded owner authorization (TR-12/TR-13)."""

# Run 1 (implementation plan Phase 4): a small structured sequence baseline with one-step
# evaluation on the minimum targets. The model is a closed-form multi-output ridge regression
# over standardized features (asm_run1_features.py): the current state plus the previous turn's
# targets, so it is deterministic, CPU-only and has no random seed.
#
# Hard guard (charter section 3.1, contract first_slice): the trainer refuses to fit anything
# unless the contract flag first_slice.model_training_authorized is true AND an authorization
# record names this run, this dataset and this manifest hash with the owner's ruling. Neither
# exists until Travis gives the go. Checkpoints and predictions are written outside Git only.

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

TRAINER_VERSION = "asm-run1-ridge/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONTRACT = REPO_ROOT / "catalog/contracts/aurora_state_model_contract_v0_2.json"
CONFIG = REPO_ROOT / "catalog/asm_run1_config.json"
PROVENANCE_TEMPLATE = REPO_ROOT / "reports/analysis/aurora_llm/ASM_RUN1_PROVENANCE_TEMPLATE.json"


# --------------------------------------------------------------------------- authorization


def _sha256_path(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def contract_flag(contract_path: Path = CONTRACT) -> bool:
    """Return the contract's first_slice.model_training_authorized value."""
    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    return contract.get("first_slice", {}).get("model_training_authorized") is True


def authorization_problems(record: Dict[str, Any], config: Dict[str, Any], manifest_sha: str) -> List[str]:
    """Return why an authorization record does not authorize this run; empty when it does."""
    expected = {
        "status": "authorized",
        "run_id": config["run_id"],
        "dataset_id": config["dataset"]["dataset_id"],
        "manifest_sha256": manifest_sha,
    }
    problems = [f"{key} is {record.get(key)!r}, expected {value!r}" for key, value in expected.items()
                if record.get(key) != value]
    for key in ("ruling_id", "authorized_by", "source"):
        if not str(record.get(key, "")).strip():
            problems.append(f"{key} is missing")
    return problems


def check_authorization(auth_path: Optional[Path], config: Dict[str, Any], manifest_path: Path,
                        contract_path: Path = CONTRACT) -> Dict[str, Any]:
    """Return the authorization record; raise PermissionError unless the owner's go is recorded."""
    if not contract_flag(contract_path):
        raise PermissionError("contract first_slice.model_training_authorized is false: training is not authorized")
    if auth_path is None or not auth_path.is_file():
        raise PermissionError("no authorization record: run 1 needs the owner's recorded go")
    record = json.loads(auth_path.read_text(encoding="utf-8"))
    problems = authorization_problems(record, config, _sha256_path(manifest_path))
    if problems:
        raise PermissionError("authorization record does not cover this run: " + "; ".join(problems))
    return record


def check_output_dir(out: Path, repo_root: Path = REPO_ROOT) -> None:
    """Refuse an output directory inside the repository: checkpoints never enter Git."""
    resolved, root = out.resolve(), repo_root.resolve()
    if resolved == root or root in resolved.parents:
        raise ValueError(f"output directory {out} is inside the repository; use the TR-10 data home")


# --------------------------------------------------------------------------- model


def _np() -> Any:
    import numpy  # local import: the serializer and the guard need no numpy

    return numpy


@dataclass
class RidgeModel:
    """Standardized multi-output ridge regression."""

    mean: Any
    scale: Any
    weights: Any
    intercept: Any
    alpha: float

    def predict(self, x: Any) -> Any:
        """Return predictions for feature rows."""
        return ((x - self.mean) / self.scale) @ self.weights + self.intercept


def fit_ridge(x: Any, y: Any, alpha: float) -> RidgeModel:
    """Return the closed-form ridge fit with an unpenalized intercept; constant columns are left unscaled."""
    np = _np()
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[scale == 0.0] = 1.0
    z = (x - mean) / scale
    intercept = y.mean(axis=0)
    gram = z.T @ z + alpha * np.eye(z.shape[1])
    return RidgeModel(mean, scale, np.linalg.solve(gram, z.T @ (y - intercept)), intercept, alpha)


def _matrix(rows: Sequence[Dict[str, Any]], key: str) -> Any:
    return _np().array([row[key] for row in rows], dtype=float)


def _decode(row_hat: Sequence[float], before: Dict[str, Any], vocab: feats.Vocabulary,
            threshold: float) -> Dict[str, Any]:
    n_inc, n_lab = len(vocab.increment_paths), len(vocab.labels)
    present = harness.leaves(before)
    state = [{"op": "increment", "path": path, "value": round(float(value), 6)}
             for path, value in zip(vocab.increment_paths, row_hat[:n_inc]) if path in present]
    labels = [label for label, score in zip(vocab.labels, row_hat[n_inc:n_inc + n_lab]) if score >= threshold]
    beliefs = {key: round(float(value), 6) for key, value in zip(vocab.belief_keys, row_hat[n_inc + n_lab:])}
    return {"state_delta": state, "event_labels": labels, "belief_delta_summary": beliefs}


def predictions(model: RidgeModel, rows: Sequence[Dict[str, Any]], episodes: Dict[str, Dict[str, Any]],
                vocab: feats.Vocabulary, threshold: float) -> Dict[str, Dict[str, Any]]:
    """Return episode_id -> prediction in the eval-harness format."""
    y_hat = model.predict(_matrix(rows, "x"))
    out = {}
    for row, row_hat in zip(rows, y_hat):
        before = episodes[row["episode_id"]]["input"]["world_state_before"]
        out[row["episode_id"]] = dict(_decode(row_hat, before, vocab, threshold), episode_id=row["episode_id"])
    return out


# --------------------------------------------------------------------------- run


@dataclass(frozen=True)
class RunInputs:
    """Files and settings one run reads."""

    manifest: Path
    episodes: Path
    splits: Path
    out: Path
    authorization: Optional[Path]
    config: Dict[str, Any]


def select_alpha(data: feats.SerializedDataset, by_id: Dict[str, Any], config: Dict[str, Any]) -> Tuple[float, List]:
    """Return the alpha with the lowest state MAE on the selection split, and the full sweep."""
    train, select = data.rows["train"], data.rows[config["selection_split"]]
    episodes = [by_id[row["episode_id"]] for row in select]
    sweep = []
    for alpha in config["alpha_grid"]:
        model = fit_ridge(_matrix(train, "x"), _matrix(train, "y"), alpha)
        preds = predictions(model, select, by_id, data.vocab, config["event_threshold"])
        sweep.append({"alpha": alpha, **harness.evaluate(episodes, lambda e, p=preds: p.get(e["episode_id"]))})
    best = min(sweep, key=lambda item: (item["state_mae"], item["alpha"]))
    return best["alpha"], sweep


def _write_jsonl(path: Path, records: Dict[str, Dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for key in sorted(records):
            handle.write(json.dumps(records[key], sort_keys=True) + "\n")


def _gate_predictions(data: feats.SerializedDataset, by_id: Dict[str, Any], config: Dict[str, Any],
                      alpha: float) -> Tuple[RidgeModel, Dict[str, Dict[str, Any]]]:
    train = data.rows["train"]
    model = fit_ridge(_matrix(train, "x"), _matrix(train, "y"), alpha)
    rows = [row for split in harness.EVAL_SPLITS for row in data.rows.get(split, [])]
    return model, predictions(model, rows, by_id, data.vocab, config["event_threshold"])


def train_and_evaluate(inputs: RunInputs) -> Dict[str, Any]:
    """Run 1 end to end: guard, serialize, select alpha, fit, predict, score; return the provenance record."""
    authorization = check_authorization(inputs.authorization, inputs.config, inputs.manifest)
    check_output_dir(inputs.out)
    started = time.time()
    manifest, grouped = feats.load_sealed(inputs.manifest, inputs.episodes, inputs.splits)
    data = feats.serialize_grouped(manifest, grouped)
    by_id = {e["episode_id"]: e for split in grouped.values() for e in split}
    alpha, sweep = select_alpha(data, by_id, inputs.config)
    model, preds = _gate_predictions(data, by_id, inputs.config, alpha)
    inputs.out.mkdir(parents=True, exist_ok=True)
    _np().savez(inputs.out / "checkpoint.npz", mean=model.mean, scale=model.scale, weights=model.weights,
                intercept=model.intercept)
    _write_jsonl(inputs.out / "predictions.jsonl", preds)
    report = harness.build_report(harness.HarnessInputs(
        inputs.manifest, inputs.episodes, inputs.splits, inputs.out / "predictions.jsonl", inputs.config["run_id"]))
    (inputs.out / "evaluation_report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    facts = {"authorization": authorization, "data": data, "alpha": alpha, "sweep": sweep,
             "report": report, "seconds": round(time.time() - started, 3)}
    return provenance(inputs, facts)


def provenance(inputs: RunInputs, facts: Dict[str, Any]) -> Dict[str, Any]:
    """Return the run-1 provenance record, filled from the committed template."""
    record = json.loads(PROVENANCE_TEMPLATE.read_text(encoding="utf-8"))
    record.update({
        "run_id": inputs.config["run_id"],
        "trainer_version": TRAINER_VERSION,
        "serializer_version": feats.SERIALIZER_VERSION,
        "dataset_id": facts["data"].dataset_id,
        "manifest_sha256": _sha256_path(inputs.manifest),
        "serialization_sha256": facts["data"].serialization_sha256,
        "config_sha256": hashlib.sha256(json.dumps(inputs.config, sort_keys=True).encode()).hexdigest(),
        "authorization": facts["authorization"],
        "host": {"machine": platform.machine(), "system": platform.system(), "python": platform.python_version()},
        "wall_clock_seconds": facts["seconds"],
        "selected_alpha": facts["alpha"],
        "alpha_sweep": facts["sweep"],
        "checkpoint_sha256": _sha256_path(inputs.out / "checkpoint.npz"),
        "evaluation_report_sha256": _sha256_path(inputs.out / "evaluation_report.json"),
        "quality_gate": facts["report"]["quality_gate"],
    })
    return record


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train run 1 when authorized; exit 2 when the guard refuses, 1 when G3 fails."""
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
