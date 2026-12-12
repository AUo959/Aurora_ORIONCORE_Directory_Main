"""Offline P2. Circular reference sites and controlled Earth-centred cargo arcs."""
import argparse
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

P1 = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.py")))
EARTH, MOON, SUN = 398600.435507, 4902.800118, 132712440041.279
AU, LUNAR, DAY, PARK = 149597870.7, 384400., 86400., 6678.
NM = math.sqrt((EARTH + MOON) / LUNAR**3)
NS = math.sqrt((EARTH + SUN) / AU**3)
PI = math.pi


def site(name):
    """Planar CR3BP equilibria. Return Earth range, angular speed and instability time."""
    if name not in ("EM-L4", "EM-L5", "EM-L2", "SE-L1", "SE-L2"):
        raise ValueError(name)
    if name.endswith(("L4", "L5")):
        return LUNAR, NM, None
    lunar = name.startswith("EM")
    a, b, scale, rate = (EARTH, MOON, LUNAR, NM) if lunar else (SUN, EARTH, AU, NS)
    mu = b / (a + b)

    def balance(x):
        return x - mu - (1 - mu) * x / abs(x)**3 - mu * (x - 1) / abs(x - 1)**3

    x = brentq(balance, *(.5, .999999) if name == "SE-L1" else (1.000001, 1.5))
    c = (1 - mu) / abs(x)**3 + mu / abs(x - 1)**3
    growth = math.sqrt((c - 2 + math.sqrt(9*c*c - 8*c)) / 2)
    return scale * (x if lunar else abs(x - 1)), rate, 1 / (growth * rate * DAY)


def ellipse(radius, days, fewer=0):
    """Solve for inbound arrival after the selected revolution count."""
    duration = days * DAY
    amin = (radius + PARK) / 2
    turns = math.floor(duration / (2*PI*math.sqrt(amin**3/EARTH)) - .5) - fewer
    if turns < 0:
        raise ValueError("outside inbound family")

    def arc(a):
        e = 1 - PARK/a
        end = 2*PI*(turns + 1) - math.acos(np.clip((1 - radius/a)/e, -1., 1.))
        return e, end, (end - e*math.sin(end))*math.sqrt(a**3/EARTH)

    a = brentq(lambda x: arc(x)[2] - duration, amin, 4*amin)
    e, end, _ = arc(a)
    return a, e, end, turns


def polar(angle):
    return np.stack((np.cos(angle), np.sin(angle)), axis=-1)


def transfer(name, days, steps=8192, fewer=0):
    """Cancel differential solar/lunar gravity by continuous feed-forward thrust."""
    radius, rate, _ = site(name)
    a, e, end, turns = ellipse(radius, days, fewer)
    u = np.linspace(0, end, steps + 1)
    dt_du = (1 - e*np.cos(u))*math.sqrt(a**3/EARTH)
    t = (u - e*np.sin(u))*math.sqrt(a**3/EARTH) - days*DAY
    r = a*np.stack((np.cos(u)-e, math.sqrt(1-e*e)*np.sin(u)), axis=-1)
    angle = math.atan2(*r[-1, ::-1])
    injection = math.sqrt(EARTH*(2/PARK - 1/a)) - math.sqrt(EARTH/PARK)
    arrival_v = a*np.array([-math.sin(end), math.sqrt(1-e*e)*math.cos(end)])/dt_du[-1]
    match = np.linalg.norm(arrival_v - rate*np.array([-r[-1, 1], r[-1, 0]]))
    samples = []
    for i in range(12):
        phase = i*PI/6
        moon = angle + {"EM-L4": -PI/3, "EM-L5": PI/3, "EM-L2": 0}.get(name, phase)
        sun = angle + {"SE-L1": 0, "SE-L2": PI}.get(name, phase)
        acceleration = np.zeros_like(r)
        for gm, distance, theta in [(SUN, AU, sun+NS*t), (MOON, LUNAR, moon+NM*t)]:
            body = distance*polar(theta)
            delta = body - r
            separation = np.linalg.norm(delta, axis=1)
            acceleration += gm*(delta/separation[:, None]**3 - body/distance**3)
        # Last body is the Moon. Conservative screening threshold, not a flight rule.
        if separation.min() < 20000:
            continue
        accel = np.linalg.norm(acceleration, axis=1)
        correction = np.trapezoid(accel*dt_du, u)
        samples.append((i, float(correction), float(accel.max()*1000)))
    result = dict(days=days, turns=turns, injection_kms=float(injection),
                  match_kms=float(match), phases_kept=len(samples))
    if samples:
        dv = [float(injection + match + x[1]) for x in samples]
        result.update(dv_range_kms=[min(dv), max(dv)], median_kms=float(np.median(dv)),
                      peak_correction_m_s2=max(x[2] for x in samples),
                      phase_correction_kms_and_peak=samples)
    if not samples and turns > 0:
        return transfer(name, days, steps, fewer+1)
    result["rejected_turn_counts"] = list(range(turns+fewer, turns, -1))
    return result


def propellant(dv, payload, isp):
    """Mass in tonnes for zero dry mass, or replace payload with total final mass."""
    return payload*math.expm1(dv*1000/(9.80665*isp))


def support(name, hours):
    """Earth-origin, OMC-corotating endpoint displacement divided by allowed time, no trajectory claim."""
    radius, _, _ = site(name)
    seconds = hours*3600
    out = {}
    for system, distance in [("EM", LUNAR), ("SE", AU)]:
        if name.startswith(system):
            angle = {"EM-L4": PI/3, "EM-L5": -PI/3, "EM-L2": 0,
                     "SE-L1": 0, "SE-L2": PI}[name]
            # W.r.t. the Earth-to-Sun direction, Sun-Earth L5 is +60 degrees.
            origin = (-PI/3 if system == "EM" else PI/3)
            speed = float(np.linalg.norm(radius*polar(angle)-distance*polar(origin))/seconds)
            out[system] = [speed, speed]
        else:
            out[system] = [abs(radius-distance)/seconds, (radius+distance)/seconds]
    return out


def experiment(canon, cloud):
    data = json.loads(P1["REGISTER"].read_text())
    roots = {"CanonRec": canon, "aurora-cloudbank-symbolic": cloud,
             "Aurora_ORIONCORE_Directory_Main": P1["ROOT"]}
    rows = P1["verify"](data, roots)
    base = P1["trial"](data, roots)
    cargo = rows["earth"]["value"]
    low, high = cargo["transit_days"]
    results = {}
    for name in base["candidates"]:
        radius, _, instability = site(name)
        arcs = [transfer(name, d) for d in (low, (low+high)/2, high)]
        for arc in arcs:
            if "median_kms" in arc:
                arc["propellant_floor_t"] = {str(isp): propellant(arc["median_kms"], cargo["typical_t"], isp)
                                             for isp in (350, 450)}
        results[name] = dict(range_km=radius, earth_deg=math.degrees(2*math.asin(6371/radius)),
                             growth_days=instability, omc_endpoint_kms=support(name, rows["support"]["value"]),
                             cargo=arcs)
        if name.startswith("EM"):
            results[name]["short_control"] = transfer(name, 8)
    # Equatorial sightline sweep only, no assertion about actual attitude.
    readout = canon / data["sources"]["tech"]["path"]
    if "2 RPM" not in readout.read_text().splitlines()[42]:
        raise ValueError("ring rate needs review")
    for name, item in results.items():
        blocked = (name == "EM-L2" and
                   1737.4 / (item["range_km"] - LUNAR) >= 6371 / item["range_km"])
        item["earth_blocked_at_equilibrium"] = blocked
        item["central_crossing_s_at_2rpm"] = None if blocked else item["earth_deg"] / 12
    sensitivity = {k: abs(v["range_km"]/299792.458-base["withheld_seconds"]) for k, v in results.items()}
    return dict(pins=base["pins"], register=base["register_sha256"], site=base["site"],
                hypothetical_sites=results, proxy_only_absolute_error_seconds=sensitivity, canon_change=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canonrec", type=Path)
    parser.add_argument("cloudbank", type=Path)
    args = parser.parse_args()
    print(json.dumps(experiment(args.canonrec, args.cloudbank), indent=2, allow_nan=False))
