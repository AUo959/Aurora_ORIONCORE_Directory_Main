"""P5. Scoped, deterministic department policies. No dispatch or canon writes."""
import argparse
import hashlib
import json
import math
import random
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "catalog/ORION__EVIDENCE__INSTITUTIONAL_REVIEW__v1.0__2026-12-12.json"
TOOLS = ROOT / "tools"
ROLES = ("engineering", "flight", "logistics", "personnel", "science_command")
ROUTES = dict(engineering=["logistics"], flight=["personnel"], logistics=["engineering"],
              personnel=["flight"], science_command=["engineering", "flight", "logistics", "personnel"])


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def initial(role, x):
    """One role receives only its own inputs. Preferences are declared study criteria."""
    if role == "engineering":
        missing = x["target"]-x["prior"]
        # This is an upper bound on arrival mass, before any losses.
        limits = {k: max(0, missing-n*x["lot"]) for k, n in x["arrivals"].items()}
        return dict(min_other_t=limits, local_peak_l=x["working_peak"],
                    test_first="prepositioned_bulk" if max(limits.values()) else "direct_delivery",
                    unknown="upstream yard throughput and original installed mass")
    if role == "flight":
        caps = {}
        for route, table in x["seat_screens"].items():
            caps[route] = {mode: max([0]+[int(n) for n, modes in table.items()
                                         if modes.get(mode, {}).get("within_two_day_slot")])
                           for mode in ("pioneer", "lace", "parallel")}
        return dict(local_caps=caps, confirmed=x["confirmed"],
                    test_first="one_shuttle_near_carrier" if caps["1000"]["pioneer"] >= x["planned"]
                    else "direct_docking_study", unknown="port compatibility and simultaneous duty coverage")
    if role == "logistics":
        water = x["reserve"]+x["working_peak"]
        return dict(protected_gap_day=x["gap"], peak_total_l=water,
                    additional_over_snapshot_l=max(0, water-x["snapshot"]),
                    test_first="local_buffer" if water > x["snapshot"] else "scheduled_delivery",
                    unknown="tank segregation, expiry and lost-flight supply")
    if role == "personnel":
        reserve = x["leave"]+x["protected"]
        limit = x["peak95"]+reserve
        return dict(peak95=x["peak95"], leave=x["leave"], protected=x["protected"],
                    direct_places=limit, shared_places=limit+x["neighbor"],
                    test_first="guaranteed_return_allocation", unknown="actual tour dates and leave agreements")
    if role == "science_command":
        return dict(purpose=x["purpose"], partner=x["peer"], research=x["heliotrope"],
                    industrial=x["supplier"], passenger_edges=x["documented_passenger_edges"],
                    test_first="institutional_network" if not x["documented_passenger_edges"] else "route_review",
                    unknown="identity, staffing and position of remaining nodes")
    raise ValueError(role)


def review(role, own, inbox):
    if set(inbox) != set(ROUTES[role]):
        raise ValueError("incomplete review")
    if role == "flight":
        needed = inbox["personnel"]["peak95"] + inbox["personnel"]["leave"]
        return dict(required_local=needed, modes_meeting_peak={
            r: [m for m, seats in caps.items() if seats >= needed] for r, caps in own["local_caps"].items()})
    if role == "personnel":
        return dict(max_routine_by_link={r: max(0, max(caps.values())-own["leave"])
                                         for r, caps in inbox["flight"]["local_caps"].items()},
                    protect_leave=True)
    if role == "engineering":
        return dict(tank_survey_l=inbox["logistics"]["peak_total_l"],
                    do_not_assume_installed=True)
    if role == "logistics":
        return dict(legacy_capacity_explains_current_service=False,
                    other_mass_at_90_days=inbox["engineering"]["min_other_t"]["90"])
    if role == "science_command":
        reasons = [r["unknown"] for r in inbox.values() if r.get("unknown")]
        if not own["passenger_edges"] or not inbox["flight"]["confirmed"]:
            reasons.append("no confirmed itinerary")
        return dict(release="withhold" if reasons else "refer_for_review", reasons=reasons,
                    channel_evidence_establishes_passenger_service=False)
    raise ValueError(role)


def worker(packet):
    if packet["phase"] == 1:
        if set(packet) != {"role", "phase", "inputs"}:
            raise ValueError("unexpected first-round message")
        return initial(packet["role"], packet["inputs"])
    if packet["phase"] != 2:
        raise ValueError("invalid phase")
    return review(packet["role"], packet["own"], packet["inbox"])


def invoke(packet):
    result = subprocess.run([sys.executable, "-I", str(Path(__file__).resolve()), "--worker"],
                            input=json.dumps(packet), text=True, capture_output=True, timeout=30, check=True)
    return json.loads(result.stdout)


def deliberate(inputs, order=ROLES):
    if len(order) != len(ROLES) or set(order) != set(ROLES):
        raise ValueError("require all departments")
    messages = runpy.run_path(str(TOOLS / "l1_pat_deliberation.py"))["actor_messages"]
    first = {r: invoke(dict(phase=1, role=r, inputs=inputs[r])) for r in order}
    seal = digest(first)
    second = {}
    for r in order:
        delivered = messages([dict(sender=s, finding=first[s], deliver_at=2) for s in ROUTES[r]])
        inbox = {m["sender"]: m["finding"] for m in delivered}
        second[r] = invoke(dict(phase=2, role=r, own=first[r], inbox=inbox))
    return dict(scoped_inputs=inputs, first=first, first_sha256=seal, delivered=ROUTES, second=second)


def recovery(due, usable, local, leave, partner, missed=2):
    """Keep each pair on the books. Honor current partner quota, then local FIFO,
    then old partner requests. Local priority never consumes protected capacity.
    """
    other = pending = 0
    records = []
    for i, requests in enumerate(due):
        pending += requests + leave
        other += partner
        seats = 0 if i == missed else usable
        reserved = min(partner, seats)
        moved = min(pending, local, seats-reserved)
        pending -= moved
        other -= min(other, seats-moved)
        records.append([pending, other])
    return records


def compare(b, findings, peaks, due):
    """Couple P4B rotation queue to local capacity, reserving leave before ticketing."""
    p = findings["personnel"]
    cases = {}
    for km, modes in findings["flight"]["local_caps"].items():
        for mode, capacity in modes.items():
            seats = min(p["direct_places"]-p["protected"], capacity)
            if seats < p["leave"]:
                continue
            routine = seats-p["leave"]
            loss = b["schedule"](due, seats, leave=p["leave"], cancel=(2,))
            cases[km+"_"+mode] = dict(rotation_limit=routine,
                on_time_fraction=sum(x <= routine for x in peaks)/len(peaks),
                after_cancel=[w["overdue"] for w in loss["log"]],
                missed_leave_pairs=loss["log"][2]["missed_other_pairs"],
                all_pending_local_partner=recovery(due, p["shared_places"]-p["protected"],
                                                   capacity, p["leave"], p["shared_places"]-p["direct_places"]))
    return cases


def run(canon, cloud, seed=42, draws=10000):
    if draws <= 0:
        raise ValueError("draws")
    b = runpy.run_path(str(TOOLS / "ORION__ANALYSIS__RESIDENTIAL_CONTINUITY__v1.0__2026-12-12.py"))
    p3 = runpy.run_path(str(TOOLS / "ORION__ANALYSIS__INDUSTRIAL_HISTORY__v1.0__2026-12-12.py"))
    p1, p4 = b["P1"], b["P4"]
    roots = {"CanonRec": canon, "aurora-cloudbank-symbolic": cloud, "Aurora_ORIONCORE_Directory_Main": ROOT}
    v, fleet = b["reconcile"](canon, cloud)
    register = json.loads(REG.read_text())
    if register["pins"] != v["pins"]:
        raise ValueError("revision drift")
    records = p1["verify"](register, roots)
    r = {k: row["value"] for k, row in records.items()}
    prior = p1["verify"](json.loads(p1["REGISTER"].read_text()), roots)
    industry = p3["experiment"](canon, cloud)
    water = p4["watch"](v, protected=True)["accounts"]["water_l"]
    peak = p4["watch"](v)["peak_working_water_l"]
    rng = random.Random(seed)
    peaks = sorted(max(b["demand"](24, 24, offsets=rng)) for _ in range(draws))
    due = b["demand"](24, 24)
    leave = 4
    views = dict(
        engineering=dict(prior=0, target=prior["structure"]["value"], working_peak=peak,
                         lot=prior["alpha"]["value"]["capacity_t"],
                         arrivals={str(d): int(p3["campaign"](100, 1, d, 45, industry["days"], 7))
                                   for d in (45, 90, 180)}),
        flight=dict(planned=max(due)+leave, confirmed=sum(x["confirmed_earth_service_places"]
                    for x in fleet["assets"].values()), seat_screens={
                        str(km): {str(n): b["interchange"](v, km, n) for n in range(1, 26)}
                        for km in (1000, 10000)}),
        logistics=dict(reserve=v["ration"]["reserve"], working_peak=peak,
                       snapshot=v["stores"]["water_l"][1], gap=water["first_gap"]),
        personnel=dict(peak95=peaks[math.ceil(.95*draws)-1], leave=leave, protected=2, neighbor=4),
        science_command={**{k: r[k] for k in ("purpose", "peer", "heliotrope", "supplier")},
                         "documented_passenger_edges": []})
    rounds = deliberate(views)
    comparison = compare(b, rounds["first"], peaks, due)
    # Alternate constraint: at most one round trip per shuttle in each direction.
    single = v["pioneer"]["mass"]["max_passengers"] + v["lace"]["mass"]["max_passengers"]
    personnel = rounds["first"]["personnel"]
    limited = recovery(due, personnel["shared_places"]-personnel["protected"], single, leave, 4)
    # Charge all exchange guests for seven days, versus P4's four guests for three.
    local_peak = personnel["peak95"] + leave
    extra_days = local_peak*7 - 4*3
    incremental = dict(peak_occupancy=v["counts"][0]+local_peak, extra_person_days=extra_days,
                       food_solids_kg=extra_days*p4["FOOD"],
                       water_makeup_l=extra_days*(v["ration"]["drink"]+v["ration"]["hygiene"])*(1-v["loop"]))
    # Output commitments over large reproducible inputs instead of copying the full grid.
    rounds["scoped_inputs"] = {role: digest(view) for role, view in views.items()}
    return dict(single_sortie_limit=limited, peak_delta_from_p4=incremental, pins=v["pins"], seed=seed, draws=draws, evidence_digest=digest(register),
                role_anchors={role: [row["value"] for row in records.values() if row["family"] == role]
                              for role in ROLES}, rounds=rounds, joint_screen=comparison,
                site=industry["site"], canon_change=False, passenger_service_verified=False)


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        print(json.dumps(worker(json.load(sys.stdin)), allow_nan=False))
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("canon", type=Path)
        parser.add_argument("cloud", type=Path)
        parser.add_argument("--seed", type=int, default=42)
        print(json.dumps(run(**vars(parser.parse_args())), indent=2, sort_keys=True, allow_nan=False))
