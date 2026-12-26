"""Conditional critical paths for a full-size Orion. Read-only, calendar years."""
import hashlib
import json
import os
import random
import runpy
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "catalog/ORION__SCENARIOS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.json").read_text())
P3 = runpy.run_path(str(ROOT / "tools/ORION__ANALYSIS__INDUSTRIAL_HISTORY__v1.0__2026-12-12.py"))


def timeline(p, rate, gated, config=CONFIG):
    if min(rate, p["assembly_t_per_year"]) <= 0 or min(p.values()) < 0:
        raise ValueError("invalid rate or duration")
    start, reflex = config["start"], config["reflex"]
    yard = start + p["authorization_years"] + p["yard_years"]
    build = max(yard, reflex) if gated else yard
    # All gross material crosses the same delivery boundary exactly once.
    gross = P3["ledger"](config["target_t"], 1, 0, p["retention"], 45, 15000)["earth_t"]
    gates = {
        "delivery": build + gross / rate,
        "assembly": build + config["target_t"] / p["assembly_t_per_year"],
        "power": start + p["power_and_cooling_years"],
        "crew": start + p["crew_and_return_years"],
        "compute": reflex + p["compute_after_reflex_years"],
    }
    last = max(gates, key=gates.get)
    return gates[last] + p["commission_years"], last


def experiment(draws=10000, seed=42):
    path = Path(os.getenv("CLOUDBANK", "../aurora-cloudbank-symbolic")) / "tools/simulation_engine/monte_carlo_risk_simulator.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != "76d40d9d8b3b3620ff00307a8eaea21688c5e1e410759f9d381dc33fa1223939":
        raise ValueError("CloudBank engine drift")
    engine = runpy.run_path(str(path))
    params = [engine["SimulationParameter"](key, engine["DistributionType"].UNIFORM,
              {"low": lo, "high": hi}) for key, (lo, hi) in CONFIG["ranges"].items()]
    sim = engine["MonteCarloRiskSimulator"]()
    state = random.getstate()
    rows = []
    try:
        for rate in CONFIG["gross_t_per_year"]:
            for gated in (False, True):
                counts = Counter()

                def finish(p, rate=rate, gated=gated, counts=counts):
                    year, last = timeline(p, rate, gated)
                    counts[last] += 1
                    return year

                name = f"{rate}-{gated}"
                sim.register_scenario(engine["RiskScenario"](name, params, finish))
                years = sorted(sim.run_simulation(name, draws, seed).outcomes)
                rows.append([rate, gated, *[round(years[int(q*draws)], 1)
                                             for q in (.1, .5, .9)],
                             sum(y < 2056 for y in years), dict(counts)])
    finally:
        random.setstate(state)
    return rows


if __name__ == "__main__":
    for row in experiment():
        print(*row)
