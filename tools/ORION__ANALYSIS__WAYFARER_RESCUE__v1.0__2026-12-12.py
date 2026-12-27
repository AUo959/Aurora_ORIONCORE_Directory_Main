"""Conditional escort recovery screen. Units km, seconds and tonnes unless noted."""
import json
import math
import os
import runpy
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

W = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__PASSENGER_SERVICE__v1.0__2026-12-12.py")))
D = W["D"]
A = D["A"]
E, M, S, R, AU, N, NS = (A[k] for k in ("E", "M", "S", "R", "AU", "n", "w"))
PARK = A["p"]["PARK"]
L1 = A["radius"]("EM-L1")
MAJOR = (PARK+L1)/2
ECC = 1-PARK/MAJOR
SCALE = math.sqrt(MAJOR**3/E)
LEG = np.pi*SCALE
norm = A["norm"]


def reference(t):
    """Phase 6D ellipse. t=0 at lunar end, positive on return."""
    mean = np.pi+t/SCALE
    u = np.full_like(mean, np.pi, dtype=float)
    for _ in range(18):
        u -= (u-ECC*np.sin(u)-mean)/(1-ECC*np.cos(u))
    k = math.sqrt(1-ECC**2)
    z = np.zeros_like(u)
    pos = MAJOR*np.stack((np.cos(u)-ECC, k*np.sin(u), z), axis=-1)
    vel = MAJOR*np.stack((-np.sin(u), k*np.cos(u), z), axis=-1)
    return pos, vel/np.expand_dims(SCALE*(1-ECC*np.cos(u)), -1)


def gravity(r, t, phase):
    acc = -E*r/np.expand_dims(norm(r)**3, -1)
    for gm, distance, angle in ((M, R, np.pi+N*t), (S, AU, phase+NS*t)):
        body = distance*np.stack((np.cos(angle), np.sin(angle), np.zeros_like(angle)), axis=-1)
        delta = body-r
        acc += gm*(delta/np.expand_dims(norm(delta)**3, -1)-body/distance**3)
    return acc


def bridge(t, initial, final, phase):
    """Cubic offset relative to ellipse with position and velocity fixed at both ends."""
    span = t[-1]-t[0]
    u = ((t-t[0])/span)[:, None]
    r, _ = reference(t)
    x, v = initial
    y, w = final
    b = 3*(y-x)-span*(2*v+w)
    c = 2*(x-y)+span*(v+w)
    path = r+x+span*v*u+b*u**2+c*u**3
    acc = -E*r/norm(r)[:, None]**3+(2*b+6*c*u)/span**2
    thrust = norm(acc-gravity(path, t, phase))
    return np.trapezoid(thrust, t), max(thrust)*1000


def rescue(back, elapsed, phase=0, steps=512, transfer=6, budget=4.3):
    if not 0 <= elapsed <= LEG/3600 or transfer <= 0:
        raise ValueError("outside leg")
    start = 0 if back else -LEG
    fault = start+elapsed*3600
    end = start+LEG
    join = fault+3600
    release = join+transfer*3600
    resume = release+4*3600
    if resume > end:
        return dict(status="terminal gap")
    def drift(t, state):
        return np.r_[state[3:], gravity(state[:3], t, phase)]
    solution = solve_ivp(drift, (fault, release), np.concatenate(reference(fault)),
                         t_eval=[join, release], rtol=1e-10, atol=1e-10)
    if not solution.success:
        raise ArithmeticError(solution.message)
    def offset(i):
        r, v = reference(solution.t[i])
        return solution.y[:3, i]-r, solution.y[3:, i]-v
    zero = np.zeros(3)
    formation = (np.array([0., 0., 10.]), zero)
    total = D["arc"](back)["low"]+D["arc"](back)["high"]
    peak = 0
    for left, right, first, last in ((start, fault, formation, formation),
                                     (fault, join, formation, offset(0)),
                                     (release, resume, offset(1), (zero, zero)),
                                     (resume, end, (zero, zero), (zero, zero))):
        if right <= left:
            continue
        cost, accel = bridge(np.linspace(left, right, steps+1), first, last, phase)
        total += cost
        peak = max(peak, accel)
    return dict(status="within budget" if total <= budget else "over budget",
                dv=float(total), peak_ms2=float(peak), drift_km=float(norm(offset(1)[0])))


def engineering():
    D["service"]()  # verify the fleet receipt and design hashes
    file = Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")) / "simulation/fleet/ORS-04_PIONEER.json"
    spec = json.loads(file.read_text())["specifications"]["propulsion"]
    jet_mw = spec["thrust_kN"]*spec["specific_impulse_s"]*9.80665/2000
    return dict(jet_mw=jet_mw, exhaust_ms=spec["specific_impulse_s"]*9.80665,
                full_t=W["sizing"](retained=165)["refueled_t"])


def area(load_kw, temperature=300, absorbed=80):
    flux = .9*5.670374419e-8*temperature**4-absorbed
    if flux <= 0:
        raise ValueError("no net rejection")
    return 1000*load_kw/flux


def fleet(extra_days=0, outage=0, hulls=2):
    # Each service slot requires two distinct flight-ready hulls, one rescue-qualified.
    free = [0]*(hulls-outage)
    missed = []
    for day in (0, 42, 180, 222, 360, 402):
        ready = sorted(i for i, until in enumerate(free) if until <= day)
        if len(ready) < 2:
            missed.append(day)
        else:
            for i in ready[:2]:
                free[i] = day+12+14+extra_days
    return missed


def attached(remaining, locked=True, braking=True, separation=True, places=30):
    """Pre-connected pressure passage. Only a time and capacity check."""
    if remaining < 0:
        raise ValueError("negative time")
    return bool(locked and braking and separation and places >= 30 and remaining >= 6)


def battery(load, hours=168, usable=.8):
    return load*hours/usable


def coupled(back, crossfeed, leg_dv=4.3, isp=450):
    """Both craft remain attached. Failed carrier retains all its residual fuel."""
    arc = D["arc"](back)
    burn = arc["low" if back else "high"]
    exhaust = isp*9.80665/1000
    ratio = math.exp((leg_dv-arc["maximum"]+burn)/exhaust)
    start = 315*ratio
    finish = 315 if crossfeed else 165+150*ratio
    possible = exhaust*math.log(start/finish)
    return dict(required=burn, available=possible, fits=possible >= burn)


if __name__ == "__main__":
    print(engineering(), [area(x) for x in (6.5, 8.5, 100)])
    for back in (False, True):
        for hour in (0, 6, 24, 48, 72, 82, 86, 92):
            rows = [rescue(back, hour, i*np.pi/6) for i in range(12)]
            print(back, hour, sum(r["status"] == "within budget" for r in rows),
                  *[round(max(r.get(k, float("nan")) for r in rows), 5) for k in ("dv", "peak_ms2", "drift_km")])
    for hulls in (2, 3, 4):
        print(hulls, fleet(hulls=hulls, outage=1), fleet(hulls=hulls, extra_days=20))
    for back in (False, True):
        for hour in (86, 92):
            rows = [rescue(back, hour, i*np.pi/6, transfer=2) for i in range(12)]
            print("faster", back, hour, max(r.get("dv", float("nan")) for r in rows),
                  attached(LEG/3600-hour))
    for retained in (150, 165):
        print("four circuits", retained, 8*W["sizing"](retained=retained)["propellant_t"])
    for back in (False, True):
        for feed in (False, True):
            print("coupled", back, feed, coupled(back, feed))
