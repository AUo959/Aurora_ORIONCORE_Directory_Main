"""Analyze the fire-hold battles exactly as METHODS.md declares."""
import argparse
import collections
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "gumas_p3_p6_multiseed_20261226"))
import analyze  # noqa: E402

PAIRS = (("new_rule", "always_hold"), ("new_rule", "no_boarding"), ("always_hold", "no_boarding"))


def compare(arms, arm, reference, rng):
    """Return the paired loyalist-victory comparison of two arms."""
    win = analyze.OUTCOMES["loyalist_win"]
    seeds = sorted(set(arms[arm]) & set(arms[reference]))
    diffs = [win(arms[arm][s]) - win(arms[reference][s]) for s in seeds]
    return {
        "arm": arm, "reference": reference, "pairs": len(seeds), "gained": diffs.count(1),
        "lost": diffs.count(-1), "mean_difference": statistics.fmean(diffs),
        "ci95": analyze.interval(diffs, rng), "mcnemar_p": analyze.mcnemar(diffs),
    }


def main():
    """Read the battle rows and write the summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("battles", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    arms = collections.defaultdict(dict)
    for row in map(json.loads, args.battles.read_text().splitlines()):
        arms[row["arm"]][row["seed_index"]] = row
    rng = random.Random(20261226)  # noqa: S311 # nosec B311 - reproducible resampling, not security
    summary = {
        "comparisons": [compare(arms, arm, reference, rng) for arm, reference in PAIRS],
        "arms": {
            name: {**analyze.describe(list(rows.values())),
                   "battles_with_a_hold": sum(r["hold_steps"] > 0 for r in rows.values()),
                   "failed": sum(not r["terminated"] for r in rows.values())}
            for name, rows in sorted(arms.items())
        },
    }
    args.out.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
