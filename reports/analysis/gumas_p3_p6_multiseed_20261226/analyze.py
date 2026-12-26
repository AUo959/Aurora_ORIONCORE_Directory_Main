"""Analyze the multi-seed battles exactly as METHODS.md declares."""
import argparse
import collections
import json
import math
import random
import statistics
from pathlib import Path

PAIRS = (
    ("P3_point_defense", "P2_size_tier"),
    ("P4_massed", "P3_point_defense"),
    ("P4_split", "P3_point_defense"),
    ("P5_missions", "P3_point_defense"),
    ("P5_fast", "P3_point_defense"),
    ("P6_logistics", "P3_point_defense"),
)
OUTCOMES = {
    "loyalist_win": lambda r: int(r["terminal_outcome"]["victor_side_id"] == "loyalist"),
    "steps": lambda r: r["steps"],
    "loss_balance": lambda r: r["losses"]["rebel"]["out"] - r["losses"]["loyalist"]["out"],
}


def mcnemar(diffs):
    """Return the exact two-sided McNemar p-value."""
    wins, losses = diffs.count(1), diffs.count(-1)
    total = wins + losses
    if not total:
        return 1.0
    tail = sum(math.comb(total, k) for k in range(min(wins, losses) + 1)) / 2**total
    return min(1.0, 2 * tail)


def sign_flip(diffs, rng, draws=100_000):
    """Return the two-sided paired sign-flip permutation p-value for the mean."""
    values = [d for d in diffs if d]
    observed = abs(sum(values))
    extreme = 0
    for _ in range(draws):
        bits = rng.getrandbits(len(values)) if values else 0
        total = sum(v if bits >> i & 1 else -v for i, v in enumerate(values))
        extreme += abs(total) >= observed
    return (extreme + 1) / (draws + 1)


def interval(diffs, rng, draws=10_000):
    """Return the 95% paired percentile bootstrap interval for the mean."""
    means = sorted(statistics.fmean(rng.choices(diffs, k=len(diffs))) for _ in range(draws))
    return [means[int(draws * 0.025)], means[int(draws * 0.975) - 1]]


def holm(tests):
    """Add Holm-adjusted p-values in place."""
    running = 0.0
    for rank, test in enumerate(sorted(tests, key=lambda t: t["p"])):
        running = max(running, min(1.0, test["p"] * (len(tests) - rank)))
        test["p_holm"] = running
        test["shown"] = running < 0.05


def side_losses(rows, side):
    """Return one side's mean ships out of action, in total and by size tier."""
    tiers = collections.Counter()
    for row in rows:
        tiers.update(row["losses"][side]["tiers"])
    by_tier = {tier: count / len(rows) for tier, count in sorted(tiers.items())}
    return {"mean_out": sum(tiers.values()) / len(rows), "mean_out_by_tier": by_tier}


def mean_counts(rows):
    """Return the mean activity counts per battle."""
    counts = collections.Counter()
    for row in rows:
        counts.update(row["counts"])
    return {name: count / len(rows) for name, count in sorted(counts.items()) if name != "peak_on_target"}


def describe(rows):
    """Summarize one arm without testing."""
    steps = [r["steps"] for r in rows]
    victors = collections.Counter(str(r["terminal_outcome"]["victor_side_id"]) for r in rows)
    return {
        "battles": len(rows),
        "victors": victors,
        "termination_modes": collections.Counter(r["terminal_outcome"]["termination_mode"] for r in rows),
        "steps_median": statistics.median(steps),
        "steps_mean": statistics.fmean(steps),
        "steps_range": [min(steps), max(steps)],
        "losses": {side: side_losses(rows, side) for side in ("loyalist", "rebel")},
        "peak_on_target_median": statistics.median(r["counts"]["peak_on_target"] for r in rows),
        "mean_counts": mean_counts(rows),
    }


def compare(arms, rng):
    """Run the 18 declared tests."""
    tests = []
    for arm, reference in PAIRS:
        seeds = sorted(set(arms[arm]) & set(arms[reference]))
        for name, value in OUTCOMES.items():
            diffs = [value(arms[arm][s]) - value(arms[reference][s]) for s in seeds]
            tests.append({
                "arm": arm, "reference": reference, "outcome": name, "pairs": len(seeds),
                "mean_difference": statistics.fmean(diffs), "ci95": interval(diffs, rng),
                "pairs_changed": sum(d != 0 for d in diffs),
                "p": mcnemar(diffs) if name == "loyalist_win" else sign_flip(diffs, rng),
            })
    holm(tests)
    return tests


def main():
    """Read the battle rows and write the summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("battles", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    arms = collections.defaultdict(dict)
    for line in args.battles.read_text().splitlines():
        row = json.loads(line)
        if row["seed_index"] > 0:
            arms[row["arm"]][row["seed_index"]] = row
    rng = random.Random(20261226)  # noqa: S311 # nosec B311 - repeatable resampling, not crypto
    tests = compare(arms, rng)
    summary = {"arms": {a: describe(list(r.values())) for a, r in sorted(arms.items())}, "tests": tests}
    args.out.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    for test in tests:
        low, high = test["ci95"]
        print(f"{test['arm']:17} {test['outcome']:13} {test['mean_difference']:8.3f} [{low:.3f}, {high:.3f}]"
              f" p={test['p']:.4f} holm={test['p_holm']:.4f} {'EFFECT' if test['shown'] else 'not shown'}")


if __name__ == "__main__":
    main()
