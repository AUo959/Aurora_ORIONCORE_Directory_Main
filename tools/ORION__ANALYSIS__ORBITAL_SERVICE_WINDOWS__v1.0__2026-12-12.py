"""P6A. Controlled parts courier paths, geocentric nonrotating axes, km and s."""
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

p = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py")))
E, M, S, R, AU, n, w, unit = (p[k] for k in ("EARTH", "MOON", "SUN", "LUNAR", "AU", "NM", "NS", "polar"))
pi = np.pi
ANGLES = {"EM-L1": 0, "EM-L2": 0, "EM-L4": pi/3, "EM-L5": -pi/3,
          "SE-L1": 0, "SE-L2": pi}


def radius(name):
    if name != "EM-L1":
        return p["site"](name)[0]
    mu = M/(E+M)
    return R*brentq(lambda x: x-mu-(1-mu)/x**2+mu/(1-x)**2, .5, .9999)


def norm(x):
    return np.linalg.norm(x, axis=-1)


def cross(x):
    return np.array([-x[1], x[0]])


def budget(factory, target, phase, hours, steps=512):
    if factory not in ("EM", "SE") or not 0 < hours <= 72 or steps < 2:
        raise ValueError("invalid scenario")
    if target == factory+"-L5":
        raise ValueError("same region needs actual local offsets")
    T = hours*3600
    u = np.linspace(0, 1, steps+1)[:, None]
    if factory == "SE":
        # Resolve the final approach after the long heliocentric crossing.
        u = 1-(1-u)**3
    moon = R*unit(n*T*u[:, 0])
    sun = AU*unit(phase+w*T*u[:, 0])
    start, a = (R*unit(-pi/3), n) if factory == "EM" else (AU*unit(phase+pi/3), w)
    offset, b = (0, n) if target.startswith("EM") else (phase, w)
    end = radius(target)*unit(offset+ANGLES[target]+b*T)
    chord = end-start
    side = cross(chord)/norm(chord)
    candidates = []
    for factor in (0, -.25, .25, -.5, .5):
        bend = factor*R*side
        r = start+u*chord+4*u*(1-u)*bend
        if norm(r).min() < 30000 or norm(moon-r).min() < 20000:
            continue
        gravity = -E*r/norm(r)[:, None]**3
        for gm, body, distance in ((M, moon, R), (S, sun, AU)):
            gravity += gm*((body-r)/norm(body-r)[:, None]**3-body/distance**3)
        thrust = norm(-8*bend/T**2-gravity)
        correction = T*np.dot(np.diff(u[:, 0]), (thrust[1:]+thrust[:-1])/2)
        depart = norm((chord+4*bend)/T-a*cross(start))
        match = norm(b*cross(end)-(chord-4*bend)/T)
        candidates.append(float(depart+correction+match))
    return min(candidates, default=np.inf)


def sweep(steps=512):
    for factory in ("EM", "SE"):
        for target in ANGLES:
            if target == factory+"-L5":
                continue
            for hours in (72, 60, 48):
                costs = np.array([budget(factory, target, k*pi/12, hours, steps) for k in range(24)])
                valid = costs[np.isfinite(costs)]
                yield (factory, target, hours, len(valid),
                       *([round(float(x), 3) for x in np.percentile(valid, [0, 50, 100])] if len(valid) else [None]*3),
                       *(int(sum(costs <= cap)) for cap in (5, 10, 15)))


if __name__ == "__main__":
    for row in sweep():
        print(*row)
