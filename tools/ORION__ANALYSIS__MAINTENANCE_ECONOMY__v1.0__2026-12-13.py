"""6D-13. Offline renewal demand screen, no maintenance or flight authority."""
import json
import math
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
E = runpy.run_path(str(HERE / "ORION__ANALYSIS__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.py"))
# Pool tonnes, exchange fraction, mean years, shape, units, repaired fraction
# of disturbed mass, specialist share of residual, recovery of general material.
POOLS = {
    "structure": (48000, .01, 60, 3, 600, .85, .05, .85),
    "seals": (1000, .07, 6, 2, 400, .30, .30, .25),
    "life_support": (2000, .12, 8, 2, 300, .60, .45, .50),
    "computing": (1000, .15, 5, 1.2, 500, .45, .85, .20),
    "power": (6000, .07, 15, 2, 240, .65, .60, .60),
    "thermal": (4000, .10, 12, 2, 400, .65, .25, .75),
    "shielding": (18000, .02, 30, 3, 300, .80, .05, .90),
    "habitation": (4000, .08, 10, 2, 400, .70, .15, .65),
    "fleet": (300, 1., 10, 1.5, 150, .70, .50, .60),
    "personal": (4.8, 1., 2, 1.5, 480, .15, .35, .20),
}
WINDOWS = 10


def clocks(hours):
    if not 0 < hours <= 8760:
        raise ValueError("positive annual hours required")
    return dict(gamma_review=min(15, 20000/hours), suit_service=500/hours,
                suit_review=min(15, 2500/hours))


def renewals(seed, life=1., windows=WINDOWS):
    """Stationary Weibull renewals. Same underlying streams across life cases."""
    if life <= 0 or windows < 1:
        raise ValueError("invalid horizon")
    out = np.zeros((windows, len(POOLS)))
    for col, (mass, fraction, mean, shape, units, *_) in enumerate(POOLS.values()):
        rng = np.random.default_rng([seed, col])
        scale = life*mean/math.gamma(1+1/shape)
        # Length-biased initial interval, uniform observation point within it.
        end = scale*rng.gamma(1+1/shape, size=units)**(1/shape)*rng.random(units)
        while True:
            end = end[end < windows/2]
            if not len(end):
                break
            out[:, col] += np.bincount((2*end).astype(int), minlength=windows)*mass*fraction/units
            end += scale*rng.weibull(shape, len(end))
    return out


def ledger(b, gross, monthly=4, repair=1., extra=0.):
    """Compute required Earth imports assuming every shortfall is filled."""
    if min(monthly, extra) < 0 or not 0 <= repair <= 1 or np.any(gross < 0):
        raise ValueError("invalid flow")
    restored, specialist, yield_rate = np.array(list(POOLS.values()))[:, 5:].T
    fixed = gross*restored*repair
    residual = gross-fixed
    dedicated = residual*specialist
    general = residual-dedicated
    bank = np.zeros(len(POOLS))
    rows = []
    for i, need in enumerate(general):
        eligible = np.minimum(bank, need)
        used = eligible*min(1., 6*monthly/max(1e-12, eligible.sum()))
        imports = dedicated[i]+need-used
        earth = b["routine"]+extra+imports.sum()
        recovered = need*yield_rate
        rows.append(dict(gross=gross[i].sum(), repaired=fixed[i].sum(),
                         specialist=dedicated[i].sum(), general=need.sum(),
                         opening=bank.sum(), used=used.sum(), recovered=recovered.sum(),
                         rejected=residual[i].sum()-recovered.sum(),
                         imports=imports, earth=earth, gap=max(0., earth-b["lot"])))
        bank = bank-used+recovered
    return rows


def report(b, draws=128):
    if sum(p[0] for p in list(POOLS.values())[:8]) != b["mass"]:
        raise ValueError("station proxy changed")
    results = {}
    for life in (.75, 1., 1.5):
        samples = [renewals(seed, life) for seed in range(draws)]
        for label, cap, repair, extra in (("base", 4, 1, 0), ("no_recycling", 0, 1, 0),
                                         ("half_repair", 4, .5, 0), ("expanded", 12, 1, 0),
                                         ("other_cargo", 4, 1, 5), ("prior_returns", 4, 1, 0)):
            runs = [ledger(b, x, cap, repair, extra) for x in samples]
            if label == "prior_returns":
                # One externally supported prior window. Only its recovered stock carries over.
                runs = [ledger(b, np.vstack((renewals(10000+i, life, 1), x)), cap, repair, extra)[1:]
                        for i, x in enumerate(samples)]

            def series(key):
                return np.array([[r[key] for r in run] for run in runs])
            earth = series("earth")
            gap = series("gap")
            # Opening reserve needed to bridge cumulative excess with spare slot
            # capacity banked only after receipt. Assumes fungible advance orders.
            required = np.maximum(0, np.cumsum(earth-b["lot"], axis=1).max(axis=1))
            results[f"{life}/{label}"] = dict(
                annual={k: round(float(series(k).mean()*2), 3)
                        for k in ("gross", "repaired", "specialist", "used", "earth", "gap")},
                annual_imports_by_pool=dict(zip(POOLS, np.round(series("imports").mean(axis=(0, 1))*2, 3).tolist())),
                within_all=int((gap.max(axis=1) < 1e-8).sum()),
                within_total=int((earth.sum(axis=1) <= WINDOWS*b["lot"]).sum()),
                peak_p95=round(float(np.quantile(earth.max(axis=1), .95)), 3),
                opening_p95=round(float(np.quantile(required, .95)), 3))
    return dict(basis=b, seeds=[0, draws-1], windows=WINDOWS, pools=POOLS, scenarios=results)


if __name__ == "__main__":
    print(json.dumps(report(E["basis"]()), indent=2))
