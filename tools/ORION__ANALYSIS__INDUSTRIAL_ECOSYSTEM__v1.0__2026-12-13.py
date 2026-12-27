"""6D-12. Conditional operating flows in tonnes per 180-day service window."""
from pathlib import Path
import itertools
import json
import os
import runpy

HERE = Path(__file__).resolve().parent
B = runpy.run_path(str(HERE / "ORION__ANALYSIS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.py"))
I = runpy.run_path(str(HERE / "ORION__ANALYSIS__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.py"))
DEV = runpy.run_path(str(HERE / "ORION__ANALYSIS__ADVANCED_MATERIALS__v1.0__2026-12-13.py"))
P = B["P"]["P4"]
C = B["CFG"]


def basis():
    v, fleet = B["P"]["reconcile"](Path(os.getenv("CANONREC", "../canon")),
                                   Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")))
    if v["cargo"]["interval_days"] != 180:
        raise ValueError("rescale windows")
    calendar = {}
    for name, settings in (("nominal", {}), ("late", {"slip": 60}), ("missed", {"missed": 1})):
        w = P["watch"](v, **settings)
        calendar[name] = dict(first_receipt=min(w["receipts"]), first_food_gap=w["accounts"]["food_kg"]["first_gap"])
    return dict(calendar=calendar, routine=sum(P["watch"](v)["manifest"].values())/1000,
                fleet=len(fleet["assets"])*C["fleet_spares_t_per_entry"]/2,
                mass=B["TARGET"], lot=v["cargo"]["typical_t"], pins=v["pins"])


def run(b, rate=.005, special=.1, recovery=.75, yard="fusion", lines=3,
        lunar=True, lots=1, reserve=0, shock="none", cycles=10, other_t=0, shared_limit=None):
    if (not all(0 <= x <= 1 for x in (rate, special, recovery)) or
            min(lines, lots, reserve, other_t) < 0 or (shared_limit is not None and shared_limit < 0) or cycles < 1 or
            shock not in ("none", "earth", "yard", "lunar", "cert")):
        raise ValueError("invalid scenario")
    spares = b["mass"]*rate/2+b["fleet"]
    needs = dict(routine=b["routine"]+other_t, specialist=spares*special, general=spares*(1-special))
    accounts = {k: P["stock"](v*reserve) for k, v in needs.items()}
    # Independently credited replacement stock only. No construction or historic scrap credit.
    scrap = 0.
    history = []
    fuel = P["P2"]["propellant"](C["lunar_kms"], 1+C["dry_per_payload"], C["isp_s"])
    for i in range(cycles):
        stop = shock if i == 4 else "none"
        cap = 0 if stop == "yard" else lines*6*I["YARDS"][yard]
        if shared_limit is not None:
            cap = min(cap, shared_limit*6)
        demand = {k: max(0., v*(1+reserve)-accounts[k]["remaining"]) for k, v in needs.items()}
        eligible = scrap*recovery if stop != "cert" else 0.
        reused = min(cap, demand["general"], eligible)
        # No unqualified stockpiling. Unused returns leave this ledger.
        moon = 0.
        if lunar and stop != "lunar":
            moon = min(cap-reused, demand["general"]-reused,
                       C["ore_t"]*C["ore_yield"]/2, C["fuel_t"]/2/fuel,
                       C["tank_t"]*C["turns"]/2/fuel)
        local = reused+moon
        earth = 0 if stop == "earth" else lots*b["lot"]
        sent = {}
        prior = accounts["general"]["used"]
        for k, v in needs.items():
            made = local if k == "general" else 0
            sent[k] = min(earth, max(0., demand[k]-made))
            earth -= sent[k]
            P["debit"](accounts[k], i, sent[k]+made, v)
        ore = moon/C["ore_yield"]
        feed = moon*fuel/C["fuel_recovery"]
        history.append(dict(earth=sent, reused=reused, scrap_in=scrap, retired=scrap-reused,
                            lunar=moon, ore=ore, propellant=moon*fuel, feed=feed,
                            external_dry=moon*C["dry_per_payload"],
                            process_MWh=ore*C["kwh_per_kg_ore"]+feed*C["kwh_per_kg_feed"],
                            cap=cap, general_issued=accounts["general"]["used"]-prior))
        scrap = history[-1]["general_issued"]
    return dict(needs=needs, accounts=accounts, history=history,
                covered=all(a["first_gap"] is None for a in accounts.values()),
                restored=all(a["remaining"]+1e-8 >= a["opening"] for a in accounts.values()))


def cases(b):
    keys = ("rate", "special", "recovery", "yard", "lines", "lunar", "lots", "reserve", "shock")
    for combo in itertools.product((.001, .005), (.1, .25), (.5, .75), I["YARDS"],
                                   (1, 3), (False, True), (1, 6), (0, 1),
                                   ("none", "earth", "yard", "lunar", "cert")):
        opts = dict(zip(keys, combo))
        yield opts, run(b, **opts)


def report(b):
    groups = {}
    for opts, r in cases(b):
        key = f"{opts['lots']}-lot/{opts['shock']}"
        row = groups.setdefault(key, [0, 0, 0])
        row[0] += 1
        row[1] += r["covered"]
        row[2] += r["covered"] and r["restored"]
    examples = {}
    for label, params in dict(reference={}, earth_only=dict(lines=0, lots=6),
                              low=dict(rate=.001, lines=0), one_line=dict(lines=1),
                              no_moon=dict(lunar=False), interruption=dict(shock="earth", reserve=1),
                              loss=dict(shock="yard", reserve=1),
                              other_cargo=dict(other_t=15), shared=dict(shared_limit=8),
                              high_special=dict(special=.25), mixed=dict(yard="mixed")).items():
        r = run(b, **params)
        examples[label] = dict(params=params, covered=r["covered"], restored=r["restored"],
                               missing={k: round(v["unmet"], 4) for k, v in r["accounts"].items()},
                               totals={k: round(sum(h[k] for h in r["history"]), 4)
                                       for k in ("reused", "lunar", "ore", "feed", "propellant",
                                                 "process_MWh", "external_dry")},
                               earth=round(sum(sum(h["earth"].values()) for h in r["history"]), 4))
    return dict(basis=b, groups=groups, examples=examples, development=DEV["sweep"]())


if __name__ == "__main__":
    print(json.dumps(report(basis()), indent=2))
