#!/usr/bin/env python3
"""Run the integrated GUMAS simulation engine for a workspace."""

from __future__ import annotations

import argparse
import json
import subprocess  # nosec B404 - only its error type is used here
import sys
from pathlib import Path


def leave_record(engine, before, workspace: Path, output_path: Path, publish: bool) -> dict:
    """Write the run's short record beside its output and, when asked, where Aurora looks."""
    sys.path.insert(0, str(workspace / "tools"))
    try:
        import gumas_run_expectation as expectations
        import gumas_run_record as records
        code = records.code_state(workspace)
    except (ImportError, OSError, subprocess.CalledProcessError) as exc:
        if publish:
            raise RuntimeError("--publish needs an ORIONCORE Git checkout as the workspace") from exc
        return {"run_record": None}
    replayed = None
    if publish:  # run it a second time, so the published record is known to replay
        again = type(engine)(seed=engine.get_state().seed)
        again.init_scenario()
        again.run(engine.get_state().turn)
        replayed = records.outcome(again) == records.outcome(engine)
    record = records.galaxy_record(engine, before, code, replayed)
    paths = {"run_record": str(records.save(record, output_path.parent))}
    if publish:
        published = records.publish(record, workspace)
        paths["published_record"] = str(published)
        paths["published_expectation"] = str(expectations.publish(published))
    return paths


def build_parser() -> argparse.ArgumentParser:
    """Describe the command line."""
    parser = argparse.ArgumentParser(description="Run integrated GUMAS simulation")
    parser.add_argument("--workspace", default=".", help="Workspace root path")
    parser.add_argument("--turns", type=int, default=20, help="Number of turns to run")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument(
        "--output",
        default=None,
        help="Optional output JSON path (default: advanced_skill_output.json in the workspace's engine folder)",
    )
    parser.add_argument(
        "--replay-artifacts", action="store_true",
        help="Export reproducible state and ledger files to an explicit path outside the workspace",
    )
    parser.add_argument(
        "--publish", action="store_true",
        help="Also put the run record in reports/analysis, where Aurora looks once it is on main (not for bulk runs)",
    )
    return parser


def load_engine(engine_dir: Path, seed: int):
    """Build the workspace's engine and its default scenario."""
    if not engine_dir.is_dir():
        raise FileNotFoundError(f"Engine directory not found: {engine_dir}")
    sys.path.insert(0, str(engine_dir))
    try:
        from engine import GUMASEngine  # default points to advanced in this repository
    except Exception as exc:
        raise RuntimeError(f"Failed to import engine entrypoint from {engine_dir}: {exc}") from exc
    engine = GUMASEngine(seed=seed)
    engine.init_scenario()
    return engine


def export(engine, output_path: Path, replay_artifacts: bool) -> None:
    """Write the final state, and the event ledger for the advanced engine."""
    if not hasattr(engine, "export_advanced_state"):
        engine.export_state(str(output_path), include_history=False)
        return
    options = {"replay_artifacts": True} if replay_artifacts else {}
    engine.export_advanced_state(
        str(output_path), include_base_history=False, include_advanced_history=False, **options,
    )


def last_turn(results, state) -> dict:
    """Report where the run stopped."""
    latest = results[-1] if results else None
    summary = getattr(latest, "summary", None)
    return {
        "turns_completed": getattr(latest, "turn", state.turn),
        "last_summary": summary() if callable(summary) else summary,
    }


def check_paths(parser: argparse.ArgumentParser, args: argparse.Namespace, workspace: Path) -> None:
    """Refuse replay artifacts inside the workspace."""
    if args.replay_artifacts and (not args.output or Path(args.output).resolve().is_relative_to(workspace)):
        parser.error("--replay-artifacts requires --output outside the workspace")


def main() -> int:
    """Run the engine, export its state, and leave a run record."""
    parser = build_parser()
    args = parser.parse_args()
    workspace, turns = Path(args.workspace).resolve(), max(0, args.turns)
    check_paths(parser, args, workspace)
    engine_dir = workspace / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
    engine = load_engine(engine_dir, args.seed)
    state, advanced = engine.get_state(), hasattr(engine, "export_advanced_state")
    if (args.replay_artifacts or args.publish) and not advanced:
        parser.error("--replay-artifacts and --publish require the advanced engine")

    before = engine._compute_system_indices() if advanced else None
    results = engine.run(turns)
    output_path = Path(args.output).resolve() if args.output else engine_dir / "advanced_skill_output.json"
    export(engine, output_path, args.replay_artifacts)
    name = engine.__class__.__name__
    payload = {
        "workspace": str(workspace),
        "engine_dir": str(engine_dir),
        "engine_mode": "advanced" if "advanced" in name.lower() else "legacy",
        "engine_class": name,
        "scenario_id": getattr(state, "scenario_id", "unknown"),
        "turns_requested": turns,
        **last_turn(results, state),
        "output_path": str(output_path),
        "output_exists": output_path.exists(),
    }
    if advanced:
        payload.update(leave_record(engine, before, workspace, output_path, args.publish))
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
