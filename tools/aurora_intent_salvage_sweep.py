#!/usr/bin/env python3
"""Gamma intent sweep (slice S1): find intended work lost inside GitHub, read-only."""

# Models the ORD-1 Gamma Swarm (docs/AURORA_GAMMA_INTENT_SWEEP_SPEC_v0.1.md):
# narrow scan units report signals to a kernel that resolves successors, classifies,
# and ranks; a Janus gate keeps the run read-only and scrubbed. This slice ships
# three scan units:
#
# - G1 stale closure: closed by an inactivity bot, or ``not_planned`` with no comment.
# - G2 orphan PR: closed unmerged, and most added files are absent from the default branch.
# - G3 fold chain: "folded into / superseded by #N" followed to its terminal item;
#   flagged when the terminal item was itself closed without delivery.
#
# Two modes, both read-only against GitHub:
#
#     # 1. harvest a snapshot (GET requests through ``gh api`` only)
#     python3 tools/aurora_intent_salvage_sweep.py fetch --repo OWNER/NAME=/path/to/clone --out snap.json
#     # 2. analyze a snapshot deterministically
#     python3 tools/aurora_intent_salvage_sweep.py analyze snap.json --generated-at 2026-12-12T00:00:00Z
#
# Proposals only: the report never reopens, comments, labels, or writes the queue.
# Absence of implementation is not evidence of rejection, so the default
# disposition is ``investigate``.

from __future__ import annotations

import argparse
import json
import re
import subprocess  # nosec B404 -- fixed gh/git argv, read-only GET requests.
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

SCHEMA_VERSION = "gamma-intent-sweep/0.1"
REPORT_DIR = Path("reports/analysis")
REPORT_STEM = "intent_salvage_report_latest"
STALE_MARKERS = ("automatically archived due to inactivity", "automatically closed because it has not had")
STALE_BOTS = {"github-actions[bot]", "stale[bot]"}
ORPHAN_ABSENT_SHARE = 0.5
FOLD_PATTERN = re.compile(
    r"(?:folded into|successor[:*\s]*|superseded by|replaced by|consolidated into|closing in favou?r of)"
    r"[^#\n]{0,40}#(\d+)",
    re.IGNORECASE,
)
_SCRUB = [
    (re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"), "[email]"),
    (re.compile(r"(/Users/|/home/|C:\\Users\\)[^/\\\s]+"), r"\1[user]"),
    (re.compile(r"\b(sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,})\b"), "[redacted-key]"),
]
RANK_WEIGHTS = {"harm": 0.30, "intent": 0.25, "gap": 0.20, "repetition": 0.10, "age": 0.15}
RAW_FIELDS = {"state": "state", "state_reason": "state_reason", "title": "title", "created": "created_at",
              "closed": "closed_at"}
DEPENDENCY_BOTS = {"dependabot[bot]", "renovate[bot]"}
# A person can also title a real feature "Bump ...", so without a dependency
# bot the title must carry a deps prefix or name both versions.
BUMP_TITLE = re.compile(
    r"^(?:(?:\w+\()?deps[^:]*:\s*bump\s|(?:\w+(?:\([^)]*\))?:\s*)?bump\s.+\sfrom\s+\S*\d\S*\s+to\s+\S*\d)",
    re.IGNORECASE,
)
RESOLVES = r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?):?\s+(?:{full}|https://github\.com/{repo}/issues/){number}\b"
EXCLUSIONS_PATH = Path("catalog/gamma_sweep_exclusions.json")
HARM_WORDS = ("security", "sandbox", "secret", "auth", "vulnerab", "data loss", "integrity")


def scrub(text: Optional[str]) -> str:
    """Return text with e-mails, home-folder paths, and key-like tokens masked (Janus gate)."""
    value = text or ""
    for pattern, replacement in _SCRUB:
        value = pattern.sub(replacement, value)
    return value


def _comments_text(item: dict[str, Any]) -> str:
    return "\n".join(c.get("body") or "" for c in item.get("comments") or [])


def _key(repo: str, number: int) -> str:
    return f"{repo}#{number}"


@dataclass
class Exclusions:
    """Items verified delivered (key -> reason) and title patterns of automation output."""

    items: dict[str, str] = field(default_factory=dict)
    noise: list[re.Pattern] = field(default_factory=list)


# --- scan units ---------------------------------------------------------------------------


def g1_stale_closure(item: dict[str, Any]) -> Optional[dict[str, Any]]:
    """Return a G1 signal when an item was closed by inactivity automation or silently as not_planned."""
    text = _comments_text(item).lower()
    if any(marker in text for marker in STALE_MARKERS) or "stale" in (item.get("labels") or []):
        return {"unit": "G1", "kind": "stale_bot_closure", "detail": "closed by inactivity automation"}
    silent = item.get("state_reason") == "not_planned" and not item.get("comments")
    if silent and item.get("closed_by") in STALE_BOTS:
        return {"unit": "G1", "kind": "silent_not_planned", "detail": "not_planned by a bot with no comment"}
    return None


def g2_orphan_pr(item: dict[str, Any], default_files: set[str]) -> Optional[dict[str, Any]]:
    """Return a G2 signal when a closed-unmerged PR added files that the default branch lacks."""
    if not item.get("pr") or item.get("merged"):
        return None
    added = item.get("added_files") or []
    if not added:
        return None
    absent = sorted(path for path in added if path not in default_files)
    if len(absent) / len(added) < ORPHAN_ABSENT_SHARE:
        return None
    return {
        "unit": "G2",
        "kind": "orphan_pr",
        "detail": f"{len(absent)}/{len(added)} added files absent from default branch",
        "absent_files": absent[:20],
    }


def fold_target(item: dict[str, Any]) -> Optional[int]:
    """Return the last '#N' named by a fold/supersede phrase in the item's comments."""
    found = FOLD_PATTERN.findall(_comments_text(item))
    return int(found[-1]) if found else None


def g3_fold_chain(item: dict[str, Any], index: dict[str, dict[str, Any]], repo: str) -> Optional[dict[str, Any]]:
    """Follow fold pointers to the terminal item; signal when that terminal was not delivered."""
    chain = [item["n"]]
    current = item
    while (target := fold_target(current)) is not None and target not in chain:
        chain.append(target)
        current = index.get(_key(repo, target))
        if current is None:
            return {"unit": "G3", "kind": "fold_target_unknown", "chain": chain, "detail": "terminal not in snapshot"}
    if len(chain) == 1:
        return None
    if is_delivered(current) or current.get("state") == "open":
        return None
    return {"unit": "G3", "kind": "fold_terminal_undelivered", "chain": chain, "detail": "terminal closed undelivered"}


def folded_into_delivered(item: dict[str, Any], index: dict[str, dict[str, Any]], repo: str) -> bool:
    """Return True when the item's fold/supersede pointer names an item that was delivered."""
    target = fold_target(item)
    successor = index.get(_key(repo, target)) if target is not None else None
    return bool(successor) and is_delivered(successor)


# --- kernel -------------------------------------------------------------------------------


def is_delivered(item: dict[str, Any]) -> bool:
    """Return True when an item is merged, closed by a commit, or resolved by a merged PR (a mention is not enough)."""
    if item.get("pr"):
        return bool(item.get("merged"))
    return bool(item.get("closed_by_commit")) or any(
        x.get("merged") and x.get("resolves") for x in item.get("xrefs") or []
    )


def _classify(signals: list[dict[str, Any]], item: dict[str, Any]) -> str:
    kinds = {s["kind"] for s in signals}
    if "fold_terminal_undelivered" in kinds:
        return "lost_in_transition"
    if "orphan_pr" in kinds:
        return "orphaned"
    if is_delivered(item):
        return "successor"
    return "dormant" if kinds & {"stale_bot_closure", "silent_not_planned"} else "uncertain"


def _year(item: dict[str, Any]) -> int:
    return int((item.get("created") or "2025")[:4])


def _rank_components(item: dict[str, Any], repeats: int, newest_year: int) -> dict[str, float]:
    title = (item.get("title") or "").lower()
    return {
        "harm": 1.0 if any(word in title for word in HARM_WORDS) else 0.0,
        "intent": min(len(item.get("body") or "") / 3000.0, 1.0),
        "gap": 0.0 if is_delivered(item) else 1.0,
        "repetition": min((repeats - 1) / 3.0, 1.0),
        "age": max(0.0, 1.0 - (newest_year - _year(item)) / 3.0),
    }


def _rank(item: dict[str, Any], signals: list[dict[str, Any]], repeats: int, newest_year: int) -> dict[str, Any]:
    components = _rank_components(item, repeats, newest_year)
    score = round(sum(RANK_WEIGHTS[k] * v for k, v in components.items()), 4)
    return {"score": score, "components": {k: round(v, 4) for k, v in components.items()}, "signals": len(signals)}


def _title_key(item: dict[str, Any]) -> str:
    words = re.findall(r"[a-z0-9]+", (item.get("title") or "").lower())
    return " ".join(w for w in words if len(w) > 3)[:60]


def _signals_for(item: dict[str, Any], repo_data: dict[str, Any], index: dict[str, dict[str, Any]], repo: str):
    files = set(repo_data.get("default_branch_files") or [])
    found = [g1_stale_closure(item), g2_orphan_pr(item, files), g3_fold_chain(item, index, repo)]
    return [signal for signal in found if signal]


def _candidate(repo: str, item: dict[str, Any], signals: list[dict[str, Any]], rank: dict[str, Any]) -> dict:
    return {
        "key": _key(repo, item["n"]),
        "repo": repo,
        "number": item["n"],
        "type": "pull_request" if item.get("pr") else "issue",
        "title": scrub(item.get("title")),
        "closed_at": item.get("closed"),
        "relationship": _classify(signals, item),
        "disposition": "investigate",
        "signals": signals,
        "rank": rank,
    }


def is_dependency_bump(item: dict[str, Any]) -> bool:
    """Return True for dependency-bot version bumps, whose supersede chains are routine, not lost intent."""
    users = {c.get("user") for c in item.get("comments") or []} | {item.get("closed_by")}
    return bool(users & DEPENDENCY_BOTS) or bool(BUMP_TITLE.match(item.get("title") or ""))


def is_automation_output(item: dict[str, Any], noise: list[re.Pattern]) -> bool:
    """Return True when the title matches a catalogued automation-output pattern (weekly reports, queue bots)."""
    return any(pattern.search(item.get("title") or "") for pattern in noise)


def _in_scope(repo: str, item: dict[str, Any], exclusions: "Exclusions") -> bool:
    if item.get("state") != "closed" or _key(repo, item["n"]) in exclusions.items:
        return False
    return not (is_dependency_bump(item) or is_automation_output(item, exclusions.noise))


def _scored(repo: str, item: dict[str, Any], signals: list[dict[str, Any]], repeats: Counter, newest: int) -> dict:
    return _candidate(repo, item, signals, _rank(item, signals, repeats[_title_key(item)], newest))


def _signalled(repo: str, repo_data: dict[str, Any], index: dict[str, dict[str, Any]], items: list) -> list:
    pending = [item for item in items if not (is_delivered(item) or folded_into_delivered(item, index, repo))]
    found = [(item, _signals_for(item, repo_data, index, repo)) for item in pending]
    return [(item, signals) for item, signals in found if signals]


def _repo_candidates(repo: str, repo_data: dict[str, Any], newest_year: int, exclusions: "Exclusions") -> list:
    all_items = repo_data.get("items") or []
    items = [i for i in all_items if _in_scope(repo, i, exclusions)]
    index = {_key(repo, i["n"]): i for i in all_items}
    repeats = Counter(_title_key(item) for item in items)
    found = _signalled(repo, repo_data, index, items)
    return [_scored(repo, item, signals, repeats, newest_year) for item, signals in found]


def _newest_year(snapshot: dict[str, Any]) -> int:
    years = [
        _year(item)
        for repo in snapshot.get("repos", {}).values()
        for item in repo.get("items") or []
    ]
    return max(years, default=2025)


def _closed_items(snapshot: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    repos = snapshot.get("repos", {})
    return [(r, i) for r in sorted(repos) for i in repos[r].get("items") or [] if i.get("state") == "closed"]


def _filter_counts(snapshot: dict[str, Any], exclusions: "Exclusions") -> dict[str, int]:
    closed = _closed_items(snapshot)
    tests = {
        "excluded_verified": lambda r, i: _key(r, i["n"]) in exclusions.items,
        "dependency_bumps": lambda _, i: is_dependency_bump(i),
        "automation_output": lambda _, i: is_automation_output(i, exclusions.noise),
        "delivered": lambda _, i: is_delivered(i),
    }
    counts = {name: sum(1 for r, i in closed if test(r, i)) for name, test in tests.items()}
    return {"closed_items": len(closed), **counts}


def sweep(snapshot: dict[str, Any], generated_at: str, exclusions: Optional["Exclusions"] = None) -> dict:
    """Run G1-G3 over a snapshot and return the ranked, read-only report."""
    exclusions = exclusions or Exclusions()
    newest = _newest_year(snapshot)
    candidates = []
    for repo in sorted(snapshot.get("repos", {})):
        candidates += _repo_candidates(repo, snapshot["repos"][repo], newest, exclusions)
    candidates.sort(key=lambda c: (-c["rank"]["score"], c["repo"], c["number"]))
    counts: dict[str, int] = {}
    for candidate in candidates:
        for signal in candidate["signals"]:
            counts[signal["unit"]] = counts.get(signal["unit"], 0) + 1
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "read_only": True,
        "mutation_performed": False,
        "operating_label": "Olivia Nguyen (QA & Continuity Auditor), non-canon",
        "units": ["G1", "G2", "G3"],
        "ranking_weights": RANK_WEIGHTS,
        "signal_counts": dict(sorted(counts.items())),
        "filtered": _filter_counts(snapshot, exclusions),
        "candidate_count": len(candidates),
        "candidates": candidates,
    }


# --- report rendering ---------------------------------------------------------------------


def render_markdown(report: dict[str, Any], limit: int = 50) -> str:
    """Render the report's top candidates as a Markdown table."""
    lines = [
        "# Gamma intent sweep report",
        "",
        f"Generated {report['generated_at']}. Read-only; every candidate is a proposal (`investigate`).",
        f"Units: {', '.join(report['units'])}. Signals: {report['signal_counts']}. "
        f"Candidates: {report['candidate_count']}.",
        "",
        "| Rank | Item | Type | Relationship | Signals | Score | Title |",
        "|---:|---|---|---|---|---:|---|",
    ]
    for position, candidate in enumerate(report["candidates"][:limit], start=1):
        units = ", ".join(sorted({s["unit"] for s in candidate["signals"]}))
        title = candidate["title"].replace("|", "\\|")
        lines.append(
            f"| {position} | {candidate['key']} | {candidate['type']} | {candidate['relationship']} | "
            f"{units} | {candidate['rank']['score']} | {title} |"
        )
    return "\n".join(lines) + "\n"


# --- fetch (read-only GitHub harvest) -----------------------------------------------------


def _gh_json(path: str) -> Any:
    result = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True)  # nosec B603 B607
    return json.loads(result.stdout or "null")


def _gh_pages(path: str) -> Iterable[Any]:
    joiner = "&" if "?" in path else "?"
    page = 1
    while True:
        batch = _gh_json(f"{path}{joiner}per_page=100&page={page}") or []
        yield from batch
        if len(batch) < 100:
            return
        page += 1


def pr_resolves(pull: dict[str, Any], full: str, number: int) -> bool:
    """Return True when the PR's title or body says it closes the issue, in GitHub's own keywords."""
    repo = re.escape(full)
    same_repo = str(pull.get("repository_url") or "").lower().endswith(f"/repos/{full}".lower())
    prefix = f"(?:{repo})?#" if same_repo else f"{repo}#"
    text = f"{pull.get('title') or ''}\n{pull.get('body') or ''}"
    return bool(re.search(RESOLVES.format(full=prefix, repo=repo, number=number), text, re.IGNORECASE))


def _xrefs(full: str, number: int) -> list[dict[str, Any]]:
    out = []
    for event in _gh_pages(f"repos/{full}/issues/{number}/timeline"):
        source = (event.get("source") or {}).get("issue") or {}
        if event.get("event") == "cross-referenced" and source.get("pull_request"):
            merged = bool(source["pull_request"].get("merged_at"))
            resolves = pr_resolves(source, full, number)
            out.append({"n": source.get("number"), "pr": True, "merged": merged, "resolves": resolves})
    return out


def _closed_by(full: str, number: int) -> tuple[Optional[str], bool]:
    closers = [e for e in _gh_pages(f"repos/{full}/issues/{number}/events") if e.get("event") == "closed"]
    if not closers:
        return None, False
    return (closers[-1].get("actor") or {}).get("login"), bool(closers[-1].get("commit_id"))


def _comments(full: str, number: int) -> list[dict[str, Any]]:
    pages = _gh_pages(f"repos/{full}/issues/{number}/comments")
    return [{"user": (c.get("user") or {}).get("login"), "body": c.get("body") or ""} for c in pages]


def _pr_fields(full: str, raw: dict[str, Any]) -> dict[str, Any]:
    files = _gh_pages(f"repos/{full}/pulls/{raw['number']}/files")
    return {
        "merged": bool((raw.get("pull_request") or {}).get("merged_at")),
        "added_files": sorted(f["filename"] for f in files if f.get("status") == "added"),
    }


def _fetch_item(full: str, raw: dict[str, Any]) -> dict[str, Any]:
    number = raw["number"]
    is_pr = "pull_request" in raw
    closed_by, by_commit = _closed_by(full, number)
    item = {key: raw.get(src) for key, src in RAW_FIELDS.items()}
    item.update(
        n=number,
        pr=is_pr,
        body=raw.get("body") or "",
        labels=sorted(label.get("name") for label in raw.get("labels") or []),
        closed_by=closed_by,
        closed_by_commit=by_commit,
        comments=_comments(full, number),
    )
    item.update(_pr_fields(full, raw) if is_pr else {"xrefs": _xrefs(full, number)})
    return item


def _default_files(clone: Path) -> list[str]:
    listing = subprocess.run(  # nosec B603 B607 -- static git argv; the clone is passed as cwd.
        ["git", "ls-tree", "-r", "--name-only", "HEAD"], cwd=clone, capture_output=True, text=True, check=True
    )
    return sorted(listing.stdout.split())


def fetch_snapshot(repos: dict[str, Path]) -> dict[str, Any]:
    """Harvest closed issues/PRs for each OWNER/NAME into a snapshot (GET requests only)."""
    snapshot: dict[str, Any] = {"schema_version": SCHEMA_VERSION, "repos": {}}
    for full, clone in sorted(repos.items()):
        raws = _gh_pages(f"repos/{full}/issues?state=closed")
        snapshot["repos"][full.split("/")[-1]] = {
            "default_branch_files": _default_files(clone),
            "items": [_fetch_item(full, raw) for raw in raws],
        }
    return snapshot


# --- CLI ----------------------------------------------------------------------------------


def _parse_repo_args(values: list[str]) -> dict[str, Path]:
    repos = {}
    for value in values:
        full, _, clone = value.partition("=")
        if not clone:
            raise SystemExit(f"--repo needs OWNER/NAME=/path/to/clone, got {value!r}")
        repos[full] = Path(clone)
    return repos


def _cmd_fetch(args: argparse.Namespace) -> int:
    snapshot = fetch_snapshot(_parse_repo_args(args.repo))
    Path(args.out).write_text(json.dumps(snapshot, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0


def load_exclusions(path: Path) -> Exclusions:
    """Load verified-delivered items and automation-output title patterns; empty when the file is absent."""
    if not path.is_file():
        return Exclusions()
    data = json.loads(path.read_text(encoding="utf-8"))
    items = {entry["key"]: entry.get("reason", "") for entry in data.get("entries") or []}
    noise = [re.compile(entry["pattern"]) for entry in data.get("noise_title_patterns") or []]
    return Exclusions(items, noise)


def _cmd_analyze(args: argparse.Namespace) -> int:
    snapshot = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
    report = sweep(snapshot, args.generated_at, load_exclusions(Path(args.exclusions)))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{REPORT_STEM}.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", "utf-8")
    (out_dir / f"{REPORT_STEM}.md").write_text(render_markdown(report), "utf-8")
    print(f"{report['candidate_count']} candidates; signals {report['signal_counts']} -> {out_dir}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description="Gamma intent sweep (S1: G1-G3), read-only")
    sub = parser.add_subparsers(dest="command", required=True)
    fetch = sub.add_parser("fetch", help="Harvest a snapshot through read-only gh api GETs")
    fetch.add_argument("--repo", action="append", required=True, help="OWNER/NAME=/path/to/local/clone")
    fetch.add_argument("--out", required=True)
    fetch.set_defaults(handler=_cmd_fetch)
    analyze = sub.add_parser("analyze", help="Analyze a snapshot and write the report")
    analyze.add_argument("snapshot")
    analyze.add_argument("--generated-at", required=True, help="ISO timestamp recorded in the report")
    analyze.add_argument("--out-dir", default=str(REPORT_DIR))
    analyze.add_argument("--exclusions", default=str(EXCLUSIONS_PATH), help="JSON of items verified delivered")
    analyze.set_defaults(handler=_cmd_analyze)
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    """Run the CLI and return an exit code."""
    args = build_parser().parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    sys.exit(main())
