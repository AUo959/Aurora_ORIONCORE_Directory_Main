#!/usr/bin/env python3
"""Resolve an Orion Station (L1) referent through Aurora's read-only L1 path."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from aurora_l1 import resolve_l1  # noqa: E402
from aurora_l1.resolve import shareable_liora  # noqa: E402

DEFAULT_CANONREC = ROOT / "GUMAS_SIM_2.5" / "CanonRec"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--liora", action="store_true", help="Shareable Liora questions only, no archive access")
    parser.add_argument("query", help="L1 name, alias or ref, for example 'Aurora' or ORION.ENTITY.0020")
    parser.add_argument("--canonrec", type=Path, default=DEFAULT_CANONREC, help="CanonRec checkout to read")
    parser.add_argument("--out", type=Path, help="write the receipt JSON here instead of stdout")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Resolve the query, print or write the receipt, and return an exit code."""
    args = parse_args(argv)
    if args.liora:
        print(json.dumps(shareable_liora(), ensure_ascii=False))
        return 0
    if not (args.canonrec / "canon" / "L1").is_dir():
        print(f"CanonRec L1 canon not found under {args.canonrec}", file=sys.stderr)
        return 2
    receipt = resolve_l1(args.query, args.canonrec)
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0 if receipt["status"] == "RETRIEVED_L1" else 1


if __name__ == "__main__":
    raise SystemExit(main())
