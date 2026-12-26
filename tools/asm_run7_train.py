#!/usr/bin/env python3
"""Train ASM run 7 (event odds only) on asm-002d, only when authorized, and apply its stop rule."""

# Design and predeclaration: reports/analysis/aurora_llm/asm_run7/ASM_RUN7_DESIGN__2026-12-26.md section 4. Train split
# only for fitting; SCN-0004 (validation) picks the feature set and penalty of every step and the label threshold.
# Stop rule on SCN-0004: the captured share must beat run 6's by the predeclared margin, and over steps 1 to 5 from
# turns 6 and 11 the squared error must be below that of a rate table by (turn, ai_sovereignty_crisis phase at the
# origin). The table is checked against both kinds of odds, one-step (sidecar) and branch, and must lose on both.
# Exit 1 means the fresh family is not scored. This tool never reads the fresh family.
#
# Hard guard: the same as runs 1 to 5 (asm_run1_train.check_authorization). Checkpoints stay outside Git.

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run4_events as events  # noqa: E402
import asm_run7_model as learner  # noqa: E402
import asm_run7_tables as tables  # noqa: E402

TRAINER_VERSION = "asm-run7-trainer/0.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG = REPO_ROOT / "catalog/asm_run7_config.json"
PHASE_CONFLICT = "ai_sovereignty_crisis"
MIN_TABLE_SAMPLES = 10
COMPARED = ("model", "phase_table")

Record = Dict[str, Any]
Forecast = Callable[[learner.Row, int], Dict[str, float]]


# --------------------------------------------------------------------------- data


def read_split(path: Path, families: Dict[str, str], odds: Dict[str, Any]) -> Tuple[Dict[str, List[learner.Row]], Any]:
    """Return learner rows of the train and validation splits, and the validation streams."""
    rows: Dict[str, List[learner.Row]] = {"train": [], "validation": []}
    held: List[Record] = []
    last: Tuple[str, int, Tuple[str, ...]] = ("", 0, ())
    for episode in origins.iter_jsonl(path):
        split = families[episode["scenario"]["scenario_family"]]
        if split not in rows:
            continue
        key, turn = harness.stream_key(episode), episode["scenario"]["turn_index"]
        if turn > 1 and last[:2] != (key, turn - 1):
            raise ValueError(f"{path} is not in stream and turn order at {episode['episode_id']}")
        labels = tuple(episode["targets"].get("event_labels", []))
        row = learner.origin_row(episode["input"]["world_state_before"], turn - 1, last[2] if turn > 1 else None, key)
        rows[split].append(row._replace(odds=odds[episode["episode_id"]], labels=labels))
        last = (key, turn, labels)
        if split == "validation":
            held.append(episode)
    return rows, rollout.build_streams(held)


# --------------------------------------------------------------------------- fit and select


def choose_threshold(model: learner.EventModel, rows: Sequence[learner.Row], grid: Sequence[float]) -> List[Record]:
    """Return the micro-F1 of one-step labels at each threshold on the selection rows."""
    np = run1._np()  # noqa: SLF001
    labels = model.encoder.labels
    probs = np.array([[model.odds(row, 1)[label] for label in labels] for row in rows])
    truth = np.array([[float(label in row.labels) for label in labels] for row in rows])
    return [{"threshold": t, "micro_f1": round(events.micro_f1(probs, truth, t), 6)} for t in grid]


def fit(rows: Dict[str, List[learner.Row]], clock: Record, config: Record) -> Tuple[learner.EventModel, Record]:
    """Fit every step's head on train and choose its settings on validation."""
    encoder = learner.fit_encoder(rows["train"], clock)
    data = {split: learner.step_data(found, encoder, learner.matrix(found, encoder)) for split, found in rows.items()}
    heads, sweeps = [], []
    for train, select in zip(data["train"], data["validation"]):
        head, sweep = learner.select_head(train, select, encoder.width_a(), config["alpha_grid"])
        heads.append(head)
        sweeps.append({"chosen": {"feature_set": head.feature_set, "alpha": head.ridge.alpha}, "sweep": sweep})
    model = learner.EventModel(encoder, heads, 0.5)
    thresholds = choose_threshold(model, rows["validation"], config["threshold_grid"])
    best = max(thresholds, key=lambda item: (item["micro_f1"], -item["threshold"]))["threshold"]
    return learner.EventModel(encoder, heads, best), {"steps": sweeps, "thresholds": thresholds}


# --------------------------------------------------------------------------- stop rule


def _odds_by_phase(rows: Sequence[learner.Row]) -> Dict[Tuple[int, int, Optional[str]], List[Dict[str, float]]]:
    """Return the target-turn odds of train rows grouped by (turns played, step, phase at the origin)."""
    odds = {(row.stream, row.played): row.odds for row in rows}
    grouped: Dict[Tuple[int, int, Optional[str]], List[Dict[str, float]]] = defaultdict(list)
    for row in rows:
        for step in origins.CAPTURE_STEPS:
            target = odds.get((row.stream, row.played + step - 1))
            if target is not None:
                grouped[(row.played, step, row.phases.get(PHASE_CONFLICT))].append(target)
    return grouped


def phase_table(rows: Sequence[learner.Row], encoder: learner.Encoder) -> Forecast:
    """Return a forecaster of mean train odds by (origin, step, phase at the origin); the clock where data is thin."""
    grouped = _odds_by_phase(rows)
    means = {key: {label: sum(o.get(label, 0.0) for o in found) / len(found) for label in encoder.labels}
             for key, found in grouped.items() if len(found) >= MIN_TABLE_SAMPLES}

    def forecast(row: learner.Row, step: int) -> Dict[str, float]:
        clock = dict(zip(encoder.labels, encoder.clock_odds(row.played + step)))
        return means.get((row.played, step, row.phases.get(PHASE_CONFLICT)), clock)

    return forecast


def _origin_rows(streams: Sequence[rollout.Stream], origin: int) -> Dict[str, learner.Row]:
    """Return stream id -> learner row at an origin."""
    found = {}
    for stream in streams:
        item = origins.origin_inputs(stream, origin, 1)
        found[stream.stream_id] = item_row(item)
    return found


def item_row(item: Record) -> learner.Row:
    """Return the learner row of one allowed-inputs record."""
    previous = item["previous"]["event_labels"] if item["previous"] else None
    return learner.origin_row(item["initial_world_state"], item["origin"] - 1, previous, item["stream_id"])


def branch_curves(streams: Sequence[rollout.Stream], forecasts: Dict[str, Forecast], branches: Any,
                  clock: Record) -> Dict[int, Dict[str, Any]]:
    """Return per warm origin and forecaster the metric 0.4.0 event curve over the capture steps."""
    found: Dict[int, Dict[str, Any]] = {}
    for origin in origins.WARM:
        parts = [origins.origin_stream(stream, origin, max(origins.CAPTURE_STEPS)) for stream in streams]
        rows, vocabulary = _origin_rows(streams, origin), _vocabulary(streams, origin, clock)
        found[origin] = {
            name: origins.event_curve(parts, _records(rows, forecast), branches[origin], vocabulary)
            for name, forecast in forecasts.items()}
    return found


def _vocabulary(streams: Sequence[rollout.Stream], origin: int, clock: Record) -> List[str]:
    """Return the label set the 0.4.0 scorer uses for this origin (its full horizon)."""
    horizon = dict(origins.ORIGINS)[origin]
    parts = [origins.origin_stream(stream, origin, horizon) for stream in streams]
    return origins._vocabulary(parts, clock)  # noqa: SLF001


def _records(rows: Dict[str, learner.Row], forecast: Forecast) -> Callable[[rollout.Stream], Any]:
    return lambda stream: {step: {"event_probabilities": forecast(rows[stream.stream_id], step)}
                           for step in origins.CAPTURE_STEPS}


def sidecar_error(rows: Sequence[learner.Row], forecast: Forecast, labels: Sequence[str]) -> float:
    """Return the mean squared error against one-step odds over the capture steps of both warm origins."""
    odds = {(row.stream, row.played): row.odds for row in rows}
    errors = []
    for row in rows:
        if row.played + 1 in origins.WARM:
            for step in origins.CAPTURE_STEPS:
                true, guess = odds[(row.stream, row.played + step - 1)], forecast(row, step)
                errors.append(sum((guess.get(x, 0.0) - true.get(x, 0.0)) ** 2 for x in labels) / len(labels))
    return sum(errors) / len(errors)


def _shares(curves: Dict[int, Dict[str, Any]], name: str) -> List[Optional[float]]:
    return [origins.captured_share(curves[origin][name], curves[origin]["clock"]) for origin in origins.WARM]


def _excess(curves: Dict[int, Dict[str, Any]], name: str) -> float:
    return sum(excess for curve in curves.values() for excess, _ in curve[name])


def stop_rule(validation: Tuple[List[learner.Row], Any], forecasts: Dict[str, Forecast], scoring: origins.Scoring,
              rule: Record) -> Record:
    """Return the predeclared SCN-0004 checks; every one must hold before the fresh family is scored."""
    rows, streams = validation
    curves = branch_curves(streams, forecasts, scoring.branches, scoring.clock)
    shares = {name: _shares(curves, name) for name in COMPARED}
    branch = {name: _excess(curves, name) for name in COMPARED}
    labels = sorted(set(forecasts["clock"](rows[0], 1)).union(*(row.odds for row in rows)))
    sidecar = {name: sidecar_error(rows, forecasts[name], labels) for name in COMPARED}
    share = None if None in shares["model"] else round(sum(shares["model"]) / len(origins.WARM), 6)
    needed = round(rule["run6_captured_share"] + rule["margin"], 6)
    checks = {"captured_share_beats_run6_by_margin": share is not None and share >= needed,
              "below_phase_table_on_branch_odds": branch["model"] < branch["phase_table"],
              "below_phase_table_on_one_step_odds": sidecar["model"] < sidecar["phase_table"]}
    return {"family_split": "validation", "status": "passed" if all(checks.values()) else "failed", "checks": checks,
            "captured_share": share, "captured_share_needed": needed, "captured_share_by_origin": shares,
            "excess_branch_error": branch, "one_step_odds_squared_error": sidecar}


# --------------------------------------------------------------------------- run


def train(args: argparse.Namespace, config: Record) -> Record:
    """Run 7 end to end: guard, load, fit, select, save, stop rule."""
    authorization = run1.check_authorization(args.authorization, config, args.manifest)
    run1.check_output_dir(args.out)
    started = time.time()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    harness.verify_shard(manifest, args.episodes)
    harness.verify_artifact(manifest, args.splits, "splits.json")
    if harness.sha256_file(args.branches) != config["stop_rule"]["branches_sha256"]:
        raise ValueError("branch file is not the pinned SCN-0004 one")
    odds = events.load_odds(args.odds, config["event_odds"]["sha256"])
    clock = origins.load_clock(args.clock, config["clock_sha256"])
    families = json.loads(args.splits.read_text(encoding="utf-8"))["families"]
    rows, streams = read_split(args.episodes, families, odds)
    model, sweeps = fit(rows, clock, config)
    args.out.mkdir(parents=True, exist_ok=True)
    saved = learner.save(model, args.out)
    forecasts: Dict[str, Forecast] = {
        "model": model.odds, "phase_table": phase_table(rows["train"], model.encoder),
        "clock": lambda row, step: dict(zip(model.encoder.labels, model.encoder.clock_odds(row.played + step)))}
    scoring = origins.Scoring(clock, origins.load_branches(args.branches))
    return {
        "record_type": "asm_run7_provenance", "run_id": config["run_id"], "trainer_version": TRAINER_VERSION,
        "event_head_version": learner.HEAD_VERSION, "tables_version": tables.TABLES_VERSION, "layer_scope": "L2",
        "belief_inputs": "never read", "authorization": authorization, "source_commit": args.source_commit,
        "dataset_id": manifest["dataset_id"], "manifest_sha256": harness.sha256_file(args.manifest),
        "config_sha256": hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest(),
        "event_odds_sha256": config["event_odds"]["sha256"], "clock_sha256": config["clock_sha256"],
        "rows": {split: len(found) for split, found in rows.items()},
        "features": {"A": model.encoder.width_a(), "B": model.encoder.width_a() + len(model.encoder.hinges)},
        "labels": len(model.encoder.labels), "selection": sweeps, "threshold": model.threshold,
        "artifacts": {path.name: harness.sha256_file(path) for path in saved},
        "stop_rule": stop_rule((rows["validation"], streams), forecasts, scoring, config["stop_rule"]),
        "host": {"machine": platform.machine(), "system": platform.system(), "python": platform.python_version(),
                 "numpy": run1._np().__version__},  # noqa: SLF001
        "wall_clock_seconds": round(time.time() - started, 1),
    }


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--odds", "--clock", "--branches"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="directory outside Git (TR-10 data home)")
    parser.add_argument("--source-commit", required=True, help="ORIONCORE commit the code was exported from")
    parser.add_argument("--authorization", type=Path, help="owner authorization record for this run")
    parser.add_argument("--config", type=Path, default=CONFIG)
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Train when authorized; exit 2 when the guard refuses, 1 when the stop rule fails."""
    args = _parse(argv)
    try:
        record = train(args, json.loads(args.config.read_text(encoding="utf-8")))
    except PermissionError as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    (args.out / "provenance.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(record["stop_rule"], indent=2))
    return 0 if record["stop_rule"]["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
