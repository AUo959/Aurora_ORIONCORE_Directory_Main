"""6D-4. Offline coupled mass and finite Earth capture study, km, s and tonnes."""
import json
import math
import os
from pathlib import Path
import re
import runpy

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

R = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__WAYFARER_RESCUE__v1.0__2026-12-12.py")))
G = 9.80665


def audit():
    _, assets = R["D"]["service"]()
    root = Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")) / "simulation/fleet"
    rows = dict.fromkeys(assets)

    def add(name, newtons, isp, kw):
        rows[name] = (newtons*isp*G/2000, kw)

    for file in sorted(root.glob("ORS-*.json")):
        v = json.loads(file.read_text())["specifications"]
        engine = v["propulsion"]
        mw = re.search(r"([0-9.]+) MW", v["power"]["primary_reactor"])
        add(file.stem.split("_")[0], engine["thrust_kN"]*1000,
            engine["specific_impulse_s"], 1000*float(mw[1]))
    alpha = json.loads((root/"ORP-1_ALPHA_SURVEYOR.json").read_text())
    a = alpha["propulsion"]["primary_drive"]
    add("ORP-1", a["thrust_total_n"], a["specific_impulse_s"],
        alpha["power"]["primary_generation"]["power_output_initial_w"]/1000)
    beta = json.loads((root/"ORP-2_BETA_ARRAY.json").read_text())
    b = beta["propulsion"]["primary_thrusters"]
    add("ORP-2", b["thrust_newtons"], b["specific_impulse_seconds"],
        beta["power_systems"]["primary"]["output_kw"])
    delta = json.loads((root/"ORD_SERIES.json").read_text())["ord_2_delta_scout"]["specifications"]
    d = delta["propulsion"]["space_mode"]
    add("ORD-2", d["thrust_newtons"], d["specific_impulse_seconds"], delta["power_system"]["output_kw"])
    return rows


def capture(accel, step=20, retarget=False, target=R["PARK"]):
    """Fit burn timing and magnitude, optionally solving for incoming periapsis."""
    if accel <= 0:
        raise ValueError("positive deceleration required")
    def propagate(x):
        lead, dv = x[:2]
        peri = x[2] if retarget else R["PARK"]
        r0 = np.array([peri, 0.])
        v0 = np.array([0., math.sqrt(R["E"]*(2/peri-2/(peri+R["L1"])))])
        def coast(_, state):
            return np.r_[state[2:], -R["E"]*state[:2]/np.linalg.norm(state[:2])**3]
        incoming = solve_ivp(coast, (0, -lead), np.r_[r0, v0], rtol=1e-11, atol=1e-12)
        r, v = incoming.y[:2, -1], incoming.y[2:, -1]
        def rhs(_, state):
            pos, vel = state[:2], state[2:]
            return np.r_[vel, -R["E"]*pos/np.linalg.norm(pos)**3-accel*.001*vel/np.linalg.norm(vel)]
        sol = solve_ivp(rhs, (0, dv*1000/accel), np.r_[r[:2], v[:2]],
                        rtol=1e-10, atol=1e-11, max_step=step)
        if not sol.success:
            raise ArithmeticError(sol.message)
        return sol.y
    def error(x):
        state = propagate(x)
        r, v = state[:2, -1], state[2:, -1]
        radius = np.linalg.norm(r)
        errs = [r@v/radius, np.linalg.norm(v)-math.sqrt(R["E"]/radius)]
        return errs+[(radius-target)/1000] if retarget else errs
    size = 3 if retarget else 2
    fit = least_squares(error, [1500/accel, 3.2, 6900][:size],
                        bounds=([0, 1, 6500][:size], [5000, 6, 9000][:size]), xtol=1e-11)
    lead, dv = fit.x[:2]
    radii = np.linalg.norm(propagate(fit.x)[:2], axis=0)
    return dict(peri=float(fit.x[2]) if retarget else R["PARK"], lead=float(lead), dv=float(dv), minimum=float(min(radii)),
                radius=float(radii[-1]), residual=float(np.linalg.norm(fit.fun)))


def habitat(escort=False, shared=True, density=200, column=100, watts=7000, absorbed=80):
    """Three isolated retreats. All dry terms in tonnes including nonexpended stores."""
    people = 18 if escort else 15
    if min(density, watts) <= 0 or column < 0:
        raise ValueError("invalid habitat")
    water = 3*people*7*4/1000
    surface = 3*(48 if escort else 40)
    fixed = surface*column/1000
    # Two independent full-capacity panel trains at 6 kg per square metre.
    panels = 6*R["area"](watts/1000+people*.1, absorbed=absorbed)
    battery = 3*R["battery"](watts/1000)/density
    return dict(bus=110 if escort else 100, stores=water, shield=fixed,
                extra_water=0 if shared else water, cells=battery, panels=panels*.006)


def ship(escort=False, banks=4, lost=1, tank=.08, isp=450, arrival=3.3, **options):
    """Fully isolated equal banks, one unavailable with its propellant retained."""
    if not 0 <= lost < banks or isp <= 0 or tank < 0:
        raise ValueError("invalid drive")
    base = sum(habitat(escort, **options).values())
    ve = isp*G/1000
    legs = []
    for brake, budget in ((.8, 4.3), (arrival, 1+arrival)):
        # m before burn / dry, then before departure / dry.
        usable = 1-lost/banks
        q = -math.expm1(-brake/ve)/usable
        if q >= 1:
            raise ValueError("insufficient accessible fuel fraction")
        ignition = 1/(1-q)
        start = ignition*math.exp((budget-brake)/ve)
        legs.append((start, ignition, start*math.exp(-budget/ve)))
    factor = max(leg[0] for leg in legs)-1
    if factor*tank >= 1:
        raise ValueError("no tank mass closure")
    dry = base/(1-factor*tank)
    (out, _, at_orion), (back, ignition, at_earth) = legs
    if back < at_orion or out < at_earth:
        raise ValueError("requires unloading residual fuel")
    return dict(dry=dry, tankage=dry-base, outbound=dry*out, inbound=dry*back,
                orion_load=dry*(back-at_orion), earth_load=dry*(out-at_earth),
                bank_kn=dry*ignition*4/(banks-lost))


def annual(carrier, escort=None, circuits=4):
    ships = [carrier] if escort is None else [carrier, escort]
    return tuple(circuits*sum(s[key] for s in ships) for key in ("earth_load", "orion_load"))


def interruption(plan, delay, fraction=.5, accel=4):
    """Coast through a thrust gap, then finish the burn without retargeting."""
    if delay < 0 or not 0 <= fraction <= 1:
        raise ValueError("invalid interruption")
    r = plan["peri"]
    y = np.array([r, 0., 0., math.sqrt(R["E"]*(2/r-2/(r+R["L1"])))])
    duration = plan["dv"]*1000/accel
    for dt, thrust in ((-plan["lead"], 0), (duration*fraction, accel),
                       (delay, 0), (duration*(1-fraction), accel)):
        if not dt:
            continue

        def rhs(_, state):
            pos, vel = state[:2], state[2:]
            return np.r_[vel, -R["E"]*pos/np.linalg.norm(pos)**3-thrust*.001*vel/np.linalg.norm(vel)]
        sol = solve_ivp(rhs, (0, dt), y, rtol=1e-11, atol=1e-12, max_step=5)
        if not sol.success:
            raise ArithmeticError(sol.message)
        y = sol.y[:, -1]
    pos, v = y[:2], y[2:]
    h = pos[0]*v[1]-pos[1]*v[0]
    eccentricity = np.linalg.norm(np.array([v[1], -v[0]])*h/R["E"]-pos/np.linalg.norm(pos))
    return h*h/R["E"]/(1+eccentricity)


def buffer(radius):
    low, mu = R["PARK"], R["E"]
    if radius < low:
        raise ValueError("expected higher orbit")
    a = (radius+low)/2
    trim = sum(abs(math.sqrt(mu/r)-math.sqrt(mu*(2/r-1/a))) for r in (low, radius))
    return trim, math.pi*math.sqrt(a**3/mu)/60


if __name__ == "__main__":
    print(audit())
    for acceleration in (2, 4, 8):
        print(acceleration, capture(acceleration), capture(acceleration, retarget=True))
    for mode in (dict(lost=0), {}, dict(banks=3), dict(shared=False),
                 dict(column=200), dict(density=150), dict(tank=.12)):
        pair = [ship(flag, **mode) for flag in (False, True)]
        print(mode, [round(x["dry"], 2) for x in pair], annual(*pair))
    print("reference", habitat(), ship(), ship(True), annual(ship()))
    plan = capture(4, retarget=True)
    for delay in (0, 5, 30, 120):
        print(delay, [round(float(interruption(plan, delay, f)), 2) for f in (0, .5, .9)])
    high = capture(4, retarget=True, target=7400)
    print("higher", high, buffer(7400))
    for delay in (0, 5, 30, 120):
        print(delay, [round(float(interruption(high, delay, f)), 2) for f in (0, .5, .9)])
    pair = [ship(flag, arrival=3.4) for flag in (False, True)]
    print("higher mass", pair, annual(*pair))
    print("higher tank 12%", annual(*(ship(flag, arrival=3.4, tank=.12) for flag in (False, True))))
