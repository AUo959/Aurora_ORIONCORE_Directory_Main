"""P3 conditional construction mass ledger. No station writes."""
import argparse
import json
import math
import random
import runpy
from datetime import date
from pathlib import Path

P2 = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py")))
P1 = P2["P1"]
REGISTER = P1["ROOT"] / "catalog/ORION__EVIDENCE__INDUSTRIAL_HISTORY__v1.0__2026-12-12.json"
HISTORIES = {"earth_modules": (1, 0), "orbital_modules": (0, 0),
             "staged_earth": (1, .75), "staged_hybrid": (.25, .75)}


def ledger(mass, earth_fraction, existing, yield_fraction, earth_cap, bulk_cap):
    if not (mass > 0 and 0 <= existing <= 1 and 0 <= earth_fraction <= 1
            and 0 < yield_fraction <= 1 and earth_cap > 0 and bulk_cap > 0):
        raise ValueError("invalid mass ledger")
    gross = mass * (1-existing) / yield_fraction
    earth = gross * earth_fraction
    orbital = gross - earth
    return dict(prior_t=mass*existing, earth_t=earth, orbital_t=orbital,
                residual_t=gross*(1-yield_fraction), earth_loads=math.ceil(earth/earth_cap),
                bulk_loads=math.ceil(orbital/bulk_cap))


def campaign(target, capacity, interval, first, horizon, handling):
    """One serial chain. First arrival after lead time, one handling cycle per lot."""
    if min(capacity, interval, horizon) <= 0 or min(first, handling, target) < 0:
        raise ValueError("invalid campaign")
    count = max(0, 1 + math.floor((horizon-first-handling)/max(interval, handling)))
    return min(target, count*capacity)


def stress(engine, cargo, alpha, days, total, seed, draws):
    """Matched trials. Bulk lots preassembled at a hypothetical staging depot."""
    def uniform(key, low, high):
        return engine["SimulationParameter"](key, engine["DistributionType"].UNIFORM,
                                             {"low": low, "high": high})
    params = [uniform("fill", .5, 1), uniform("yield", .9, 1),
              uniform("lead", *cargo["transit_days"])]
    sim = engine["MonteCarloRiskSimulator"]()
    results = []
    for cadence in (45, 90, 180):
        for share in (0, .25, .5, .75):
            def deficit(p, cadence=cadence, increment=total*(1-share)):
                need = increment/p["yield"]
                arrived = campaign(need, alpha*p["fill"], cadence, p["lead"], days, 7)
                return max(0., increment-arrived*p["yield"])

            # Share denotes the fraction of final mass already in place.
            name = f"{cadence}-{share}"
            sim.register_scenario(engine["RiskScenario"](name, params, deficit))
            result = sim.run_simulation(name, draws, seed)
            results.append(dict(interval_days=cadence, existing_share=share,
                                met=sum(x <= 1e-8 for x in result.outcomes)/draws,
                                median_missing_t=round(result.median, 2)))
    return results


def experiment(canon, cloud, seed=42, draws=10000):
    if draws < 2:
        raise ValueError("need multiple draws")
    roots = {"CanonRec": canon, "aurora-cloudbank-symbolic": cloud,
             "Aurora_ORIONCORE_Directory_Main": P1["ROOT"]}
    record = json.loads(REGISTER.read_text())
    dated = P1["verify"](record, roots)
    def when(key):
        return date.fromisoformat(dated[key]["value"])
    days = (when("snapshot")-when("expansion")).days
    original = json.loads(P1["REGISTER"].read_text())
    rows = P1["verify"](original, roots)
    if original["pins"] != record["pins"]:
        raise ValueError("pin mismatch")
    orbital = P2["experiment"](canon, cloud)
    mass = rows["structure"]["value"]
    alpha = rows["alpha"]["value"]["capacity_t"]
    cargo = rows["earth"]["value"]
    histories = {}
    for label, (earth, existing) in HISTORIES.items():
        balance = ledger(mass, earth, existing, 1, cargo["typical_t"], alpha)
        balance["earth_launch_span_days"] = max(0, balance["earth_loads"]-1)*cargo["interval_days"]
        histories[label] = balance
    sites = {}
    for name, result in orbital["hypothetical_sites"].items():
        dv = result["cargo"][1]["median_kms"]
        sites[name] = dict(earth_propellant_floor_t={
            key: round(P2["propellant"](dv, row["earth_t"], 450), 1)
            for key, row in histories.items()},
            factory_dispatch_kms=result["omc_endpoint_kms"])
    engine = runpy.run_path(str(cloud / "tools/simulation_engine/monte_carlo_risk_simulator.py"))
    state = random.getstate()
    try:
        runs = stress(engine, cargo, alpha, days, mass, seed, draws)
    finally:
        random.setstate(state)
    return dict(pins=original["pins"], parent_register=orbital["register"], days=days,
                supply_lag_days=(when("first_supply")-when("expansion")).days,
                histories=histories, bulk_stress=runs, sites=sites, draws_per_case=draws,
                seed=seed, site=orbital["site"], construction_origin="unresolved", canon_change=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canon", type=Path)
    parser.add_argument("cloud", type=Path)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--draws", type=int, default=10000)
    print(json.dumps(experiment(**vars(parser.parse_args())), indent=2, allow_nan=False))
