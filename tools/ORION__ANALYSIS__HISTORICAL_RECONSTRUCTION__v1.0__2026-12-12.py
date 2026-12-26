"""Offline Orion reconstruction. Run as a standalone process with pinned sources."""
import argparse
import hashlib
import json
import math
import random
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "catalog/ORION__EVIDENCE__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.json"
ENGINE = "76d40d9d8b3b3620ff00307a8eaea21688c5e1e410759f9d381dc33fa1223939"


def verify(data, roots):
    lengths = {}
    for name, source in data["sources"].items():
        root = roots[source["repo"]].resolve()
        path = (root / source["path"]).resolve()
        if not path.is_relative_to(root):
            raise ValueError(name)
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError("source drift " + name)
        lengths[name] = len(raw.splitlines())
    rows = {}
    for row in data["records"]:
        key = row["id"]
        start, end = row["lines"]
        if key in rows or not 1 <= start <= end <= lengths[row["source"]]:
            raise ValueError(key)
        if not row["family"] or not row["uncertainty"] or not set(row["depends_on"]) <= rows.keys():
            raise ValueError("invalid provenance " + key)
        rows[key] = row
    return rows


def posterior(rows, prior, likelihoods):
    """Use one independent measured datum per family. Caller must justify priors."""
    if not prior or not likelihoods:
        return {"status": "unresolved"}
    if any(not math.isfinite(p) or p <= 0 for p in prior.values()) or not math.isclose(sum(prior.values()), 1):
        raise ValueError("invalid prior")
    score = {h: math.log(p) for h, p in prior.items()}
    used = set()
    for key, probabilities in likelihoods.items():
        row = rows[key]
        if (row["authority"] != "measurement" or row["depends_on"]
                or row["family"] in used or probabilities.keys() != score.keys()):
            raise ValueError("inadmissible or repeated evidence " + key)
        used.add(row["family"])
        for hypothesis, p in probabilities.items():
            if not 0 <= p <= 1:
                raise ValueError("invalid likelihood")
            score[hypothesis] += math.log(p) if p else -math.inf
    peak = max(score.values())
    if peak == -math.inf:
        return {"status": "incompatible"}
    weights = {h: math.exp(s - peak) for h, s in score.items()}
    if all(len(set(ps.values())) == 1 for ps in likelihoods.values()):
        return {"status": "unresolved"}
    return {"status": "conditional", "weights": {h: w / sum(weights.values()) for h, w in weights.items()}}


def site_screen(rows):
    """Only admit independent measured site constraints. No default prior."""
    eligible = [k for k, row in rows.items() if row.get("target") == "site"
                and row["authority"] == "measurement" and not row["depends_on"]]
    return {"status": "needs_likelihood_review" if eligible else "unresolved",
            "independent_measurements": eligible,
            "five_second_proxy": "excluded from inference"}


def trial(data, roots, seed=42, draws=10000):
    rows = verify(data, roots)
    v = {k: row["value"] for k, row in rows.items()}
    path = roots["aurora-cloudbank-symbolic"] / "tools/simulation_engine/monte_carlo_risk_simulator.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != ENGINE:
        raise ValueError("engine drift")
    api = runpy.run_path(str(path))
    sim = api["MonteCarloRiskSimulator"]()
    lo, hi = v["range"]
    cap = v["shuttle"]["payload_t"]
    deadline = v["earth"]["interval_days"]
    if not (0 < lo <= hi and cap > 0 and deadline > 0 and draws >= 2):
        raise ValueError("invalid scenario")
    results = []
    state = random.getstate()
    try:
        for label, mass in [("typical", v["earth"]["typical_t"]), ("delivery", v["alpha"]["delivery_t"]),
                            ("loading", v["loading"])]:
            for share in (1, .5, .25):
                trips = math.ceil(mass * share / cap)
                name = f"{label}-{share}"
                param = api["SimulationParameter"]("hours", api["DistributionType"].UNIFORM,
                                                   {"low": lo, "high": hi})
                sim.register_scenario(api["RiskScenario"](
                    name, [param], lambda p, n=trips: n * p["hours"] / 24))
                run = sim.run_simulation(name, draws, seed)
                # Exact fraction under the continuous uniform campaign model.
                threshold = deadline * 24 / trips
                exact = (float(lo <= threshold) if lo == hi else
                         min(1, max(0, (threshold - lo) / (hi - lo))))
                results.append(dict(analytic_uniform=exact, case=label, pioneer_fraction=share, trips=trips,
                                    min_days=trips * lo / 24, max_days=trips * hi / 24,
                                    median_days=round(run.median, 3),
                                    within_interval=sum(t <= deadline for t in run.outcomes) / draws))
    finally:
        random.setstate(state)
    return dict(pins=data["pins"], engine_sha256=ENGINE, seed=seed, draws_per_case=draws,
                register_sha256=hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest(),
                site_class=v["site"], candidates=["EM-L4", "EM-L5", "EM-L2", "SE-L1", "SE-L2"],
                site=site_screen(rows), withheld_seconds=v["delay"],
                deadline_days=deadline, shuttle_only_leg=results, canon_change=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canonrec", type=Path)
    parser.add_argument("cloudbank", type=Path)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--draws", type=int, default=10000)
    args = parser.parse_args()
    sources = {"CanonRec": args.canonrec, "aurora-cloudbank-symbolic": args.cloudbank,
               "Aurora_ORIONCORE_Directory_Main": ROOT}
    print(json.dumps(trial(json.loads(REGISTER.read_text()), sources, args.seed, args.draws),
                     indent=2, sort_keys=True))
