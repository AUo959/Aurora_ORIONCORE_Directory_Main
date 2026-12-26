"""Phase 7A. Assemble an offline reference state. No dispatch or engine calls."""
from pathlib import Path
import hashlib
import json
import math
import numpy as np
import os
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


def load(topic):
    path, = TOOLS.glob("ORION__ANALYSIS__"+topic+"__v1.0__*.py")
    return runpy.run_path(str(path))


M = load("MAINTENANCE_ECONOMY")
E = M["E"]
RES = E["B"]["P"]
P4 = RES["P4"]
RAD = load("RADIATION_RESILIENCE")
SCALE = load("PHYSICAL_SCALE")
LIFE = runpy.run_path(str(TOOLS / "crew_life.py"))
REGS = {"PD": "docs/ORION__REGISTER__PHYSICAL_DESIGN__v1.2__2026-12-13.md", "OR": "docs/ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.2__2026-12-13.md"}
LOADS = dict(life=3.2, computing_ai=4.1, manufacturing=2.4, communications=1.9,
             maneuver=.8, labs=2.8, operations=2.8)


def registers():
    out = {}
    for prefix, path in REGS.items():
        data = (ROOT / path).read_bytes()
        ids = re.findall(r"^\| ("+prefix+r"-\d+) \|", data.decode(), re.M)
        if len(set(ids)) != len(ids) or not ids:
            raise ValueError("invalid register")
        out[prefix] = dict(path=path, sha256=hashlib.sha256(data).hexdigest(), ids=sorted(ids))
    return out


def routes(split, closed=()):
    service = "service_spine" if split else "watch_lobby"
    paths = dict(handover=["ring", "transfer", "watch_lobby", "observatory"],
                 replacement=["dock", service, "core"],
                 power=["distribution", "core"], data=["core", "observatory"],
                 cooling=["core", "heat_loop", "radiators"],
                 rest=["quarters", "commons"])
    if set(closed)-set().union(*paths.values()):
        raise ValueError("unknown closure")
    available = {k: not set(path).intersection(closed) for k, path in paths.items()}
    return dict(paths=paths, available=available,
                shared=sorted(set(paths["handover"]) & set(paths["replacement"])))


def screen(split=True, closed=(), supply=18., cooling=None, extra=0.):
    if any(not math.isfinite(x) or x < 0 for x in (supply, extra, cooling if cooling is not None else 0)):
        raise ValueError("negative budget")
    paths = routes(split, closed)
    margin = round(supply-sum(LOADS.values())-extra, 6)
    # Conservative test fixture: electrical loads dissipate locally, no plant losses counted.
    heat = round(sum(LOADS.values())+extra, 6)
    missing = [k for k, v in paths["available"].items() if not v and k in
               ("handover", "power", "data", "cooling")]
    if margin < 0:
        missing.append("supply")
    if cooling is None or cooling < heat:
        missing.append("heat_capacity")
    return dict(routes=paths, margin_MW=margin, heat_fixture_MW=heat, watch_gaps=missing,
                release=False)


def population():
    model = LIFE["load_model"]()
    shifts = {f"fixture-{s}-{i}": s for s, n in
              (("Alpha", 19), ("Bravo", 16), ("Charlie", 7), ("Delta", 6)) for i in range(n)}
    sim = LIFE["simulate"](shifts, [dict(name=k) for k in shifts], model, 0, 24)
    return [dict(hour=i, on_shift=row["on_shift"], sleeping=row["asleep"],
                 off_awake=48-row["on_shift"]-row["asleep"])
            for i, row in enumerate(sim["occupancy"].values())]


def service(b, v, relief, prior=False, seed=42):
    old = P4["watch"](v, seed=seed)
    if not 0 <= relief <= 24:
        raise ValueError("invalid overlap")
    delta = 3*(relief-P4["rotation"](v)["inbound"])
    manifest = old["manifest"].copy()
    manifest["food_kg"] += delta*P4["FOOD"]
    manifest["water_l"] += delta*(v["ration"]["drink"]+v["ration"]["hygiene"])*(1-v["loop"])
    updated = dict(b, routine=sum(manifest.values())/1000)
    gross = M["renewals"](seed, windows=1)
    if prior:
        gross = np.vstack((M["renewals"](10000+seed, windows=1), gross))
    row = M["ledger"](updated, gross)[-1]
    people_days = 48*180+relief*3
    return dict(relief=relief, peak=48+relief, person_days=people_days,
                oxygen_throughput_kg=round(people_days*P4["OXYGEN"], 3),
                routine={k: round(x, 4) for k, x in manifest.items()}, prior_returns=prior, recovered_opening_t=round(row["opening"], 4),
                required_t=round(row["earth"], 4), short_t=round(row["gap"], 4),
                high_demand_t=round(updated["routine"]+b["fleet"]+.005*b["mass"]/2, 4))


def reference_window(b, v, fleet, seats, prior, split=True, blocked=False):
    """One planning boundary, with a service movement at Alpha turnover."""
    due = RES["demand"](24, 24, windows=1)[0]
    booking = RES["schedule"]([due], seats)["log"][0]
    flow = service(b, v, booking["rotations"], prior)
    path = routes(split)["paths"]["replacement"]
    check = screen(split, [path[1]] if blocked else [])
    window = population()[6]
    return dict(seats=seats, booked_fixture=booking["rotations"], overdue=booking["overdue"],
                stock=flow, layout="split" if split else "shared",
                closed=path[1] if blocked else None, hour=window["hour"],
                scheduled_on_shift=window["on_shift"], sleeping=window["sleeping"],
                handover_path=check["routes"]["available"]["handover"],
                equipment_path=check["routes"]["available"]["replacement"],
                has_verified_passage=any(x["confirmed_earth_service_places"] for x in fleet.values()),
                blockers=check["watch_gaps"], authorized=False)


def build():
    b = E["basis"]()
    canon = Path(os.environ.get("CANONREC", "../canon"))
    v, fleet = RES["reconcile"](canon, Path(os.environ.get("CLOUDBANK", "../aurora-cloudbank-symbolic")))
    ref = (canon/"canon/L1/station/reference_sources/orion_station_full_technical_readout.md").read_text()
    values = [float(x) for x in re.findall(r": ([0-9.]+) MW", ref.split("Distribution**:")[1].split("###")[0])]
    if values != list(LOADS.values()):
        raise ValueError("power reference changed")
    scenario = json.loads((ROOT/"catalog/powered_watch_scenario.json").read_text())
    ops = scenario["engine_ops"]
    due = RES["demand"](24, 24, windows=1)[0]
    if due != 8:
        raise ValueError("revisit relief assumptions")
    primary = screen()
    rescue = load("WAYFARER_RESCUE")
    heat = primary["heat_fixture_MW"]*1000
    areas = {str(k): round(rescue["area"](heat, k)) for k in (300, 350, 400)}
    routine = population()
    trials = [reference_window(b, v, fleet["assets"], seats, prior, split, blocked)
              for seats in (0, due) for prior in (False, True) for split in (False, True)
              for blocked in (False, True)]
    return dict(phase="7A", posture="offline_design", registers=registers(), evidence=b,
                sites_km={s: round(P4["P2"]["site"](s)[0]) for s in
                          ("EM-L4", "EM-L5", "EM-L2", "SE-L1", "SE-L2")}, selected_site=None,
                geometry=dict(layout="split", radius_m=round(SCALE["radius"](.3, 2), 3),
                              rpm=2, floor_g=.3, habitable_m3=18500,
                              reported_sphere_m3=round(4*math.pi*60**3/3), chamber_envelope=None),
                operations=dict(electric_MW=LOADS, nominal=primary, emitting_area_m2_by_K=areas,
                                extra_load=screen(extra=1),
                                shared_closure=screen(False, ["watch_lobby"]),
                                split_closure=screen(True, ["service_spine"]),
                                power_loss=screen(supply=16.2), cooling_loss=screen(closed=["heat_loop"]),
                                engine=dict(ticks=scenario["ticks"], base=ops["base_turns_per_hour"],
                                            ceiling=ops["max_turns_per_hour"], service_tags=ops["service_tags"],
                                            measured_engine_MW=None, turns_executed=0)),
                life=dict(aggregate_fixture=routine, core_posts=24, rotating_posts=24,
                          census=None, occupancy_authorized=False),
                fleet=fleet["assets"], relief=dict(due_each_way=due,
                          verified=RES["schedule"]([due], 0), candidate=RES["schedule"]([due], 8)),
                service_windows=trials, launch_clearance=False,
                transfer_s_per_rev=30, ring_floor_speed_m_s=round(SCALE["radius"](.3, 2)*math.pi/15, 3),
                radiation=dict(panel_fixture=RAD["H"]["gates"](True, True, 30, True),
                               installed_protection=None, measured_dose=None),
                unresolved=["crew qualifications", "cooling capacity", "power attribution",
                            "shielding and dose", "actual stock", "booked return", "clock conversion",
                            "chamber dimensions", "site"], live_writes=False)


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, allow_nan=False))
