"""Run paired exploratory battles over many seeds with the unmodified pinned engine; never publishes."""
import argparse
import collections
import copy
import hashlib
import json
import multiprocessing
import os
import sys
import time
from pathlib import Path

ROOT = Path(os.environ["GUMAS_CLOUDBANK_ROOT"])
CANON = Path(os.environ["GUMAS_CANONREC_ROOT"])
SCENARIOS = "simulation/scenarios/gumas/SCENARIO__P17_JUDICATOR_PRIME_{}.json"
ARMS = {
    "P2_size_tier": "SIZE_TIER__v0.1__2026-12-19",
    "P3_point_defense": "POINT_DEFENSE__v0.1__2026-12-20",
    "P4_massed": "MOUNTS_MASSED__v0.1__2026-12-21",
    "P4_split": "MOUNTS_SPLIT__v0.1__2026-12-21",
    "P5_missions": "BOARDING_MISSIONS__v0.1__2026-12-21",
    "P5_fast": "BOARDING_MISSIONS_FAST_INSERTION__v0.1__2026-12-21",
    "P6_logistics": "LOGISTICS__v0.1__2026-12-21",
}
OUT_OF_ACTION = {"destroyed", "disabled"}


def seed_value(index):
    """Return a predeclared 64-bit seed; index 0 is the frozen baseline seed."""
    if index == 0:
        return None
    return int.from_bytes(hashlib.sha256(f"GUMAS-P3-P6-MULTISEED-20261226|{index}".encode()).digest()[:8], "big")


def resolve(arm, index):
    """Resolve one scenario through the normal path with only the seed replaced."""
    from simulation.runtime.gumas_asymmetric import scenario as asym

    original = asym.control_documents
    seed = seed_value(index)

    def seeded():
        """Return the frozen control documents with the run seed."""
        baseline, calibration, source_set = original()
        baseline = copy.deepcopy(baseline)
        if seed is not None:
            baseline["determinism"]["seed_u64"] = seed
        return baseline, calibration, source_set

    asym.control_documents = seeded
    try:
        return asym.resolve_asymmetric_inputs(CANON, asym.load_scenario(SCENARIOS.format(ARMS[arm])))
    finally:
        asym.control_documents = original


def tally_shots(counts, attempts):
    """Accumulate fired shots, hits, effect and the peak concentration on one target."""
    shots = [a for a in attempts if a.get("fired")]
    counts["fired"] += len(shots)
    counts["hit"] += sum(bool(a.get("hit")) for a in shots)
    counts["effect_milliunits"] += sum(int(a.get("delivered_effect_milliunits") or 0) for a in shots)
    targets = collections.Counter(a["target_ship_id"] for a in shots)
    counts["peak_on_target"] = max(counts["peak_on_target"], *targets.values(), 0)


def tally_boarding(counts, boarding):
    """Accumulate boarding launches and mission commits, refusals and endings."""
    missions = boarding.get("missions", {})
    counts["legacy_launches"] += len(boarding.get("launches", []))
    counts["legacy_resolutions"] += len(boarding.get("resolutions", []))
    counts["missions_committed"] += len(missions.get("committed", []))
    counts["mission_refusals"] += len(missions.get("refusals", []))
    for mission in missions.get("completed", []):
        counts["mission_end_" + "_".join(h["state"] for h in mission["history"])] += 1


def tally(counts, result):
    """Accumulate the Phase-6 and Phase-7 activity of one macrostep."""
    receipt = result.get("phase6_receipt") or {}
    tally_shots(counts, receipt.get("weapon_attempts", []))
    tally_boarding(counts, receipt.get("boarding") or {})
    counts["command_seized"] += len(receipt.get("boarding_effect_descriptors", []))
    counts["resupply_transfers"] += len(receipt.get("resupply_transfers", []))
    counts["armor_repairs"] += len((result.get("phase7_receipt") or {}).get("armor_repair", []))


def fleet_losses(state):
    """Count ships out of action by side and size tier."""
    out = {}
    for vessel in state["vessels"]:
        side = out.setdefault(vessel["side_id"], {"ships": 0, "out": 0, "tiers": collections.Counter()})
        side["ships"] += 1
        if vessel["disposition"] in OUT_OF_ACTION:
            side["out"] += 1
            side["tiers"][str((vessel.get("size_tier") or {}).get("tier", "UNSTATED"))] += 1
    return out


def battle(task):
    """Run one arm and seed to its Phase-8 terminal outcome."""
    from simulation.runtime.gumas_battle_orchestrator import execute_macrostep

    arm, index = task
    started = time.monotonic()
    inputs = resolve(arm, index)
    state, checkpoint = inputs.initial_state, None
    counts = collections.Counter()
    ledger, first_fire = [], None
    for step in range(1, 2201):
        result = execute_macrostep(state, inputs.baseline, inputs.run_context, checkpoint)
        state, checkpoint = result["committed_state"], result["checkpoint"]
        ledger.append(result["ledger_entry"]["ledger_entry_sha256"])
        tally(counts, result)
        if counts["fired"] and first_fire is None:
            first_fire = step
        if not result["can_continue"]:
            break
    return {
        "arm": arm, "seed_index": index, "seed_u64": inputs.run_context["seed_u64"], "steps": step,
        "terminated": not result["can_continue"], "first_fire_step": first_fire,
        "terminal_outcome": result["phase8_resolution_state"]["terminal_outcome"],
        "losses": fleet_losses(state), "counts": dict(sorted(counts.items())),
        "ledger_head_sha256": ledger[-1],
        "ledger_chain_sha256": hashlib.sha256("\n".join(ledger).encode("ascii")).hexdigest(),
        "final_state_sha256": state["state_sha256"], "wall_seconds": round(time.monotonic() - started, 1),
    }


def start_worker():
    """Put CloudBank on the path."""
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))


def pending(out, seeds, arms):
    """List the arm and seed pairs that the output file does not hold yet."""
    lines = out.read_text().splitlines() if out.exists() else []
    done = {(row["arm"], row["seed_index"]) for row in map(json.loads, lines)}
    wanted = [(arm, index) for index in range(seeds[0], seeds[1] + 1) for arm in arms]
    return [task for task in wanted if task not in done]


def main():
    """Run every missing arm and seed pair and append one JSON line per battle."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seeds", type=int, nargs=2, default=(1, 48), help="first and last seed index")
    parser.add_argument("--arms", nargs="*", default=list(ARMS))
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    out = args.out.resolve()
    tasks = pending(out, args.seeds, args.arms)
    with multiprocessing.Pool(args.workers, start_worker) as pool, out.open("a") as stream:
        for row in pool.imap_unordered(battle, tasks):
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()


if __name__ == "__main__":
    main()
