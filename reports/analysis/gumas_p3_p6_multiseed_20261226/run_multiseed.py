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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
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


def tally(counts, result):
    """Accumulate the Phase-6 and Phase-7 activity of one macrostep."""
    receipt = result.get("phase6_receipt") or {}
    shots = [a for a in receipt.get("weapon_attempts", []) if a.get("fired")]
    counts["fired"] += len(shots)
    counts["hit"] += sum(bool(a.get("hit")) for a in shots)
    counts["effect_milliunits"] += sum(int(a.get("delivered_effect_milliunits") or 0) for a in shots)
    targets = collections.Counter(a["target_ship_id"] for a in shots)
    counts["peak_on_target"] = max(counts["peak_on_target"], *targets.values(), 0)
    boarding = receipt.get("boarding") or {}
    counts["legacy_launches"] += len(boarding.get("launches", []))
    counts["legacy_resolutions"] += len(boarding.get("resolutions", []))
    missions = boarding.get("missions") or {}
    counts["missions_committed"] += len(missions.get("committed", []))
    counts["mission_refusals"] += len(missions.get("refusals", []))
    counts["command_seized"] += len(receipt.get("boarding_effect_descriptors", []))
    for mission in missions.get("completed", []):
        counts["mission_end_" + "_".join(h["state"] for h in mission["history"])] += 1
    counts["resupply_transfers"] += len(receipt.get("resupply_transfers", []))
    phase7 = result.get("phase7_receipt") or {}
    counts["armor_repairs"] += len(phase7.get("armor_repair", []))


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


def start_worker(work):
    """Put CloudBank on the path and install the optional speedups."""
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))
    if work:
        import accel

        accel.install(work)


def main():
    """Run every missing arm and seed pair and append one JSON line per battle."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seeds", type=int, nargs=2, default=(1, 48), help="first and last seed index")
    parser.add_argument("--arms", nargs="*", default=list(ARMS))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--accel", type=Path, help="build directory for the byte-identical speedups")
    args = parser.parse_args()
    out = args.out.resolve()
    work = args.accel.resolve() if args.accel else None
    if work and not list(work.glob("fc_kernel*.so")):
        import accel

        accel.build(ROOT, work)
    done = set()
    if out.exists():
        done = {(r["arm"], r["seed_index"]) for r in map(json.loads, out.read_text().splitlines())}
    tasks = [(a, i) for i in range(args.seeds[0], args.seeds[1] + 1) for a in args.arms if (a, i) not in done]
    with multiprocessing.Pool(args.workers, start_worker, (work,)) as pool, out.open("a") as stream:
        for row in pool.imap_unordered(battle, tasks):
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            print(row["arm"], row["seed_index"], row["steps"], row["wall_seconds"], flush=True)


if __name__ == "__main__":
    main()
