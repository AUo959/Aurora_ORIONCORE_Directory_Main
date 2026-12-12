"""P6D. Offline synthetic relief histories and controlled lunar transfer screen."""
import os
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C = runpy.run_path(str(HERE / "ORION__ANALYSIS__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.py"))
P = C["P"]
A = runpy.run_path(str(HERE / "ORION__ANALYSIS__ORBITAL_SERVICE_WINDOWS__v1.0__2026-12-12.py"))


def arc(back=False, steps=4096):
    """Independent prograde half ellipses between parking and Earth–Moon L1."""
    E, R, M, S, AU, n, w = (A[k] for k in ("E", "R", "M", "S", "AU", "n", "w"))
    r0, r1 = A["p"]["PARK"], A["radius"]("EM-L1")
    a = (r0+r1)/2
    e = 1-r0/a
    u = np.linspace(np.pi if back else 0, 2*np.pi if back else np.pi, steps+1)
    scale = np.sqrt(a**3/E)
    t = scale*(u-e*np.sin(u)-np.pi)
    dt = scale*(1-e*np.cos(u))
    r = a*np.stack((np.cos(u)-e, np.sqrt(1-e*e)*np.sin(u)), axis=-1)
    speed = lambda x: np.sqrt(E*(2/x-1/a))
    low = speed(r0)-np.sqrt(E/r0)
    high = abs(n*r1-speed(r1))
    costs = []
    for phase in np.arange(12)*np.pi/6:
        acc = np.zeros_like(r)
        for gm, distance, angle in ((M, R, np.pi+n*t), (S, AU, phase+w*t)):
            body = distance*A["unit"](angle)
            delta = body-r
            acc += gm*(delta/A["norm"](delta)[:, None]**3-body/distance**3)
        costs.append(low+high+np.trapezoid(A["norm"](acc)*dt, u))
    return dict(hours=float(np.ptp(t)/3600), low=float(low), high=float(high),
                minimum=float(min(costs)), maximum=float(max(costs)))


def service():
    v, fleet = P["reconcile"](Path(os.getenv("CANONREC", "../canon")),
                              Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")))
    limits = {"direct": None, "pioneer": 0, "parallel": 0}
    for count in range(1, 25):
        links = P["interchange"](v, 10000, count)
        for mode in ("pioneer", "parallel"):
            if links.get(mode, {}).get("within_two_day_slot"):
                limits[mode] = count
    return limits, fleet["assets"]


def simulate(route, limits, seats=20, neighbors=6, windows=12, cancel=(),
             missed=(), recovery=True, backup=True, protected=2, leave=2, extra=None,
             medical=(), alternate_places=24, shelter_places=24):
    """A post retains its incumbent until a paired handover. Times in study days."""
    if min(seats, neighbors, protected, leave, alternate_places, shelter_places) < 0 or route not in limits:
        raise ValueError("invalid service")
    cap = max(0, seats-neighbors-protected-leave)
    extra = extra or {}
    if any(x < 0 for x in extra.values()):
        raise ValueError("invalid supplemental places")
    if limits[route] is not None:
        cap = min(cap, limits[route])
    if not recovery:
        cap = 0
    hub = route != "direct"
    posts = {i: (f"initial-{i}", 12 if i < 24 else 4,
                 i % 12 if i < 24 else (i-24) % 4) for i in range(48)}
    history, logs, bookings = {}, [], {}
    for slot in range(windows):
        day = 180*slot
        due = sorted((d, i) for i, (_, _, d) in posts.items() if d <= slot)
        # A supplement is an independent end-to-end service with its own feeder.
        offered = cap+extra.get(slot, 0) if recovery and slot not in cancel else 0
        load = min(offered, len(due), shelter_places)
        if any(v[-1][0] == "connection_missed" for v in history.values()):
            load = 0
        for index, (d, i) in enumerate(due[:load]):
            old, period, _ = posts[i]
            new = f"w{slot}-post{i}"
            bookings[new] = slot+period
            outbound = [("ground", day), ("parking", day+.5)]
            if hub:
                outbound.append(("terminal", day+1))
            depart = day+(1 if hub else .5)
            arrive = depart+4
            outbound.append(("rendezvous" if hub else "Orion", arrive))
            if hub:
                arrive += 2
                outbound.append(("Orion", arrive))
            handover = arrive+3
            history[new] = outbound+[("on_post", handover)]
            posts[i] = (new, period, slot+period)
            inbound = history.setdefault(old, [])
            inbound.append(("released", handover))
            if hub:
                handover += 2
                inbound.append(("rendezvous", handover))
            orbit = handover+4
            inbound.append(("terminal" if hub else "parking", orbit))
            if slot in missed:
                inbound.append(("connection_missed", orbit))
                if not backup or index >= alternate_places:
                    continue
                orbit += 2
                inbound.append(("alternate", orbit))
            inbound.extend([("descent", orbit+(.5 if hub else 0)),
                            ("recovered", orbit+(1 if hub else .5))])
        logs.append(dict(slot=slot, due=len(due), boarded=load, waiting=len(due)-load,
                         medical_pair_held=slot in medical and protected >= 2 and
                         slot not in cancel and recovery and slot not in missed))
    return dict(log=logs, history=history, posts=posts, planned_return=bookings,
                held=sum(v[-1][0] == "connection_missed" for v in history.values()),
                recovered=sum(v[-1][0] == "recovered" for v in history.values()))


def standby(limits, neighbors=6):
    # First locate all relief peaks under unconstrained catch-up, then replay
    # with exactly the spare capacity required to preserve those dates.
    cap = min(limits["parallel"], 20-neighbors-4)
    run = simulate("parallel", limits, windows=24, neighbors=neighbors,
                   cancel=(3,), extra=dict.fromkeys(range(24), 24))
    return {x["slot"]: x["due"]-cap for x in run["log"]
            if x["slot"] != 3 and x["due"] > cap}


if __name__ == "__main__":
    limits, assets = service()
    print(limits, len(assets), arc(), arc(True))
    for mode in limits:
        for seats in (16, 18, 20, 24):
            r = simulate(mode, limits, seats=seats, cancel=(3,))
            print(mode, seats, [x["waiting"] for x in r["log"]], r["recovered"])
    for mode in ("direct", "parallel"):
        print(mode, simulate(mode, limits, missed=(4,))["history"]["w0-post24"])
    for n in (0, 2, 4, 6):
        r = simulate("parallel", limits, cancel=(3,), extra={4: n})
        print("independent supplement", n, [x["waiting"] for x in r["log"]])
    for neighbors in (5, 6, 8):
        r = simulate("parallel", limits, windows=24, neighbors=neighbors, cancel=(3,),
                     extra={4: 6})
        print(neighbors, [(x["slot"], x["due"]) for x in r["log"] if x["due"] > 8])
    for neighbors in (5, 6, 8):
        print("standby", neighbors, standby(limits, neighbors))
