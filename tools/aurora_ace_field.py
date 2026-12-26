#!/usr/bin/env python3
"""Local operator CLI for ACE existing-record field completion and revision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ace.core import ROOT, write_json
from ace.field_completion import compile_field_completion_query
from ace.simulation_evidence import compile_simulation_field_query
from ace.field_completion_runtime import (
    field_revision_commit,
    field_revision_preview,
    resolve_field_completion_query,
)

RUNTIME_ROOT = ROOT / "reports/ace/field_completions"


def _load_json(path: str) -> dict:
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise SystemExit(f"{path} must contain a JSON object")
    return value


def parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    p = argparse.ArgumentParser(description="ACE existing-record field completion operator")
    sub = p.add_subparsers(dest="command", required=True)

    compile_p = sub.add_parser("compile")
    compile_p.add_argument("--question", required=True)
    compile_p.add_argument("--context", required=True, help="JSON file: target_ref, updates, source_refs, basis, ...")
    compile_p.add_argument("--out-query", required=True)

    sim_p = sub.add_parser("from-simulation", help="compile a request whose source is a committed simulation run")
    sim_p.add_argument("--question", required=True)
    sim_p.add_argument("--artifact", required=True, help="run artifact under reports/simulation/")
    sim_p.add_argument("--target-ref", required=True, help="CanonRec record under canon/L2/entities/")
    sim_p.add_argument("--out-query", required=True)

    resolve_p = sub.add_parser("resolve")
    resolve_p.add_argument("--query", required=True)
    resolve_p.add_argument("--output-name", required=True)

    preview_p = sub.add_parser("preview")
    preview_p.add_argument("--output-name", required=True)
    preview_p.add_argument("--authority-ref", required=True)

    commit_p = sub.add_parser("commit")
    commit_p.add_argument("--output-name", required=True)
    commit_p.add_argument("--authority-ref", required=True)
    commit_p.add_argument("--authorization-token", required=True)
    commit_p.add_argument("--acknowledge-side-effects", action="store_true")
    commit_p.add_argument("--commit-message", default=None)
    return p


def main() -> None:
    """Run one field-completion CLI command."""
    args = parser().parse_args()
    RUNTIME_ROOT.mkdir(parents=True, exist_ok=True)
    if args.command == "compile":
        result = compile_field_completion_query(args.question, _load_json(args.context), root=ROOT)
        write_json(Path(args.out_query), result)
    elif args.command == "from-simulation":
        result = compile_simulation_field_query(args.question, args.artifact, args.target_ref, root=ROOT)
        write_json(Path(args.out_query), result)
    elif args.command == "resolve":
        output = (RUNTIME_ROOT / args.output_name).resolve()
        if output.parent != RUNTIME_ROOT.resolve():
            raise SystemExit("output-name escaped the field completion runtime root")
        result = resolve_field_completion_query(_load_json(args.query), output, root=ROOT)
    elif args.command == "preview":
        result = field_revision_preview(args.output_name, args.authority_ref, root=ROOT, runtime_root=RUNTIME_ROOT)
    else:
        result = field_revision_commit(
            args.output_name,
            args.authority_ref,
            args.authorization_token,
            args.acknowledge_side_effects,
            args.commit_message,
            root=ROOT,
            runtime_root=RUNTIME_ROOT,
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=str))


if __name__ == "__main__":
    main()
