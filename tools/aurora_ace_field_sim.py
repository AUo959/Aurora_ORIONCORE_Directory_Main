#!/usr/bin/env python3
"""Operator CLI for a bounded simulation run that settles open canon fields."""

# `plan` shows what a run would decide and writes nothing. `run` writes the
# determination artifact under reports/simulation/ for the operator to commit;
# `aurora_ace_field.py from-simulation` then cites it. A run is operator-only:
# it refuses inside an agent session, where no operator is present.

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from ace.core import ROOT, ACEError
from ace.simulation_field_producer import load_assignment, plan, produce

AGENT_MARKERS = ("CLAUDECODE", "CODEX_HOME", "CODEX_SANDBOX", "CODEX_CLI_PATH")


def _seed(text: str) -> int | str:
    """Accept an integer seed or a replay key."""
    return int(text) if text.lstrip("-").isdigit() else text


def parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    p = argparse.ArgumentParser(description="ACE simulation run that settles assigned open fields")
    sub = p.add_subparsers(dest="command", required=True)
    for name, text in (("plan", "show the determinations without writing"), ("run", "write the run artifact")):
        cmd = sub.add_parser(name, help=text)
        cmd.add_argument("--assignment", required=True, help="operator assignment JSON")
        cmd.add_argument("--seed", required=True, type=_seed)
    sub.choices["run"].add_argument("--operator", required=True, help="who ran it, e.g. ORION.ROLE.PILOT")
    return p


def agent_session() -> str | None:
    """Return the marker that shows an agent session is running this, if any."""
    return next((name for name in AGENT_MARKERS if os.environ.get(name)), None)


def main(argv: list[str] | None = None) -> int:
    """Run one CLI command."""
    args = parser().parse_args(argv)
    try:
        assignment = load_assignment(ROOT, Path(args.assignment))
        if args.command == "plan":
            result = plan(ROOT, assignment, args.seed)
        elif agent_session():
            print(f"refused: a simulation run is operator-only, and {agent_session()} is set", file=sys.stderr)
            return 2
        else:
            result = produce(ROOT, assignment, args.seed, args.operator)
    except ACEError as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
