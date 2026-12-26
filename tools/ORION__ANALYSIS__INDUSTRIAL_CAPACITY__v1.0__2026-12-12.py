"""Phase 6B. Annual capacity envelopes with separate origin and fuel accounts."""
import json
import os
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__RESIDENTIAL_CONTINUITY__v1.0__2026-12-12.py"))
TEMP = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.py"))
CFG = json.loads((ROOT / "catalog/ORION__SCENARIOS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.json").read_text())
TARGET = TEMP["CONFIG"]["target_t"]


def sources():
    v, fleet = P["reconcile"](Path(os.getenv("CANONREC", "../canon")),
                              Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")))
    manifest = P["P4"]["watch"](v)["manifest"]
    return 2*sum(manifest.values())/1000, len(fleet["assets"])


def build(inputs, launches, strategy, c=CFG, outage=None, horizon=2120):
    routine, entries = inputs
    share, local = c["strategies"][strategy]
    if not (0 <= share <= 1 and launches >= 0 and 0 < c["ore_yield"] <= 1):
        raise ValueError("invalid capacity")
    ledger = TEMP["P3"]["ledger"](TARGET, 1-share, 0, c["retention"], 45, 15000)
    earth, lunar = ledger["earth_t"], ledger["orbital_t"]
    dry = 1+c["dry_per_payload"]

    def fuel(key):
        return P["P4"]["P2"]["propellant"](c[key], dry, c["isp_s"])

    direct, land, ascent = dry+fuel("earth_kms"), dry+fuel("plant_delivery_kms"), fuel("lunar_kms")
    plant = c["plant_t"] if share else 0
    available = None
    history = []
    finish = None
    for year in range(c["yard_start"], horizon):
        lift = launches*c["lift_t"] if year != outage else 0
        installed = TARGET-(earth+lunar)*c["retention"]
        upkeep = routine+entries*c["fleet_spares_t_per_entry"]+max(0, installed)*c["station_spares_fraction"]
        if lift < upkeep*direct:
            return dict(status="service gap", year=year, history=history)
        left = lift-upkeep*direct
        kit = min(plant, left/land)
        plant -= kit
        left -= kit*land
        if share and plant <= 1e-9 and available is None:
            available = year+1+c["plant_delay"]
        yard = c["yard_t"]
        moon = 0
        if available is not None and year >= available:
            import_per_t = c["dry_per_payload"] + (0 if local else ascent)
            supply = c["fuel_t"] if local else float("inf")
            moon = min(lunar, c["ore_t"]*c["ore_yield"], supply/ascent, left/land/import_per_t,
                       c["tank_t"]*c["turns"]/ascent, yard/c["retention"])
            if moon:
                left -= moon*import_per_t*land
        home = min(earth, max(0, left)/direct, max(0, yard/c["retention"]-moon))
        earth -= home
        lunar -= moon
        used = (home+upkeep)*direct + land*(kit+moon*(c["dry_per_payload"]+(0 if local else ascent)))
        feed = moon*ascent/c["fuel_recovery"] if local else 0
        ore = moon/c["ore_yield"]
        mean_mw = (ore*c["kwh_per_kg_ore"]+feed*c["kwh_per_kg_feed"])/(360*24)
        history.append(dict(year=year, earth=home, moon=moon, ore=ore, mean_mw=mean_mw,
                            fuel=moon*ascent, feed=feed, plant=kit, upkeep=upkeep, lift=used,
                            workers=(home+moon)*c["retention"]*c["work_hours_per_t"]/c["hours_per_worker"]))
        if finish is None and earth+lunar < 1e-7:
            finish = year+1+c["commission_years"]
        if finish and year+1 >= finish+5:
            return dict(status="complete", year=finish, history=history)
    return dict(status="incomplete review", year=horizon, history=history)


if __name__ == "__main__":
    inputs = sources()
    print("routine tonnes, fleet entries", inputs)
    for flights in CFG["launches"]:
        for name in CFG["strategies"]:
            r = build(inputs, flights, name)
            rows = r["history"]
            print(flights, name, r["status"], r["year"],
                  *[round(max(x[k] for x in rows), 1) for k in ("workers", "ore", "fuel", "feed", "mean_mw")],
                  round(sum(x["lift"] for x in rows), 1))
    for change in ({"earth_kms": 4}, {"ore_yield": .1}, {"tank_t": 200},
                   {"station_spares_fraction": .01}, {"plant_delay": 8}):
        print(change, [build(inputs, 120, name, dict(CFG, **change))["year"]
                       for name in CFG["strategies"]])
    for name in CFG["strategies"]:
        results = [build(inputs, n, name) for n in range(1, 301)]
        for deadline in (2056, 2060, 2073, 2103):
            print(name, deadline, next((n for n, r in enumerate(results, 1)
                                        if r["status"] == "complete" and r["year"] <= deadline), None))
