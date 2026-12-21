"""Compare two ASM traces.jsonl shards across platforms.

Traces carry unrounded QSFE floats (aggregate belief means and variances, polarization,
forecast probabilities). numpy's Generator.beta draws the QSFE population's epistemic
profiles through the platform's libm, so a different platform (macOS arm64 against the
Linux x86_64 seals) can move a draw by one unit in the last place. That changes the
network hash and the last digits of the floats, while episodes and splits stay
byte-identical. See reports/analysis/aurora_llm/ASM_TRACE_DETERMINISM_RECEIPT__2026-12-21.md.

This tool says whether two shards are byte-identical, and if not, whether they are
equivalent: same record count, same keys, same non-float values except the network hash,
and every float within an absolute tolerance. Exit 0 when byte-identical or equivalent.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple

DEFAULT_TOLERANCE = 1e-12
PLATFORM_FIELDS = frozenset({"/network/network_hash"})


def _leaves(value: Any, path: str = "") -> Iterator[Tuple[str, Any]]:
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


def _differs(left: Any, right: Any, tolerance: float) -> Optional[float]:
    """Return None when equal, the absolute difference for two floats, or inf otherwise."""
    if left == right and type(left) is type(right):
        return None
    if isinstance(left, float) and isinstance(right, float):
        gap = abs(left - right)
        return gap if gap > tolerance else -gap
    return float("inf")


def _read(path: Path) -> List[Dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare(left: Path, right: Path, tolerance: float = DEFAULT_TOLERANCE) -> Dict[str, Any]:
    """Compare two trace shards and return a JSON-ready report."""
    report: Dict[str, Any] = {
        "left_sha256": _sha256(left),
        "right_sha256": _sha256(right),
        "tolerance": tolerance,
    }
    report["byte_identical"] = report["left_sha256"] == report["right_sha256"]
    a, b = _read(left), _read(right)
    report["records"] = [len(a), len(b)]
    mismatches: Dict[str, int] = {}
    platform_fields: Dict[str, int] = {}
    max_float_gap = 0.0
    for x, y in zip(a, b):
        for (p, u), (q, v) in zip(_leaves(x), _leaves(y)):
            if p != q:
                mismatches["structure"] = mismatches.get("structure", 0) + 1
                break
            gap = _differs(u, v, tolerance)
            if gap is None:
                continue
            if p in PLATFORM_FIELDS:
                platform_fields[p] = platform_fields.get(p, 0) + 1
            elif gap < 0:
                max_float_gap = max(max_float_gap, -gap)
            else:
                mismatches[p] = mismatches.get(p, 0) + 1
    report["max_float_gap_within_tolerance"] = max_float_gap
    report["platform_field_differences"] = platform_fields
    report["mismatches"] = mismatches
    report["equivalent"] = report["byte_identical"] or (len(a) == len(b) and not mismatches)
    return report


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("left", type=Path, help="sealed traces.jsonl")
    parser.add_argument("right", type=Path, help="regenerated traces.jsonl")
    parser.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE)
    args = parser.parse_args(argv)
    report = compare(args.left, args.right, args.tolerance)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["equivalent"] else 1


if __name__ == "__main__":
    sys.exit(main())
