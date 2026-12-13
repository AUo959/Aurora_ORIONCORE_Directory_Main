"""6D-11. Isolated carrier panel transport and conditional development trials."""
import json
from pathlib import Path
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SLAB = runpy.run_path(str(HERE / "ORION__ANALYSIS__SLAB_TRANSPORT__v1.0__2026-12-12.py"))
PE = "G4_POLYETHYLENE"
STACKS = {
    "plain": [(PE, 10)],
    "inner": [(PE, 8), ("BPE5", 2)],
    "outer": [("BPE5", 2), (PE, 8)],
    "spread": [(PE, 9.8), ("G4_GRAPHITE", .2)],
    "water": [("G4_WATER", 10)],
}
SOURCES = {"slow": ("neutron", 2.53e-8), "fast": ("neutron", 2.), "proton": ("proton", 500.)}


def trial(name, source, seed, bound=False):
    particle, energy = SOURCES[source]
    return SLAB["simulate"](name, 10, energy, 2000, seed, particle=particle, layers=STACKS[name], bound=bound)


# Illustrative stage costs in staffed bench-months, not currency or forecasts.
# Coupon, interface, repeated-use, independent verification.
COST = {"fabric": (1, 2, 2, 1), "capture": (2, 2, 1, 2), "thermal": (1, 2, 3, 2)}
NEEDS = {"fabric": "yarn", "capture": "boron", "thermal": "graphite"}


def portfolio(order, budget, stock, fault=None, horizon=12, serial=False):
    """One shared bench. Priority order repeats after each completed stage."""
    if sorted(order) != sorted(COST) or budget < 0 or horizon < 0:
        raise ValueError("invalid funding scenario")
    stages = dict.fromkeys(order, 0)
    spent = dict.fromkeys(order, 0)
    queue = list(order)
    log = []
    while queue:
        key = queue.pop(0)
        stage = stages[key]
        cost = COST[key][stage]
        if NEEDS[key] not in stock or sum(spent.values())+cost > min(budget, horizon):
            continue
        spent[key] += cost
        failed = fault == key and stage == 2
        log.append((key, stage, cost, failed))
        if failed:
            fault = None
            stages[key] = 1
        else:
            stages[key] += 1
        if stages[key] < 4:
            queue.insert(0 if serial else len(queue), key)
    return dict(stages=stages, spent=spent, log=log, approved=False)


def sweep():
    from itertools import permutations, product
    summary = {}
    for budget, horizon, serial in product((12, 21, 26), (26,), (False, True)):
        counts = dict.fromkeys(COST, 0)
        complete = trials = 0
        for order, fault, missing in product(permutations(COST), [None, *COST], [None, *NEEDS.values()]):
            state = portfolio(order, budget, set(NEEDS.values())-{missing}, fault, horizon, serial)
            trials += 1
            for key, step in state["stages"].items():
                counts[key] += step == 4
            complete += all(step == 4 for step in state["stages"].values())
        summary[str(budget) + ("_serial" if serial else "_rotate")] = dict(trials=trials, completed=counts, all_three=complete)
    return summary


def heat_path(watts, length_m, width_m, thickness_m, delta_K):
    """Minimum ideal in-plane conductivity to reach a specified heat sink."""
    if min(watts, length_m, width_m, thickness_m, delta_K) <= 0:
        raise ValueError("positive parameters required")
    return watts*length_m/(width_m*thickness_m*delta_K)


def grid():
    for name in STACKS:
        for source in SOURCES:
            for seed in (111, 222):
                yield name, source, seed, False
                if name in ("plain", "inner", "outer") and source != "proton":
                    yield name, source, seed, True


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("RESULT", json.dumps(trial(sys.argv[1], sys.argv[2], int(sys.argv[3]), "--bound" in sys.argv)))
    else:
        rows = []
        for name, source, seed, bound in grid():
            cmd = [sys.executable, __file__, name, source, str(seed)]
            out = subprocess.check_output(cmd + (["--bound"] if bound else []), text=True)
            row, = [json.loads(x[7:]) for x in out.splitlines() if x.startswith("RESULT ")]
            rows.append(row)
        print(json.dumps(dict(transport=rows, development=sweep()), indent=2))
