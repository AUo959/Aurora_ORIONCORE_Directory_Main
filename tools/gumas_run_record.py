"""Write the short record a finished strategic GUMAS run leaves for Aurora."""

# A record says what happened, what decided it and how to replay it. The contract is
# catalog/schemas/gumas_run_record.schema.json; battles use the same one in CloudBank.
# Aurora reads reports/analysis/gumas_*/run_record.json from main, so a run reaches them
# only when someone publishes its record and commits it. Bulk training runs never publish.
# Records are L2 results: never canon.

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess  # nosec B404 - fixed git commands, no shell
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "AUo959/Aurora_ORIONCORE_Directory_Main"
FILE_NAME = "run_record.json"
# A squash merge drops the branch commit a run was made at, so a published record names the commit that holds it.
SAME_COMMIT = "SAME_AS_RECORD"
MAX_BYTES = 16_384
Indices = Tuple[float, float, Dict[str, Any]]
# The four weighted parts whose sum is the engine's stability index.
STABILITY_PARTS = {
    "stability_contrib_population": "population stability",
    "stability_contrib_legitimacy": "trust in leaders",
    "stability_contrib_trust": "trust between factions",
    "stability_contrib_conflict_relief": "fewer active conflicts",
}
MEMORY_ENDS = {"stability": "final_stability", "risk": "final_risk", "civil_wars": "final_insurgencies"}
ONE_GALAXY = "One galaxy with one seed. It shows how this run ended, not what would change the result."


def digest(value: Any) -> str:
    """Hash plain data in one stable form."""
    text = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def code_state(root: Path = ROOT) -> Tuple[str, bool]:
    """Return the checked-out commit, and whether the engine and its tools match it."""
    head = subprocess.run(  # nosec B603 B607 - fixed argv, no shell
        ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, check=True
    ).stdout.strip()
    changes = subprocess.run(  # nosec B603 B607 - fixed argv, no shell
        ["git", "status", "--porcelain", "--", "GUMAS_SIM_2.5", "skills/gumas-simulation-engine", "tools"],
        cwd=root, capture_output=True, text=True, check=True,
    ).stdout.strip()
    return head, not changes


def evidence(paths: Sequence[Path], root: Path = ROOT) -> List[Dict[str, str]]:
    """List committed result files with their hashes."""
    return [
        {
            "repository": REPOSITORY,
            "path": path.resolve().relative_to(root.resolve()).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        for path in paths
    ]


def _replay(
    code: Tuple[str, bool], command: str, inputs: Mapping[str, Any], expect: Mapping[str, Any],
) -> Dict[str, Any]:
    """Say how to run it again and what a faithful replay must reproduce."""
    return {
        "repository": REPOSITORY, "commit": code[0], "clean": code[1],
        "command": command, "inputs": dict(inputs), "expect": dict(expect),
    }


def _record(**fields: Any) -> Dict[str, Any]:
    """Fill in what is true of every strategic run; "study" is the contract's kind for anything but one battle."""
    return {
        "schema": "aurora.gumas_run_record.v1", "kind": "study", "layer": "L2",
        "canon_status": "non_canon_simulation_instance", "canon_promotion": False, "grade": "exploratory",
        "finished_on": datetime.now(timezone.utc).date().isoformat(), "evidence": [], "checks_passed": None, **fields,
    }


def indices(engine: Any) -> Indices:
    """Read the engine's stability and risk indices, and their parts, without advancing it."""
    return engine._compute_system_indices()  # pylint: disable=protected-access


def outcome(engine: Any) -> Dict[str, str]:
    """Hash the final galaxy and its event ledger, leaving out clocks and local source files."""
    base = engine.get_state().to_dict(include_history=False)
    base.pop("timestamp", None)
    extension = engine.get_v3_state()
    state = {"base": base, "v3": extension.to_dict() if extension else {}}
    ledger = engine._event_ledger_records  # pylint: disable=protected-access
    return {"final_state_sha256": digest(state), "event_ledger_sha256": digest(ledger)}


def galaxy_measured(engine: Any, before: Indices, after: Indices) -> Dict[str, Any]:
    """Count what the run produced and where it ended."""
    ledger = engine._event_ledger_records  # pylint: disable=protected-access
    events = Counter(str(item["event_type"]) for item in ledger)
    parts = after[2]
    return {
        "turns": engine.get_state().turn,
        "stability_start": round(before[0], 4), "stability_end": round(after[0], 4),
        "risk_start": round(before[1], 4), "risk_end": round(after[1], 4),
        "active_conflicts_end": parts["active_conflict_count"],
        "active_insurgencies_end": parts["active_insurgency_count"],
        "civil_war_onsets": events["CIVIL_WAR_ONSET"],
        "rebellion_onsets": events["REBELLION_ONSET"],
        "state_fragmentations": events["STATE_FRAGMENTATION"],
        "diplomatic_agreements": events["DIPLOMATIC_AGREEMENT"],
    }


def _galaxy_happened(engine: Any, before: Indices, after: Indices) -> Dict[str, Any]:
    """Tell what the run produced and where it ended."""
    measured = galaxy_measured(engine, before, after)
    return {
        "summary": f"After {measured['turns']} turns stability went from {before[0]:.3f} to {after[0]:.3f} and risk "
        f"from {before[1]:.3f} to {after[1]:.3f}. Civil war broke out {measured['civil_war_onsets']} times and "
        f"{measured['diplomatic_agreements']} diplomatic agreements were reached. At the end "
        f"{measured['active_insurgencies_end']} insurgencies and {measured['active_conflicts_end']} conflicts "
        "between factions were active.",
        "measured": measured,
    }


def _galaxy_decided(before: Indices, after: Indices) -> Dict[str, Any]:
    """Split the change in stability into the parts the engine adds up."""
    moved = {name: after[2][key] - before[2][key] for key, name in STABILITY_PARTS.items()}
    largest = max(moved, key=lambda name: abs(moved[name]))
    return {
        "basis": "engine_rule",
        "summary": f"Stability is a fixed weighted sum of four parts, so its change of {after[0] - before[0]:+.3f} "
        f"splits exactly. The largest part was {largest} ({moved[largest]:+.3f}). What moved each part is not "
        "established by one run.",
        "measured": {f"stability_from_{name.replace(' ', '_')}": round(value, 4) for name, value in moved.items()},
    }


def galaxy_record(
    engine: Any, before: Indices, code: Tuple[str, bool], replayed: Optional[bool] = None,
) -> Dict[str, Any]:
    """Record one finished run of the default scenario; *replayed* says whether a second run matched."""
    state, after, expect = engine.get_state(), indices(engine), outcome(engine)
    return _record(
        run_id=f"GUMAS.GALAXY.{state.scenario_id}.T{state.turn}.S{state.seed}.{expect['final_state_sha256'][:12]}",
        title=f"Strategic galaxy run: {state.scenario_id}, {state.turn} turns, seed {state.seed}",
        what_happened=_galaxy_happened(engine, before, after),
        what_decided_it=_galaxy_decided(before, after),
        replay=_replay(
            code,
            "python skills/gumas-simulation-engine/scripts/run_gumas_advanced.py "
            f"--turns {state.turn} --seed {state.seed} --output <folder>/state.json",
            {"seed": state.seed, "turns": state.turn, "scenario_id": state.scenario_id},
            {**expect, "where": f"replay.expect in the {FILE_NAME} the command writes"},
        ),
        checks_passed=replayed,
        limits=[ONE_GALAXY, "Stability and risk are the engine's own scores, not measurements of anything real."],
    )


def memory_measured(baseline: Mapping[str, Any], memory: Mapping[str, Any]) -> Dict[str, Any]:
    """Take the measures of both arms of the memory comparison."""
    arms = {"off": baseline, "on": memory}
    ends = {f"{name}_{arm}": run[key] for name, key in MEMORY_ENDS.items() for arm, run in arms.items()}
    return {**ends, "mean_risk_off": baseline["mean_risk"], "mean_risk_on": memory["mean_risk"]}


def memory_record(baseline: Mapping[str, Any], memory: Mapping[str, Any], code: Tuple[str, bool]) -> Dict[str, Any]:
    """Record the comparison of one seed with the memory rules off and on."""
    seed, turns = memory["seed"], memory["turns"]
    ends = memory_measured(baseline, memory)
    expect = {"off_sha256": digest(baseline), "on_sha256": digest(memory)}
    return _record(
        run_id=f"GUMAS.MEMORY_AB.T{turns}.S{seed}.{digest(expect)[:12]}",
        title=f"What does the memory and consequence stack change? {turns} turns, seed {seed}, off and on",
        what_happened={
            "summary": f"With the stack on, stability ended at {ends['stability_on']:.3f} against "
            f"{ends['stability_off']:.3f} without it, risk at {ends['risk_on']:.3f} against {ends['risk_off']:.3f}, "
            f"and civil wars still running at {ends['civil_wars_on']} against {ends['civil_wars_off']}.",
            "measured": ends,
        },
        what_decided_it={
            "basis": "paired_comparison",
            "summary": "The seed, scenario and turns were the same, so the whole stack accounts for the difference on "
            "this seed. Its rules were switched together, so no single rule is singled out.",
            "measured": {f"{name}_change": round(ends[f"{name}_on"] - ends[f"{name}_off"], 4) for name in MEMORY_ENDS},
        },
        replay=_replay(
            code, f"python tools/gumas_memory_run.py --turns {turns} --seed {seed} --out-json <folder>/result.json",
            {"seed": seed, "turns": turns},
            {**expect, "where": f"replay.expect in the {FILE_NAME} the command writes"},
        ),
        limits=["One seed. The size and even the direction of the difference may not hold on others."],
    )


def observatory_record(
    metrics: Mapping[str, Any], files: List[Path], code: Tuple[str, bool], checked: Optional[bool],
) -> Dict[str, Any]:
    """Record the long multi-seed cycle; *checked* is None when its determinism check was skipped."""
    runs, turns = metrics["per_seed"], metrics["turns"]
    alive = sum(bool(run["verdict"]["living_galaxy"]) for run in runs)
    seeds = ",".join(str(seed) for seed in metrics["seeds"])
    ends = {f"late_civil_wars_seed_{run['seed']}": run["sustained_civil_war_load"] for run in runs[:20]}
    result = digest(runs)
    return _record(
        run_id=f"GUMAS.OBSERVATORY.T{turns}.{result[:12]}",
        title=f"Does conflict keep returning without collapse? {turns} turns on {len(runs)} seeds",
        what_happened={
            "summary": f"{alive} of {len(runs)} galaxies stayed alive for {turns} turns: conflict came back, peace was "
            "never permanent, and civil war never took over for good.",
            "measured": {"seeds": len(runs), "living_galaxies": alive, **ends},
        },
        what_decided_it={
            "basis": "not_established",
            "summary": "Every seed ran with the whole mechanic stack on, so this shows that the pattern holds, not "
            "which rule causes it.",
            "measured": {},
        },
        replay=_replay(
            code, f"python tools/observatory_240_cycle.py --turns {turns} --seeds {seeds}",
            {"seeds": seeds, "turns": turns},
            {"per_seed_sha256": result, "where": f"replay.expect in the {FILE_NAME} the command writes"},
        ),
        evidence=evidence(files), checks_passed=checked,
        limits=[f"{len(runs)} chosen seeds, not a sample that supports a rate."],
    )


def save(record: Mapping[str, Any], folder: Path) -> Path:
    """Write a record in its one stable form."""
    text = json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise ValueError("The run record is too large for Aurora to read")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / FILE_NAME
    target.write_text(text, encoding="utf-8")
    return target


def publish(record: Mapping[str, Any], root: Path = ROOT, files: Sequence[Path] = ()) -> Path:
    """Put a record and its own copy of its result files where Aurora looks once they are on main."""
    if not record["replay"]["clean"]:
        raise ValueError("Commit the engine and tool changes first: a published run must be replayable")
    folder = root / "reports" / "analysis" / str(record["run_id"]).lower().replace(".", "_")
    folder.mkdir(parents=True, exist_ok=True)
    # Another run can overwrite the originals, so the record vouches only for copies in its own folder.
    copies = [Path(shutil.copyfile(path, folder / path.name)) for path in files]
    kept = {**record, "replay": {**record["replay"], "commit": SAME_COMMIT}}
    if copies:
        kept["evidence"] = evidence(copies, root)
    return save(kept, folder)
