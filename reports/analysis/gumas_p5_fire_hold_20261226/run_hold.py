"""Measure the Phase-6 v1.8.0 boarding fire hold on fresh seeds; the engine files are never changed."""
import argparse
import hashlib
import json
import multiprocessing
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gumas_p3_p6_multiseed_20261226"))
import run_multiseed as campaign  # noqa: E402

ARMS = {"no_boarding": "P3_point_defense", "new_rule": "P5_fast", "always_hold": "P5_fast"}


def seed_value(index):
    """Return a predeclared 64-bit seed that the first campaign did not use."""
    return int.from_bytes(hashlib.sha256(f"GUMAS-P5-FIRE-HOLD-20261226|{index}".encode()).digest()[:8], "big")


def hold_always(mission, _target, _macrostep):
    """Hold fire for the whole insertion, as before v1.8.0."""
    return {**mission, "hold_fire": True}


def battle(task):
    """Run one arm and seed and count the steps that began under a hold."""
    from simulation.runtime.gumas_sensing_weapons import kernel, missions

    arm, index = task
    decide, restricted, held = missions._decide_hold, kernel.restricted_objectives, []

    def counted(state):
        """Record whether any side is holding fire this step."""
        out = restricted(state)
        held.append(bool(out))
        return out

    kernel.restricted_objectives = counted
    if arm == "always_hold":
        missions._decide_hold = hold_always
    try:
        row = campaign.battle((ARMS[arm], index))
    finally:
        missions._decide_hold, kernel.restricted_objectives = decide, restricted
    return {**row, "arm": arm, "hold_steps": sum(held)}


def main():
    """Run every missing arm and seed pair and append one JSON line per battle."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    out = args.out.resolve()
    campaign.seed_value = seed_value
    tasks = campaign.pending(out, (1, 48), list(ARMS))
    with multiprocessing.Pool(args.workers, campaign.start_worker) as pool, out.open("a") as stream:
        for row in pool.imap_unordered(battle, tasks):
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()


if __name__ == "__main__":
    main()
