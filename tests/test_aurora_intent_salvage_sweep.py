"""Gamma intent sweep S1 finds lost intent read-only and deterministically (ORIONCORE spec v0.1)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import aurora_intent_salvage_sweep as sweep_tool  # noqa: E402

FIXTURE = REPO_ROOT / "tests" / "fixtures" / "gamma_intent_sweep" / "snapshot_sample.json"
STAMP = "2026-12-12T00:00:00Z"


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


def _report() -> dict:
    return sweep_tool.sweep(json.loads(FIXTURE.read_text(encoding="utf-8")), STAMP)


def _by_number(report: dict) -> dict:
    return {c["number"]: c for c in report["candidates"]}


def test_stale_bot_closure_is_flagged_as_dormant() -> None:
    """Flag an inactivity-bot closure with G1 and classify it dormant."""
    candidate = _by_number(_report())[10]
    _expect([s["unit"] for s in candidate["signals"]] == ["G1"], f"signals {candidate['signals']}")
    _expect(candidate["relationship"] == "dormant", candidate["relationship"])


def test_orphan_pr_lists_absent_files() -> None:
    """Flag an unmerged PR whose added files are missing from the default branch."""
    candidate = _by_number(_report())[11]
    g2 = [s for s in candidate["signals"] if s["unit"] == "G2"]
    _expect(len(g2) == 1, f"signals {candidate['signals']}")
    _expect(g2[0]["absent_files"] == ["src/contract.py", "tests/test_contract.py"], str(g2[0]))
    _expect(candidate["relationship"] == "orphaned", candidate["relationship"])


def test_fold_chain_to_undelivered_terminal() -> None:
    """Follow 'folded into #13' and flag the chain when #13 closed undelivered."""
    candidate = _by_number(_report())[12]
    g3 = [s for s in candidate["signals"] if s["unit"] == "G3"]
    _expect(g3 and g3[0]["chain"] == [12, 13], f"signals {candidate['signals']}")
    _expect(candidate["relationship"] == "lost_in_transition", candidate["relationship"])


def test_delivered_merged_and_open_items_are_not_candidates() -> None:
    """Skip items closed by a commit, merged PRs, and open items."""
    numbers = set(_by_number(_report()))
    _expect(not numbers & {14, 15, 16}, f"unexpected candidates {sorted(numbers)}")


def test_report_is_read_only_proposals() -> None:
    """Mark the report read-only and every candidate as investigate."""
    report = _report()
    _expect(report["read_only"] and not report["mutation_performed"], "report must be read-only")
    dispositions = {c["disposition"] for c in report["candidates"]}
    _expect(dispositions == {"investigate"}, f"dispositions {dispositions}")


def test_report_is_deterministic_and_ranked() -> None:
    """Produce identical output on repeat runs, sorted by descending score."""
    first, second = _report(), _report()
    _expect(json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True), "non-deterministic output")
    scores = [c["rank"]["score"] for c in first["candidates"]]
    _expect(scores == sorted(scores, reverse=True), f"scores {scores}")
    _expect(first["candidates"][0]["number"] == 10, "harm-word sandbox item should rank first")


def test_scrub_masks_email_home_path_and_keys() -> None:
    """Mask e-mails, home-folder user names, and key-like tokens."""
    text = "mail a@b.io at /Users/jdoe/dev key AKIA" + "ABCDEFGHIJKLMNOP"
    cleaned = sweep_tool.scrub(text)
    _expect("a@b.io" not in cleaned and "jdoe" not in cleaned and "AKIA" not in cleaned, cleaned)
    _expect("/Users/[user]" in cleaned, cleaned)


def test_cli_analyze_writes_json_and_markdown(tmp_path: Path) -> None:
    """Write both report files through the analyze subcommand."""
    code = sweep_tool.main(["analyze", str(FIXTURE), "--generated-at", STAMP, "--out-dir", str(tmp_path)])
    _expect(code == 0, f"exit {code}")
    report = json.loads((tmp_path / "intent_salvage_report_latest.json").read_text(encoding="utf-8"))
    _expect(report["candidate_count"] == 3, f"count {report['candidate_count']}")
    markdown = (tmp_path / "intent_salvage_report_latest.md").read_text(encoding="utf-8")
    _expect("demo#10" in markdown and "investigate" in markdown, markdown[:200])


def test_dependency_bumps_are_filtered_and_counted() -> None:
    """Skip dependency-bot bump chains and report how many were filtered."""
    report = _report()
    _expect(17 not in _by_number(report), "dependabot bump must not be a candidate")
    _expect(report["filtered"]["dependency_bumps"] == 1, f"filtered {report['filtered']}")


@pytest.mark.parametrize("title, is_bump", [
    ("Bump numpy from 1.26.4 to 2.0.0", True),
    ("build: bump actions/checkout from v4 to v5", True),
    ("chore(deps): bump the minor group with 3 updates", True),
    ("Bump maps to the new coordinate system", False),
    ("Bump crew capacity from draft to canon", False),
])
def test_bump_title_needs_a_dependency_shape(title: str, is_bump: bool) -> None:
    """Keep a person's own "Bump ..." feature in the sweep."""
    _expect(sweep_tool.is_dependency_bump({"title": title}) is is_bump, title)


@pytest.mark.parametrize("body, home, resolves", [
    ("Fixes #41", "o/r", True),
    ("Closes: https://github.com/o/r/issues/41", "o/other", True),
    ("resolves o/r#41", "o/other", True),
    ("Fixes #41", "o/other", False),
    ("Related to #41", "o/r", False),
    ("Fixes #410", "o/r", False),
])
def test_only_a_resolving_pr_counts_as_delivery(body: str, home: str, resolves: bool) -> None:
    """Treat a merged PR that only mentions the issue as no delivery."""
    pull = {"title": "x", "body": body, "repository_url": f"https://api.github.com/repos/{home}"}
    got = sweep_tool.pr_resolves(pull, "o/r", 41)
    _expect(got is resolves, body)
    _expect(sweep_tool.is_delivered({"xrefs": [{"merged": True, "resolves": got}]}) is resolves, body)


def test_exclusions_skip_verified_delivered_items(tmp_path: Path) -> None:
    """Skip items listed in the exclusions file and count them."""
    path = tmp_path / "exclusions.json"
    path.write_text(json.dumps({"entries": [{"key": "demo#10", "reason": "fixture"}]}), encoding="utf-8")
    exclusions = sweep_tool.load_exclusions(path)
    report = sweep_tool.sweep(json.loads(FIXTURE.read_text(encoding="utf-8")), STAMP, exclusions)
    _expect(10 not in _by_number(report), "excluded item must not be a candidate")
    _expect(report["filtered"]["excluded_verified"] == 1, f"filtered {report['filtered']}")
    empty = sweep_tool.load_exclusions(tmp_path / "missing.json")
    _expect(not empty.items and not empty.noise, "missing file must mean no exclusions")


def test_repo_exclusions_catalog_is_well_formed() -> None:
    """Keep every committed exclusion keyed repo#n with evidence."""
    entries = json.loads((REPO_ROOT / "catalog" / "gamma_sweep_exclusions.json").read_text(encoding="utf-8"))["entries"]
    bad = [e for e in entries if "#" not in e["key"] or not e.get("reason") or not e.get("source")]
    _expect(entries and not bad, f"malformed entries {bad}")


def test_noise_title_patterns_filter_automation_output(tmp_path: Path) -> None:
    """Skip items whose titles match a catalogued automation-output pattern."""
    path = tmp_path / "exclusions.json"
    path.write_text(json.dumps({"noise_title_patterns": [{"pattern": "^Sandbox isolation"}]}), encoding="utf-8")
    report = sweep_tool.sweep(json.loads(FIXTURE.read_text(encoding="utf-8")), STAMP, sweep_tool.load_exclusions(path))
    _expect(10 not in _by_number(report), "automation-output item must not be a candidate")
    _expect(report["filtered"]["automation_output"] == 1, f"filtered {report['filtered']}")
