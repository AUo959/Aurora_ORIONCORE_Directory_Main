"""Run from a participating checkout using the trusted ORIONCORE tools path."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import yaml

if __package__:
    from . import ocp, orion_claims
else:
    import ocp
    import orion_claims


def discover(directory):
    for base in (directory, *directory.parents):
        if (base / ocp.DISCOVERY).is_file():
            return base
        if (base / ".git").exists():
            break
    raise ValueError("no entry pointer in this checkout")


def orient(root, base, offline, ledger):
    registered, validator, templates = ocp.inputs(root)
    pointer = json.loads(ocp.read(base, ocp.DISCOVERY))
    if not validator.is_valid(pointer) or pointer["repository"] not in registered:
        raise ValueError("invalid pointer or unregistered repository")
    name = pointer["repository"]
    row = registered[name]
    route = pointer["control_plane"]
    queue = json.loads(ocp.read(root, route["session_state"]))
    aliases = {name, name.split("/")[1], row["name"]}
    if name == ocp.CONTROL:
        aliases.add("root")
    tasks = [{k: item.get(k) for k in ("id", "status", "priority", "next_action")}
             for item in queue["task_queue"] if item.get("repo") in aliases]
    result = dict(repository=name, authority=ocp.CONTROL, route=route,
                  topology=(row.get("constellation") or {}).get("topology_role"),
                  entry_findings=ocp.inspect(base, name, row, validator, templates),
                  queue_scope="local ORIONCORE snapshot", tasks=tasks,
                  review_urls=[f"https://github.com/{r}/pulls" for r in
                               dict.fromkeys((ocp.CONTROL, name))],
                  active_task=(queue.get("active_task") or {}).get("id"),
                  claims_status="offline", claims=None,
                  next_step="Check live PRs, local claims and current authority before editing.")
    if not offline:
        try:
            head, state = ledger.read()
            now = int(time.time())
            claims = {}
            for key, rec in state["records"].items():
                if rec["repository"] == name:
                    status = "closed" if rec["closed"] else (
                        "expired" if rec["expires"] <= now else "active")
                    claims[key] = dict(rec, status=status)
            result.update(claims_status="observed" if head else "uninitialized",
                          ledger_revision=head, claims=claims)
        except (ValueError, OSError, KeyError, TypeError, subprocess.TimeoutExpired):
            result.update(claims_status="unavailable")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("orient").add_argument("--offline", action="store_true")
    for action in ("claim", "renew", "handoff"):
        cmd = commands.add_parser(action)
        cmd.add_argument("--actor", required=True)
        cmd.add_argument("--publish", action="store_true", required=True,
                         help="publish metadata to the public ORIONCORE claims branch")
        if action == "claim":
            cmd.add_argument("--task", required=True)
            cmd.add_argument("--paths", nargs="+", required=True)
        else:
            cmd.add_argument("--id", required=True)
        if action == "handoff":
            cmd.add_argument("--note", required=True)
        else:
            cmd.add_argument("--minutes", type=int, default=60)
    args = parser.parse_args()
    try:
        base = discover(args.checkout.resolve())
        ledger = orion_claims.Ledger(ocp.ROOT)
        writing = args.action != "orient"
        report = orient(ocp.ROOT, base, writing or args.offline, ledger)
        if writing:
            if report["entry_findings"]:
                raise ValueError("resolve entry findings before publishing")
            options = {}
            if args.action == "claim":
                checkout = orion_claims.Ledger(base)
                origin = checkout.git("remote", "get-url", "origin").removesuffix(".git")
                repo = report["repository"]
                if origin not in ("https://github.com/" + repo, "git@github.com:" + repo):
                    raise ValueError("origin does not match the registered repository")
                options.update(task=args.task, paths=args.paths,
                               revision=checkout.git("rev-parse", "HEAD"))
            if args.action == "handoff":
                options["note"] = args.note
            else:
                options["minutes"] = args.minutes
            report = ledger.change(args.action, report["repository"], args.actor,
                                   getattr(args, "id", None), **options)
        print(json.dumps(report, indent=2, sort_keys=True))
        return int(report.get("claims_status") == "unavailable")
    except (OSError, KeyError, TypeError, ValueError, subprocess.TimeoutExpired,
            yaml.YAMLError) as error:
        print(f"orion: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
