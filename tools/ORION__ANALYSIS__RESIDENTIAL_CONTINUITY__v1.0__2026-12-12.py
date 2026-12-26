"""P4B. Offline service demand, aggregate posts, no passenger identities."""
import argparse
import hashlib
import json
import math
import random
import runpy
from pathlib import Path

P4 = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.py")))
P1 = P4["P1"]
REGISTER = P1["ROOT"] / "catalog/ORION__EVIDENCE__FLEET_AND_RESIDENCE__v1.0__2026-12-12.json"


def reconcile(canon, cloud):
    v = P4["inputs"](canon, cloud)
    data = json.loads(REGISTER.read_text())
    if data["pins"] != v["pins"]:
        raise ValueError("source revision drift")
    roots = {"CanonRec": canon, "aurora-cloudbank-symbolic": cloud}
    P1["verify"](data, roots)

    def read(key):
        source = data["sources"][key]
        return (roots[source["repo"]] / source["path"]).read_text()

    receipt = json.loads(read("fleet"))
    if receipt["cloudbank_projection"]["legacy_aggregate_policy"] != "provenance_only":
        raise ValueError("review changed fleet authority")
    legacy = json.loads(read("legacy"))["vessels"]
    fleet = {}
    for entry in receipt["entities"]:
        key = entry["fleet_id"]
        if key in fleet:
            raise ValueError("duplicate projection")
        craft = json.loads(read(entry["design_source_path"]))
        spec = craft.get("specifications", {})
        guests = (spec["crew"]["guest_berths"] if key == "ORF-01"
                  else spec.get("mass", {}).get("max_passengers", 0))
        fleet[key] = dict(name=entry["display_name"], duty=entry["routine_mission_class"],
                          design_guest_places=guests, confirmed_earth_service_places=0)
    for key in ("Guardian Sentinel", "Logistics Alpha", "Repair Tender Beta"):
        if key not in read("manifest") or key not in read(key):
            raise ValueError("support assignment changed")
        fleet[key] = dict(name=key, duty="support", confirmed_earth_service_places=0)
    return v, dict(assets=fleet, historical_only_or_duplicate=list(legacy),
                   symbolic_excluded=True, register_sha256=hashlib.sha256(REGISTER.read_bytes()).hexdigest())


def demand(core, rotating, core_period=12, rotating_period=4, offsets=None, windows=12):
    """Paired relief requests per 180-day window. Periods in windows."""
    groups = ((core, core_period), (rotating, rotating_period))
    if min(core, rotating) < 0 or min(core_period, rotating_period, windows) < 1:
        raise ValueError("invalid cohorts")
    due = [0]*windows
    for n, period in groups:
        for post in range(n):
            start = offsets.randrange(period) if offsets else post % period
            for slot in range(start, windows, period):
                due[slot] += 1
    return due


def schedule(due, seats, neighbor=0, leave=0, protected=0, cancel=(), local=8):
    """Fixed due dates, FIFO matched pairs. No forced extension or automatic reassignment."""
    capacity = seats-neighbor-leave-protected
    if min(seats, neighbor, leave, protected, capacity, *due) < 0 or local <= 0:
        raise ValueError("invalid allocation")
    queue, log = [], []
    late = 0
    for i, requests in enumerate(due):
        queue.extend([i]*requests)
        available = 0 if i in cancel else capacity
        late += max(0, requests - max(0, available - (len(queue)-requests)))
        served, queue = queue[:available], queue[available:]
        # Leave is an independent matched exchange with temporary cover.
        orion = len(served) + (0 if i in cancel else leave)
        log.append(dict(window=i, due=requests, rotations=len(served), overdue=len(queue),
                        oldest_wait_windows=i-queue[0]+1 if queue else 0,
                        orion_each_way=orion, shuttle_cycles=2*math.ceil(orion/local),
                        shared_trunk_each_way=orion+(0 if i in cancel else neighbor),
                        missed_other_pairs=neighbor+leave if i in cancel else 0))
    return dict(log=log, late_requests=late, open_at_end=len(queue),
                peak_queue=max(x["overdue"] for x in log))


def interchange(v, distance, exchanges, dwell=6):
    """Optimistic straight-line round trips. Distance km, dwell hours per sortie."""
    if distance < 0 or exchanges < 1 or dwell < 0:
        raise ValueError("invalid link")
    result = {}
    cycles = {}
    for name in ("pioneer", "lace"):
        craft = v[name]
        perf = craft["performance"]
        seats = craft["mass"]["max_passengers"]
        hours = 2*distance/(perf["cruise_speed_ms"]*3.6) + dwell
        cycle = max(hours, perf.get("standard_transfer_cycle_hours", 0))
        cycles[name] = (seats, cycle, 2*distance <= perf["max_range_km"])
        sorties = math.ceil(exchanges/seats)
        result[name] = dict(one_way_sorties=sorties, elapsed_h_per_direction=sorties*cycle,
                            passes_range_only=2*distance <= perf["max_range_km"],
                            within_two_day_slot=2*distance <= perf["max_range_km"] and sorties*cycle <= 48)
    # Independent craft and docking slots. Try every nonempty split.
    allocations = []
    for first in range(1, exchanges):
        pair = [(cycles["pioneer"], first), (cycles["lace"], exchanges-first)]
        if all(valid for (_, _, valid), _ in pair):
            elapsed = max(math.ceil(n/seats)*cycle for (seats, cycle, _), n in pair)
            allocations.append((elapsed, first))
    if allocations:
        elapsed, first = min(allocations)
        result["parallel"] = dict(elapsed_h_per_direction=elapsed, pioneer_places=first,
                                  lacewing_places=exchanges-first, within_two_day_slot=elapsed <= 48)
    return result


def run(canon, cloud, seed=42, draws=10000):
    v, inventory = reconcile(canon, cloud)
    if draws < 1:
        raise ValueError("draws must be positive")
    local = v["pioneer"]["mass"]["max_passengers"]
    guests = v["flag"]["crew"]["guest_berths"]
    size = v["counts"][0]
    core = size//2
    due = demand(core, size-core)
    scenarios = {}
    for name, seats, neighbor, leave, protected, cancel in [
        ("verified", 0, 0, 0, 0, ()), ("flagship_only", guests, 0, 0, 0, ()),
        ("dedicated", 12, 0, 2, 2, ()), ("shared", 16, 4, 2, 2, ()),
        ("shared_loss", 16, 4, 2, 2, (2,)), ("expanded", 20, 4, 2, 2, (2,)),
        ("full_leave", 24, 4, 4, 2, (2,)),
        ("hub_closed", 16, 4, 2, 2, (2, 3))]:
        scenarios[name] = schedule(due, seats, neighbor, leave, protected, cancel, local)
    rng = random.Random(seed)
    peaks = sorted(max(demand(core, size-core, offsets=rng)) for _ in range(draws))
    profiles = {f"{c}-{r}": demand(core, size-core, c, r, windows=math.lcm(c, r))
                for c, r in [(8, 2), (12, 4), (16, 4), (20, 6)]}
    exchanges = scenarios["shared"]["log"][0]["orion_each_way"]
    cycles = math.ceil(exchanges/local)
    hours = v["pioneer"]["performance"]["standard_transfer_cycle_hours"]
    transfer_days = math.ceil(cycles*hours/24)
    overlap = 3
    # All inbound passengers charged for the entire overlap, plus shuttle staging days.
    extra = exchanges*(overlap + 2*transfer_days)
    loads = dict(peak_residents=size+exchanges, transfer_days_each_way=transfer_days,
                 extra_person_days_ceiling=extra, extra_food_kg=extra*P4["FOOD"],
                 extra_water_l=extra*(v["ration"]["drink"]+v["ration"]["hygiene"])*(1-v["loop"]),
                 shuttle_hours=2*cycles*hours)
    # Illustrative path lengths only. No assumption that the industrial site is a hub.
    links = {km: interchange(v, km, exchanges) for km in (1000, 10000, 100000, 200000)}
    p2 = P4["P2"]
    factory = {name: p2["support"](name, 72)["EM"][0]*72*3600
               for name in ("EM-L4", "EM-L5", "EM-L2", "SE-L1", "SE-L2")}
    expanded_links = {n: interchange(v, 10000, n) for n in (12, 14, 18)}
    return dict(expanded_links=expanded_links, interchange=links, em_l5_separation_floor_km=factory, pins=v["pins"], fleet=inventory, profiles=profiles, scenarios=scenarios,
                phase_sensitivity=dict(seed=seed, draws=draws, median_peak=peaks[draws//2],
                                       p95_peak=peaks[math.ceil(.95*draws)-1],
                                       all_due_fit={n: sum(x <= n for x in peaks)/draws for n in (8, 12, 14, 15, 16)}),
                loads=loads, location="unresolved", canon_change=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canon", type=Path)
    parser.add_argument("cloud", type=Path)
    parser.add_argument("--seed", type=int, default=42)
    print(json.dumps(run(**vars(parser.parse_args())), indent=2, allow_nan=False))
