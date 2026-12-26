"""Post-hoc probe: does the P5 fire hold explain the fast-insertion result? The hold is lifted in memory only."""
import argparse
import json
import multiprocessing
from pathlib import Path

import run_multiseed as campaign

VARIANTS = {"P3": "P3_point_defense", "P5_fast": "P5_fast", "P5_fast_no_hold": "P5_fast"}


def no_restriction(_state):
    """Let the boarding side keep firing on its objective."""
    return {}


def rebel_flagship_lost(state):
    """Tell whether the rebel flagship is out of action."""
    return any(v["side_id"] == "rebel" and v["role"] == "flagship_command"
               and v["disposition"] in campaign.OUT_OF_ACTION for v in state["vessels"])


def probe(task):
    """Run one variant and record when the rebel flagship leaves action, and the hold length."""
    from simulation.runtime.gumas_battle_orchestrator import execute_macrostep
    from simulation.runtime.gumas_sensing_weapons import kernel

    variant, index = task
    hold = kernel.restricted_objectives
    if variant.endswith("no_hold"):
        kernel.restricted_objectives = no_restriction
    inputs = campaign.resolve(VARIANTS[variant], index)
    state, checkpoint = inputs.initial_state, None
    flagship_out, held, result = None, 0, {"can_continue": True}
    while result["can_continue"]:
        held += bool(kernel.restricted_objectives(state))
        result = execute_macrostep(state, inputs.baseline, inputs.run_context, checkpoint)
        state, checkpoint = result["committed_state"], result["checkpoint"]
        if flagship_out is None and rebel_flagship_lost(state):
            flagship_out = state["macrostep_index"]
    kernel.restricted_objectives = hold
    return {"variant": variant, "seed_index": index, "steps": state["macrostep_index"], "hold_steps": held,
            "rebel_flagship_out_step": flagship_out, "losses": campaign.fleet_losses(state),
            "victor": result["phase8_resolution_state"]["terminal_outcome"]["victor_side_id"],
            "final_state_sha256": state["state_sha256"]}


def main():
    """Probe the seeds in which a P5 fast-insertion mission reached INSERT."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("battles", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    rows = map(json.loads, args.battles.read_text().splitlines())
    seeds = sorted(r["seed_index"] for r in rows if r["arm"] == "P5_fast" and any("INSERT" in k for k in r["counts"]))
    out = args.out.resolve()
    tasks = [(variant, index) for index in seeds for variant in VARIANTS]
    with multiprocessing.Pool(args.workers, campaign.start_worker) as pool, out.open("w") as stream:
        for row in pool.imap_unordered(probe, tasks):
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()


if __name__ == "__main__":
    main()
