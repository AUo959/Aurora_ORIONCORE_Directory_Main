"""6D-6. Read-only integration of a pinned research archive with Orion fixtures."""
from collections import Counter
from functools import lru_cache
import hashlib
import io
import itertools
import json
import math
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import zipfile

F = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__FISSION_TRANSPORT__v1.0__2026-12-12.py")))
E = F["E"]
W = E["R"]["W"]
P = W["D"]["P"]
PIN = "860d2b55a5279a5c34fdbf590b92fbcd303c781e9f03d45020b176b062603c1f"
YARDS = {"fission": 4, "mixed": 8, "fusion": 12}
PLANTS = {"fission": "fusion_yard", "fusion": "fusion_local", "distributed": "fusion_yard"}
TOURS = {"short": 1, "two": 4, "six": 12, "resident": None}


def control(path):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise ValueError("unknown control revision")
    with tempfile.TemporaryDirectory() as temp, zipfile.ZipFile(io.BytesIO(raw)) as archive:
        archive.extractall(temp)
        root = Path(temp)/"Orion_Fusion_Shielding_L1"
        for line in (root/"SHA256SUMS").read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            if hashlib.sha256((root/name).read_bytes()).hexdigest() != digest:
                raise ValueError(name)
        script = root/"model/run.py"
        out = root/"replay"
        subprocess.run([sys.executable, "-I", str(script), "--out", str(out)], check=True,
                       stdout=subprocess.DEVNULL)
        for name in ("opening_decisions.csv", "named_traces.json", "scenario_grid.jsonl", "summary.json"):
            if (out/name).read_bytes() != (root/"results"/name).read_bytes():
                raise ValueError(name)
        model = runpy.run_path(str(script))
        return model["read"](), model["design"]


def drives():
    result = {}
    for name, isp, extra, tank in (("chemical", 450, 0, .08), ("fission", 900, 30, .16),
                                    ("fusion", 9200, 30, .16)):
        pair = [F["thermal"](flag, isp, extra, tank) for flag in (False, True)]
        earth, orion = E["annual"](*pair)
        result[name] = (earth, orion, pair[0]["jet_mw"])
    return result


@lru_cache(None)
def calendar(tour, cancel=()):
    # 24 study posts plus 24 rotating posts. Two other visits held for leave.
    period = TOURS[tour]
    due = P["demand"](24 if period else 0, 24, core_period=period or 12)
    plan = P["schedule"](due, 24, neighbor=6, leave=2, protected=2, cancel=cancel)
    return max(due), plan["peak_queue"], plan["open_at_end"]


def station(c, design, yard, plant, arch, stress="normal", supply="reference",
            route="reference", evidence="reference"):
    keys = dict(power=PLANTS[plant], logistics=supply, route=route, evidence=evidence, stress=stress)
    g = {k: c["grid"][k][v] for k, v in keys.items()}
    g["power"] = dict(g["power"], yard_t_per_month=YARDS[yard])
    if plant == "distributed":
        # Two assumed 0.475 MWe stations, one unavailable during thermal stress.
        if stress == "hot_orbit":
            g["power"]["local_mwe"] /= 2
    return design(c, g["route"], arch, g)


@lru_cache(None)
def pattern(days, away, cycle, outages):
    occupied = [True]*days
    for start, length in away:
        if start < 0 or length <= 0 or start+length > days or not all(occupied[start:start+length]):
            raise ValueError("invalid absence")
        occupied[start:start+length] = [False]*length
    months = Counter(i//30 for i, present in enumerate(occupied) if present)
    off = max(sum(count for m, count in months.items() if (m+j) % cycle in outages)
              for j in range(cycle))
    return sum(occupied), off


def split_short(first=14, cancel=()):
    # Separate phase cohorts. Each post repeats at 180 days, offset by 42 days.
    # Leave-only visits still protect two leave and two contingency pairs.
    if not 0 <= first <= 30:
        raise ValueError("invalid cohort")
    slots = []
    for phase in (0, 1):
        due = [first if phase == 0 else 30-first]*12
        holds = 6 if phase == 0 else 0
        blocked = tuple(i//2 for i in cancel if i % 2 == phase)
        slots.append(P["schedule"](due, 24, neighbor=holds, protected=2, leave=2,
                                   cancel=blocked)["open_at_end"])
    return tuple(slots)


def exposure(c, state, arch, plant, stress, days, away=(), route="reference", evidence="reference"):
    """Worst recurring monthly phase, excluding absent days, with explicit travel."""
    grid = c["grid"]
    d, ev, st = c["designs"][arch], grid["evidence"][evidence], grid["stress"][stress]
    base = grid["route"][route]["fixed_rate_msv_per_day"]*(1-ev.get(d["passive_credit_key"], 0))
    on = base*(1-ev.get(d["active_credit_key"], 0)) if state["field_ready"] else base
    occupied, off = pattern(days, tuple(away), st["ops_cycle_months"], tuple(st["off_months_each_cycle"]))
    daily = (c["requirements"]["eva_extra_msv_per_year"]+grid["power"][PLANTS[plant]]["plant_msv_per_year"])/365
    return occupied*(on+daily)+off*(base-on)+(1+len(away))*grid["route"][route]["round_trip_msv"]


def blockers(c, state, tour, dose, supply, refill):
    key = "short" if tour == "short" else "long"
    req = c["requirements"]
    reasons = set(state["blockers"][key])-{"tour_dose", "relief_capacity"}
    if (state["lifecycle_ready_month"] or math.inf) > req["opening_month"]:
        reasons.add("late")
    if tour in ("resident", "six"):
        reasons.add("extended_review_missing")
    elif dose > req[key+"_budget_msv"]:
        reasons.add("study_allocation")
    if calendar(tour)[1]:
        reasons.add("calendar")
    if TOURS[tour] and math.ceil(24*365/(TOURS[tour]*180)) > c["grid"]["logistics"][supply]["annual_relief_seats"]:
        reasons.add("annual_core")
    if refill > 5000:
        reasons.add("gross_supply")
    return reasons


def sweep(c, design):
    fuel = drives()
    count = Counter()
    grid = c["grid"]
    for yard, plant, arch, stress, supply, route, ev in itertools.product(
            YARDS, PLANTS, c["designs"], grid["stress"], grid["logistics"], grid["route"], grid["evidence"]):
        state = station(c, design, yard, plant, arch, stress, supply, route, ev)
        for tour, period in TOURS.items():
            dose = exposure(c, state, arch, plant, stress, (period or 12)*180, (), route, ev)
            for drive, (_, refill, _) in fuel.items():
                reasons = blockers(c, state, tour, dose, supply, refill)
                count["total"] += 1
                if tour == "short" and reasons == {"calendar"} and not any(split_short()):
                    count["short_rephased"] += 1
                if not reasons:
                    count["conditional"] += 1
                    count[yard, plant, drive, tour] += 1
    return count


if __name__ == "__main__":
    c, design = control(os.environ["ORION_SHIELD_ARCHIVE"])
    print(drives())
    limits, _ = W["D"]["service"]()
    trip = dict(W["exchange"](limits)["events"])
    leave = ((180, int(trip["return_Orion"]-trip["released"])),)
    for arch in c["designs"]:
        state = station(c, design, "fusion", "fission", arch)
        print(arch, state["lifecycle_ready_month"],
              [round(exposure(c, state, arch, "fission", "normal", days, absent), 2)
               for days, absent in ((730, ()), (720, ()), (720, leave), (900, ()), (2160, ()), (2160, leave))])
    for tour in TOURS:
        print(tour, calendar(tour), calendar(tour, (3,)))
    print("split short", split_short(15), split_short(), split_short(14, (2,)))
    print(sweep(c, design))
