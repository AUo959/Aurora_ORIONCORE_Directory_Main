"""Compare two ASM traces.jsonl shards across platforms."""

# Traces carry unrounded QSFE floats (aggregate belief means and variances, polarization,
# forecast probabilities). numpy's Generator.beta draws the QSFE population's epistemic
# profiles through the platform's libm, so a different platform (macOS arm64 against the
# Linux x86_64 seals) can move a draw by one unit in the last place. That changes the
# network hash and the last digits of the floats, while episodes and splits stay
# byte-identical. See reports/analysis/aurora_llm/ASM_TRACE_DETERMINISM_RECEIPT__2026-12-21.md.
#
# This tool says whether two shards are byte-identical, and if not, whether they are
# equivalent: same record count, same keys, same non-float values except the network hash,
# and every float within an absolute tolerance. Exit 0 when byte-identical or equivalent.

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Iterator, Sequence
from pathlib import Path
from typing import Any

DEFAULT_TOLERANCE = 1e-12
PLATFORM_FIELDS = frozenset({"/network/network_hash"})


def _leaves(value: Any, path: str = "") -> Iterator[tuple[str, Any]]:
    if isinstance(value, dict):
        yield (path + "{}", sorted(value))
        for key in sorted(value):
            yield from _leaves(value[key], f"{path}/{key}")
    elif isinstance(value, list):
        yield (path + "[]", len(value))
        for item in value:
            yield from _leaves(item, path + "[]")
    else:
        yield (path, value)


def _differs(left: Any, right: Any, tolerance: float) -> float | None:
    """Return None when equal, the absolute difference for two floats, or inf otherwise."""
    if left == right and type(left) is type(right):
        return None
    if isinstance(left, float) and isinstance(right, float):
        gap = abs(left - right)
        return gap if gap > tolerance else -gap
    return float("inf")


def _read(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _tally_record(x: Any, y: Any, tolerance: float, tally: dict[str, Any]) -> None:
    """Add one record pair's differences to the tally."""
    for (p, u), (q, v) in zip(_leaves(x), _leaves(y)):  # noqa: B905 - Python 3.9; structure checked per leaf
        if p != q:
            _bump(tally["mismatches"], "structure")
            return
        gap = _differs(u, v, tolerance)
        if gap is None:
            continue
        if p in PLATFORM_FIELDS:
            _bump(tally["platform_fields"], p)
        elif gap < 0:
            tally["max_float_gap"] = max(tally["max_float_gap"], -gap)
        else:
            _bump(tally["mismatches"], p)


def _bump(counts: dict[str, int], key: str) -> None:
    counts[key] = counts.get(key, 0) + 1


def _tally(a: list[dict[str, Any]], b: list[dict[str, Any]], tolerance: float) -> dict[str, Any]:
    """Count differences record by record: real mismatches, platform fields, and the largest tolerated gap."""
    tally: dict[str, Any] = {"mismatches": {}, "platform_fields": {}, "max_float_gap": 0.0}
    for x, y in zip(a, b):  # noqa: B905 - Python 3.9; lengths compared in compare()
        _tally_record(x, y, tolerance, tally)
    return tally


def compare(left: Path, right: Path, tolerance: float = DEFAULT_TOLERANCE) -> dict[str, Any]:
    """Compare two trace shards and return a JSON-ready report."""
    report: dict[str, Any] = {
        "left_sha256": _sha256(left),
        "right_sha256": _sha256(right),
        "tolerance": tolerance,
    }
    report["byte_identical"] = report["left_sha256"] == report["right_sha256"]
    a, b = _read(left), _read(right)
    report["records"] = [len(a), len(b)]
    tally = _tally(a, b, tolerance)
    report["max_float_gap_within_tolerance"] = tally["max_float_gap"]
    report["platform_field_differences"] = tally["platform_fields"]
    report["mismatches"] = tally["mismatches"]
    report["equivalent"] = report["byte_identical"] or (len(a) == len(b) and not tally["mismatches"])
    return report


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path, help="sealed traces.jsonl")
    parser.add_argument("right", type=Path, help="regenerated traces.jsonl")
    parser.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    args = parser.parse_args(argv)
    report = compare(args.left, args.right, args.tolerance)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["equivalent"] else 1


if __name__ == "__main__":
    sys.exit(main())
