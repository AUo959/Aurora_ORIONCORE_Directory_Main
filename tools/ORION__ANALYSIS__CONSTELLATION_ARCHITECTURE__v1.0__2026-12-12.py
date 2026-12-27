"""P6C. Enumerate occupancy alternatives against matched event histories."""
import json
import math
import random
import runpy
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(BASE / "tools/ORION__ANALYSIS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.py"))
P = B["P"]
CFG = json.loads((BASE / "catalog/ORION__SCENARIOS__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.json").read_text())


def workloads():
    inputs = B["sources"]()
    out = {}
    for chain, strategy in (("central", "earth"), ("distributed", "hybrid_local")):
        result = B["build"](inputs, 120, strategy)
        if result["status"] != "complete":
            raise ValueError("missing industrial baseline")
        out[chain] = max(row["workers"] for row in result["history"])
    return out


def history(seed):
    # Independent site streams preserve the same incidents as facilities are added.
    events = []
    for i, (site, (count, _, _)) in enumerate(CFG["sites"].items()):
        rng = random.Random(seed*100+i)
        for year in range(CFG["years"]):
            for _ in range(count):
                events.append(((year+rng.random())*8640, site, rng.random()))
    return sorted(events)


def repair(events, sites, staffed, autonomy, teams=1, delay=0):
    if teams < 1 or not 0 <= autonomy <= 1 or not set(staffed) <= set(sites):
        raise ValueError("invalid response resources")
    mobile = [0.0]*teams
    ready = dict.fromkeys(staffed, 0.0)
    late = trips = manual = 0
    for time, site, roll in events:
        if site not in sites or roll < autonomy:
            continue
        manual += 1
        _, travel, deadline = CFG["sites"][site]
        if site in ready:
            finish = max(time, ready[site])+CFG["repair_hours"]
            ready[site] = finish
        else:
            i = mobile.index(min(mobile))
            finish = max(time, mobile[i])+travel+delay+CFG["repair_hours"]
            mobile[i] = finish+travel
            trips += 1
        late += finish-time > deadline
    return manual, late, trips


def alternatives(network, profile, work, trials=1000, teams=1, delay=0):
    sites = CFG["networks"][network]
    fraction, autonomy = CFG["profiles"][profile]
    peak = work["central" if network == "central" else "distributed"]
    required = {"yard": math.ceil(peak*fraction), "lab": CFG["lab_posts"],
                "plant": CFG["plant_posts"] if profile == "manual" else 0}
    samples = [history(CFG["seed"]+i) for i in range(trials)]
    for mask in range(2**len(sites)):
        staff = [s for i, s in enumerate(sites) if mask & (1 << i)]
        if any(required.get(s) and s not in staff for s in sites):
            continue
        # One separate resident repair team at each occupied site.
        residents = sum(CFG["team_posts"]+required.get(s, 0) for s in staff)
        base = P["demand"](24, 24)
        extra = P["demand"](0, residents)
        due = [a+b for a, b in zip(base, extra)]
        runs = [repair(events, sites, staff, autonomy, teams, delay) for events in samples]
        yield dict(staff=staff, residents=residents, seats=max(due),
                   clean=sum(late == 0 for _, late, _ in runs),
                   late=sum(late for _, late, _ in runs)/trials,
                   trips=sum(t for _, _, t in runs)/trials,
                   queue16=P["schedule"](due, 16)["open_at_end"],
                   queue_after_loss=P["schedule"](due, 16, cancel=(3,))["open_at_end"])


def choose(rows, clean=950):
    return min((r for r in rows if r["clean"] >= clean),
               key=lambda r: (r["residents"], -r["clean"], r["trips"]), default=None)


if __name__ == "__main__":
    work = workloads()
    for name in CFG["networks"]:
        for profile in CFG["profiles"]:
            rows = list(alternatives(name, profile, work))
            print(name, profile, "minimum staff clean", rows[0]["clean"], choose(rows))
    for profile in CFG["profiles"]:
        rows = list(alternatives("depots", profile, work, teams=2))
        print("two teams", profile, choose(rows))
    for delay in (0, 12, 36):
        rows = list(alternatives("depots", "mixed", work, teams=2, delay=delay))
        print("dispatch delay", delay, rows[0]["clean"], choose(rows), choose(rows, 990))
