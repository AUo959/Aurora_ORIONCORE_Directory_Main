"""Review-only Wayfarer service sizing and a synthetic leave exchange."""
import math
import os
import runpy
import subprocess
from pathlib import Path

D = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__CREW_PASSAGE__v1.0__2026-12-12.py")))
CABIN, CREW, MODULES, PLACES, HOURS = 24, 6, 3, 15, 168


def identity():
    root = Path(os.getenv("CANONREC", "../canon"))
    file = root / "canon/L1/characters/ORION.ENTITY.0039__tobias-qin.md"
    if subprocess.check_output(["git", "hash-object", str(file)], text=True).strip() != "1bf4ebaaeb7aed6b52d2e0773a1c3d85df921187":
        raise ValueError("review revised identity")
    return "ORION.ENTITY.0039"


def refuge(lost=1, people=30, dispatch=12, intercept=None, transfer=6,
           routes=True, rescue_places=30, power_kw=5):
    if lost not in range(MODULES+1) or min(people, power_kw) <= 0 or min(dispatch, transfer, rescue_places) < 0:
        raise ValueError("invalid contingency")
    if intercept is not None and intercept < 0:
        raise ValueError("invalid intercept")
    available = (MODULES-lost)*PLACES if routes else 0
    endurance = min(HOURS, 840/power_kw)
    margin = None if intercept is None else endurance-dispatch-intercept-transfer
    return dict(places=available, shortfall=max(0, people-available), margin_h=margin,
                fits=available >= people and rescue_places >= people and
                margin is not None and margin >= 24)


def sizing(retained=150, isp=450, dv=4.3):
    if min(retained, isp, dv) <= 0:
        raise ValueError("invalid mass case")
    ratio = math.exp(1000*dv/(9.80665*isp))
    p = D["P"]["P4"]
    days = PLACES*HOURS/24
    return dict(refueled_t=retained*ratio, propellant_t=retained*(ratio-1),
                no_refill_t=retained*ratio**2, food_kg=days*p["FOOD"],
                oxygen_kg=days*p["OXYGEN"], co2_kg=days*p["CO2"], water_kg=4*days)


def exchange(limits, mode="direct", interval=42, consent=True, cover=True,
             return_booked=True, cancelled=False, alternate=None, ascent_delay=0,
             missed_descent=False, recovery_ready=True, fit=True, ports=True,
             rescue_ready=True):
    """Tobias uses one of two leave pairs. The substitute travels the opposite legs."""
    if interval <= 0 or ascent_delay < 0 or (alternate is not None and alternate < interval):
        raise ValueError("invalid departure")
    if not all((consent, cover, return_booked, recovery_ready, ports, rescue_ready)):
        return {"status": "hold at Orion", "events": []}
    if limits[mode] is not None and limits[mode] < 9:
        return {"status": "local seat shortfall", "events": []}
    run = D["simulate"](mode, limits, seats=CABIN, windows=1, missed=(0,) if missed_descent else ())
    if run["log"][0]["boarded"] != 8:
        raise ValueError("routine service mismatch")
    # Reuse timestamps only. No rotating post is reassigned to the leave traveler.
    outward = run["history"]["w0-post24"]
    home = run["history"]["initial-24"]
    end = home[-1][1]
    events = [("cover_"+s, t) for s, t in outward] + list(home)
    launch = alternate if cancelled else interval
    if launch is None:
        return dict(status="Earth hold, relief unresolved", events=events)
    launch += ascent_delay
    if launch < end+14:
        raise ValueError("single carrier servicing conflict")
    events.extend(("return_"+s, launch+t) for s, t in outward[:-1])
    if not fit:
        return dict(status="Orion hold, cover retained", events=events)
    resume = launch+outward[-1][1]
    events.append(("duty_resumed", resume))
    cover_return = D["simulate"](mode, limits, seats=CABIN, windows=1)["history"]["initial-24"]
    events.extend(("cover_"+s, launch+t) for s, t in cover_return)
    return dict(status="complete", events=events, earth_days=launch-end,
                relief_days=resume-outward[-1][1], resume=resume)


if __name__ == "__main__":
    limits, assets = D["service"]()
    print(identity(), len(assets), sizing())
    for mode in limits:
        print(mode, exchange(limits, mode))
    for options in (dict(cancelled=True), dict(cancelled=True, alternate=49),
                    dict(missed_descent=True), dict(interval=180)):
        print(options, exchange(limits, **options))
    for options in ({}, dict(intercept=96), dict(intercept=132),
                    dict(intercept=96, lost=2), dict(intercept=96, power_kw=7)):
        print(options, refuge(**options))
