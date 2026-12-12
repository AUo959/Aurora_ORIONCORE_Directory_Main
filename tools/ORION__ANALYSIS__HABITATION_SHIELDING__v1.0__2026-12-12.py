"""6D-7. Geometry and continuity sensitivities. No dose conversion or occupancy grant."""
import copy
import math
import os
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

I = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.py")))
POINTS = {"sleep": (0., 0., 0.), "work": (2.5, 0., 0.), "passage": (0., 0., 3.5)}


def volume(radius, length, depth):
    return math.pi*((radius+depth)**2*(length+2*depth)-radius**2*length)


def rays(n):
    # Equal-solid-angle Fibonacci sampling. No source spectrum is implied.
    i = np.arange(n)+.5
    z = 1-2*i/n
    a = i*math.pi*(3-math.sqrt(5))
    s = np.sqrt(1-z*z)
    return np.column_stack((s*np.cos(a), s*np.sin(a), z))


def exit_distance(p, u, radius, half):
    dot = u[:, :2]@p[:2]
    q = (u[:, :2]**2).sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        side = np.where(q > 0, (np.sqrt(dot**2+q*(radius**2-p[:2]@p[:2]))-dot)/q, np.inf)
        cap = np.where(u[:, 2] != 0, (half-np.sign(u[:, 2])*p[2])/abs(u[:, 2]), np.inf)
    return np.minimum(side, cap)


def columns(point, directions, radius, length, depth, gap="closed", port=.6):
    """Exact straight lengths in a unit-density liner, returned in g/cm²."""
    p, u = np.asarray(point), np.asarray(directions)
    h = length/2
    if depth <= 0 or np.linalg.norm(p[:2]) >= radius or abs(p[2]) >= h:
        raise ValueError("invalid depth or occupied point")
    inside = exit_distance(p, u, radius, h)
    outside = exit_distance(p, u, radius+depth, h+depth)
    path = outside-inside
    if gap == "hatch":
        # Subtract the intersection with a coaxial circular bore in the +z end.
        q = np.sum(u[:, :2]**2, axis=1)
        dot = u[:, :2]@p[:2]
        disc = dot**2-q*(p[:2]@p[:2]-port**2)
        root = np.sqrt(np.maximum(0, disc))
        with np.errstate(divide="ignore", invalid="ignore"):
            lo = np.where(q > 0, (-dot-root)/q, -np.inf)
            hi = np.where(q > 0, (-dot+root)/q, np.inf)
            start = np.maximum(lo, (h-p[2])/u[:, 2])
            stop = np.minimum(hi, outside)
        valid = (u[:, 2] > 0) & (disc >= 0) & ((q > 0) | (p[:2]@p[:2] <= port**2))
        path -= np.where(valid, np.maximum(0, stop-start), 0)
    elif gap in ("sector", "half"):
        # Missing 30-degree cassette on the barrel, bounded by two radial planes.
        inner = radius+(depth/2 if gap == "half" else 0)
        lo = exit_distance(p, u, inner, h)
        hi = exit_distance(p, u, radius+depth, h)
        for sign in (-1, 1):
            normal = np.array([math.tan(math.pi/12), sign, 0.])
            rate = u@normal
            initial = p@normal
            with np.errstate(divide="ignore", invalid="ignore"):
                crossing = -initial/rate
            lo = np.where(rate > 0, np.maximum(lo, crossing), lo)
            hi = np.where(rate < 0, np.minimum(hi, crossing), hi)
            hi = np.where((rate == 0) & (initial < 0), -np.inf, hi)
        path -= np.maximum(0, hi-lo)
    elif gap != "closed":
        raise ValueError(gap)
    return 100*np.maximum(0, path)


def package(c, design, arch, density=1, mass_cap=None, stress="normal"):
    config = copy.deepcopy(c)
    g = config["geometry"]
    radius, length = g["radius_m"], g["length_m"]
    d = config["designs"][arch]
    depth = d["shield_g_cm2"]/(100*density)
    old = 2*math.pi*radius*(radius+length)*depth*density
    if mass_cap is not None:
        available = mass_cap-d["active_t"]-d["support_t"]
        depth = brentq(lambda x: density*volume(radius, length, x)-available, 0, 10)
    actual = density*volume(radius, length, depth)
    # Change the manufacturing bill only. Never turn altered mass into a dose credit.
    d["shield_g_cm2"] *= actual/old
    s = I["station"](config, design, "fusion", "fission", arch, stress)
    return dict(depth=depth, mass=s["installed_package_t"], month=s["lifecycle_ready_month"],
                sector_t=math.pi*((radius+depth)**2-radius**2)*length*density/12,
                field=s["field_ready"])


def geometry(n=65536):
    directions = rays(n)
    for label, point in POINTS.items():
        for gap in ("closed", "hatch", "sector", "half"):
            x = columns(point, directions, 3, 8, .5, gap)
            yield label, gap, *(round(float(np.mean(x < k))*100, 3) for k in (1e-7, 50-1e-7))


def maintenance(c, half=True, spare=False, halt=(), failed=0, passage=True, detached=False):
    """Loss at start of month zero. Only prior month-end stock can advance."""
    s = c["grid"]["logistics"]["reference"]
    piece = math.pi*(3.5**2-(3.25 if half else 3)**2)*8/12
    made = shipped = piece if spare else 0.
    installed = 0.
    for month in range(108):
        installed += min(s["assembly_t_per_month"], shipped-installed)
        if month not in halt:
            shipped += min(s["freight_t_per_month"], made-shipped)
        made += min(piece-made, 12, s["feedstock_t_per_month"])
        if installed >= piece-1e-9:
            break
    else:
        return {"review_month": None, "release": False}
    return dict(piece_t=piece, review_month=month+1+failed,
                retained_column=25 if half else 0, reachable=passage,
                detached_evidence=detached, release=False)


def rolling(c, design, arch, stress="normal", years=6, leave=True):
    """Archive surrogate, 360-day service years. Phase sweep, no new dose credits."""
    st = c["grid"]["stress"][stress]
    d = c["designs"][arch]
    route = c["grid"]["route"]["reference"]
    ev = c["grid"]["evidence"]["reference"]
    s = I["station"](c, design, "fusion", "fission", arch, stress)
    passive = route["fixed_rate_msv_per_day"]*(1-ev.get(d["passive_credit_key"], 0))
    active = passive*(1-ev.get(d["active_credit_key"], 0)) if s["field_ready"] else passive
    days = np.arange(360*years)
    if len(days) < 730:
        raise ValueError("need at least one 730-day window")
    ambient = (c["requirements"]["eva_extra_msv_per_year"]+
               c["grid"]["power"]["fusion_yard"]["plant_msv_per_year"])/365
    peak = total = 0
    for phase in range(st["ops_cycle_months"]):
        off = np.isin((days//30+phase) % st["ops_cycle_months"], st["off_months_each_cycle"])
        daily = np.where(off, passive, active)+ambient
        legs = [0, len(days)-1]
        if leave:
            for i in range(180, len(days)-39, 720):
                daily[i:i+39] = 0
                legs.extend([i, i+38])
        daily[legs] += route["round_trip_msv"]/2
        sums = np.r_[0, daily.cumsum()]
        peak = max(peak, float(max(sums[730:]-sums[:-730])))
        total = max(total, float(sums[-1]))
    return round(peak, 2), round(total, 2)


def gates(column_ok, reach, capacity, detached, qualified=False):
    """Independent evidence checks. A review never authorizes a crew movement."""
    checks = {"panel": column_ok, "path": reach, "places": capacity >= 30,
              "detached": detached, "validated_transport": qualified}
    return dict(blockers=[k for k, ok in checks.items() if not ok], release=False)


def refuge(z, n=65536, lost=1, reachable=True, detached=False):
    """Only credit the proposed 40 m² as a central barrel band in a test cabin."""
    if not abs(z) < 5.5:
        raise ValueError("outside proposed cabin")
    r, mass = 1.8, 4.
    width = 40/(2*math.pi*r)
    outer = math.sqrt(r*r+mass/(math.pi*width))
    u = rays(n)
    slope = np.abs(u[:, 2])
    radial = np.sqrt(1-slope**2)
    end = (width/2-np.sign(u[:, 2])*z)/slope
    start = (-width/2-np.sign(u[:, 2])*z)/slope
    x = 100*np.maximum(0, np.minimum(outer/radial, end)-np.maximum(r/radial, start))
    seats = I["W"]["refuge"](lost=lost, routes=reachable)["places"]
    return dict(no_band_pct=round(float(np.mean(x == 0)*100), 3),
                full_shell_t=volume(r, 11, .1), seats=seats,
                review=gates(bool(np.all(x >= 10)), reachable, seats, detached))


def options():
    # Keep the escort unchanged. Replace only the passenger ship's three bands.
    F = I["F"]
    delta = 3*(volume(1.8, 11, .1)-4)
    def annual(extra):
        return sum(I["E"]["annual"](F["thermal"](False, extra=extra), F["thermal"](True)))
    # 2 m inner length, water-equivalent end caps and side wall.
    radius = brentq(lambda r: volume(r, 2, .1)-4, .1, 1.8)
    return dict(radius=radius, cubic_metres_per_person=math.pi*radius**2*2/15,
                added_t=delta, original=annual(30), expanded=annual(30+delta))


if __name__ == "__main__":
    c, design = I["control"](os.environ["ORION_SHIELD_ARCHIVE"])
    for arch in c["designs"]:
        print(arch, package(c, design, arch), package(c, design, arch, stress="yard_stop")["month"])
    print("equal mass keel", package(c, design, "keel", mass_cap=package(c, design, "hybrid")["mass"]))
    for row in geometry():
        print(*row)
    for arch in c["designs"]:
        print(arch, rolling(c, design, arch, leave=False), rolling(c, design, arch),
              rolling(c, design, arch, "active_trial_fails"), rolling(c, design, arch, years=20))
    for half in (False, True):
        for spare in (False, True):
            print(maintenance(c, half, spare, range(6)))
    for z in (0, 4.5):
        print("refuge", z, refuge(z))
    print(options())
