#!/usr/bin/env python3
"""Turn a finished analysis on a watch into a finding, by rerunning the watch's galaxy with one thing changed."""

# The watches give a crew member an "analysis cell" when the galaxy does something notable, and used to record only
# that the cell was COMPLETE. Here the person who finished it asks what made the event likely, picks one possible
# cause, and runs copies of the same galaxy from shortly before the event, with and without that cause raised. Both
# arms share their dice, so the only difference between them is the change.
#
# The five records (question, plan, run_started, run_ended, finding) use the field names of the ORI-R03 research
# contract proposed in CloudBank #1954, so that they can move there once it lands. Everything here is STAGING: it
# changes no galaxy, no canon and no crew file, and authorizes nothing. The engine is the plain one the watches run,
# without the June 2026 mechanics.

from __future__ import annotations

import copy
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

NOTABLE = ("STATE_FRAGMENTATION", "CIVIL_WAR_ONSET", "REBELLION_ONSET")  # gravest first
PLAIN = {
    "STATE_FRAGMENTATION": "break apart",
    "CIVIL_WAR_ONSET": "fall into civil war",
    "REBELLION_ONSET": "see a new uprising",
}
TURNS_BEFORE = 2
HORIZON = 6
# 256 pairs put the standard error near 0.03, so that the smallest difference below can be told from chance. The first
# trial watch used 64, which could not do that.
COPIES = 256
RAISED_BY = 0.2
# Fixed before the first trial watch and not changed since. A smaller or noisier difference stays unresolved, which
# is not the same as "no effect".
SMALLEST_DIFFERENCE = 0.10
STANDARD_ERRORS = 3.0


def _raise(holder: Any, field: str) -> None:
    setattr(holder, field, min(1.0, getattr(holder, field) + RAISED_BY))


def _leader(engine: Any, faction: str) -> Any:
    state = engine.get_state()
    return state.leaders[state.factions[faction].leader_id]


# Population hardship is not offered: the engine recomputes it every turn, so changing it once would always look
# harmless and would give a false "unresolved".
CAUSES: Dict[str, Tuple[str, Callable[[Any, str], None]]] = {
    "legitimacy": ("the leader's public legitimacy", lambda e, f: _raise(_leader(e, f), "public_legitimacy")),
    "control": ("the leader's grip on institutions", lambda e, f: _raise(_leader(e, f), "institutional_control")),
    "watchfulness": ("the state's counter-intelligence", lambda e, f: _raise(
        e._v3_state.intel_networks[f], "counter_intel_strength")),  # noqa: SLF001 - a private copy
}


class ReplayMismatch(RuntimeError):
    """The rebuilt galaxy is not the one the crew watched."""


def _events(result: Any) -> List[Tuple[str, str]]:
    return [(event.get("type", ""), event.get("faction_id", "")) for event in result.v3_result.v3_events]


def rebuild(engine_dir: str, seed: int, log: List[Dict[str, Any]]) -> Tuple[List[Any], List[List[Tuple[str, str]]]]:
    """Replay the watch and return the galaxy before each turn and each turn's events, or raise ReplayMismatch."""
    if engine_dir not in sys.path:
        sys.path.insert(0, engine_dir)
    from engine_advanced import GUMASAdvancedEngine

    engine = GUMASAdvancedEngine(seed=seed)
    engine.init_scenario()
    before, events = [], []
    for entry in log:
        before.append(copy.deepcopy(engine))
        result = engine.step()
        told = result.to_dict()
        if any(told[key] != entry[key] for key in ("turn", "stability_index", "risk_index")):
            raise ReplayMismatch(f"turn {entry['turn']} does not replay")
        events.append(_events(result))
    return before, events


def pick_event(events: List[List[Tuple[str, str]]], last_turn: int) -> Optional[Tuple[int, str, str]]:
    """Return the turn index, type and faction of the latest turn's gravest notable event, up to last_turn."""
    for index in range(min(last_turn, len(events)) - 1, -1, -1):
        for kind in NOTABLE:
            factions = [faction for seen, faction in events[index] if seen == kind]
            if factions:
                return index, kind, factions[0]
    return None


def pick_cause(own_findings: List[Dict[str, Any]]) -> str:
    """Return the cause this person has tested least, so what they already did shapes what they ask next."""
    tested = [finding["cause"] for finding in own_findings]
    return min(CAUSES, key=tested.count)


def _happens(start: Any, dice: str, kind: str, faction: str, cause: Optional[str]) -> int:
    twin = copy.deepcopy(start)
    twin._rng.seed(dice)  # noqa: SLF001 - a private copy
    if cause:
        CAUSES[cause][1](twin, faction)
    return int(any((kind, faction) in _events(twin.step()) for _ in range(HORIZON)))


def compare(
    start: Any, label: str, kind: str, faction: str, cause: Optional[str], copies: int = COPIES
) -> Dict[str, Any]:
    """Return how often the event happens with nothing changed and with the cause raised, on the same dice."""
    pairs = [
        tuple(_happens(start, f"{label}:{number}", kind, faction, arm) for arm in (None, cause))
        for number in range(copies)
    ]
    changes = [raised - unchanged for unchanged, raised in pairs]
    mean = sum(changes) / copies
    spread = math.sqrt(sum((change - mean) ** 2 for change in changes) / (copies - 1) / copies)
    return {
        "copies_per_arm": copies,
        "unchanged": sum(pair[0] for pair in pairs) / copies,
        "raised": sum(pair[1] for pair in pairs) / copies,
        "difference": round(mean, 4),
        "standard_error": round(spread, 4),
    }


def judge(measured: Dict[str, Any]) -> str:
    """Return supported, contradicted or unresolved for the expectation that raising the cause makes the event rarer."""
    size = abs(measured["difference"])
    if size < SMALLEST_DIFFERENCE or size < STANDARD_ERRORS * measured["standard_error"]:
        return "unresolved"
    return "supported" if measured["difference"] < 0 else "contradicted"


def _claim(verdict: str, faction: str, kind: str, cause: str, measured: Dict[str, Any]) -> str:
    odds = f"{measured['unchanged']:.0%} of runs as it was, {measured['raised']:.0%} with it raised"
    subject = f"raising {CAUSES[cause][0]} by {RAISED_BY} shortly before"
    if verdict == "unresolved":
        return f"Could not tell whether {subject} changes how often {faction} would {PLAIN[kind]} ({odds})."
    if verdict == "contradicted":
        return f"I was wrong: {subject} made {faction} more likely to {PLAIN[kind]} ({odds})."
    return f"{subject[0].upper()}{subject[1:]} made {faction} less likely to {PLAIN[kind]} ({odds})."


class Notebook:
    """An append-only chain of records in the ORI-R03 shape."""

    def __init__(self, run_id: str, actor: str, source: str, when: str) -> None:
        """Start an empty chain for one person on one watch."""
        self.shared = {"schema_version": 1, "layer": "L1", "source_layer": "L1", "station_run_id": run_id,
                       "actor": actor, "source_ref": source, "recorded_at": when}
        self.records: List[Dict[str, Any]] = []

    def add(self, kind: str, data: Dict[str, Any], previous: Optional[str] = None) -> str:
        """Append one record and return its ID."""
        last = self.records[-1]["event_id"] if self.records else previous
        body = json.dumps([self.shared["station_run_id"], self.shared["actor"], last, kind, data], sort_keys=True)
        event_id = f"{kind}-{hashlib.sha256(body.encode()).hexdigest()[:16]}"
        self.records.append({**self.shared, "event_id": event_id, "previous": last, "kind": kind, "data": data})
        return event_id


def _open(book: Notebook, task: str, seen: str, cause: str, previous: Optional[str]) -> Tuple[str, str]:
    """Record the question and the plan, before anything is run."""
    question = book.add("question", {
        "observation": seen, "source_ref": f"task:{task}",
        "alternatives": [text for text, _ in CAUSES.values()] + ["chance"],
        "next_action": f"Test {CAUSES[cause][0]} on copies of the galaxy.",
    }, previous)
    plan = book.add("plan", {
        "question_id": question, "supersedes": None, "investigator": book.shared["actor"], "contributors": [],
        "objective": f"See whether raising {CAUSES[cause][0]} makes the event rarer.",
        "controls": ["The same galaxy with nothing changed, on the same dice."], "mode": "exploratory",
        "sampling_and_analysis": f"{COPIES} copies per arm, {HORIZON} turns each. A difference counts at "
                                 f"{SMALLEST_DIFFERENCE} or more and {STANDARD_ERRORS} standard errors or more.",
        "budget_ref": f"engine-turns:{2 * COPIES * HORIZON}", "authority_ref": "none:staging-simulation-only",
        "review_refs": [], "stop_rules": ["Stop if the watch does not replay exactly."],
    })
    return plan, book.add("run_started", {
        "plan_id": plan, "environment_ref": "tools/watch_findings.py", "code_revision": "see run_meta.json",
        "model_revision": "GUMASAdvancedEngine", "tool_refs": ["tools/watch_findings.py"],
        "input_refs": [f"L2:gumas:{book.shared['station_run_id']}/engine_telemetry.json"],
        "seed": None, "retry_of": None,
    })


def _close(book: Notebook, ids: Tuple[str, str], claim: str, verdict: str, measured: Dict[str, Any]) -> None:
    """Record how the run ended and what it showed."""
    digest = hashlib.sha256(json.dumps(measured, sort_keys=True).encode()).hexdigest()
    end = book.add("run_ended", {
        "run_id": ids[1], "result": "completed", "deviations": [],
        "resource_use_ref": f"engine-turns-at-most:{2 * COPIES * HORIZON}", "output_refs": [f"sha256:{digest}"],
        "checkpoint_ref": "findings.json", "next_action": "File the finding.",
    })
    book.add("finding", {
        "plan_id": ids[0], "claim": claim, "scope": "This galaxy, from this moment, in the plain engine only.",
        "run_end_ids": [end], "contrary_evidence": [claim] if verdict == "contradicted" else [],
        "limitations": ["One cause tested; the others stay open.", "Not reviewed or replicated on another galaxy."],
        "replication_class": "not_replicated", "disposition": "unresolved" if verdict == "unresolved" else "provisional",
        "review_refs": [],
    })


def _finished_cells(sim: Dict[str, Any]) -> List[Tuple[Dict[str, Any], str]]:
    """Return each task the galaxy caused, with whoever completed it."""
    done = {work["task"]: work["agent"] for work in sim["work_records"] if "COMPLETE" in work.get("note", "")}
    cells = [(task, sim["task_names"].get(task["id"], task["id"])) for task in sim["engine"]["injected_tasks"]]
    return [({**task, "name": name}, done[name]) for task, name in cells if name in done]


def _last_turn_seen(task: Dict[str, Any], log: List[Dict[str, Any]]) -> int:
    hour = int(task.get("hour_injected") or task["hour"])
    return sum(1 for entry in log if entry["hour"] <= hour)


def _file(book: Notebook, start: Any, seen: Tuple[int, str, str], task: str, cause: str,
          previous: Optional[str]) -> Dict[str, Any]:
    """Write the question and plan, run the comparison, and return the finding with its records."""
    index, kind, faction = seen
    ids = _open(book, task, f"{faction} was seen to {PLAIN[kind]} on turn {index + 1}.", cause, previous)
    measured = compare(start, f"{book.shared['station_run_id']}:{index}:{cause}", kind, faction, cause)
    verdict = judge(measured)
    claim = _claim(verdict, faction, kind, cause, measured)
    _close(book, ids, claim, verdict, measured)
    return {"watch": book.shared["station_run_id"], "found_by": book.shared["actor"], "task": task,
            "turn": index + 1, "event": kind, "faction": faction, "cause": cause, "verdict": verdict,
            "claim": claim, "measured": measured, "certainty": "STAGING", "records": book.records}


def investigate(
    sim: Dict[str, Any], scenario: Dict[str, Any], known: Dict[str, List[Dict[str, Any]]]
) -> List[Dict[str, Any]]:
    """Return one finding for each finished analysis; known holds what each person found on earlier watches."""
    cells = _finished_cells(sim)
    if not cells:
        return []
    seed, log = int(scenario["seed"]), sim["engine"]["log"]
    before, events = rebuild(scenario["engine_ops"]["_engine_dir_abs"], seed, log)
    run_id, when = f"{scenario['name']}:{seed}", datetime.now(timezone.utc).isoformat(timespec="seconds")
    findings: List[Dict[str, Any]] = []
    for task, person in cells:
        event = pick_event(events, _last_turn_seen(task, log))
        if event is None:
            continue
        own = known.get(person, []) + [found for found in findings if found["found_by"] == person]
        previous = findings[-1]["records"][-1]["event_id"] if findings else None
        book = Notebook(run_id, person, f"watch:{run_id}", when)
        start = before[max(0, event[0] - TURNS_BEFORE)]
        findings.append(_file(book, start, event, task["name"], pick_cause(own), previous))
    return findings


def _of_other_watches(found: List[Dict[str, Any]], watch: str) -> List[Dict[str, Any]]:
    return [finding for finding in found if finding["watch"] != watch]


def record(sim: Dict[str, Any], scenario: Dict[str, Any], state_path: Path, out_dir: Path) -> None:
    """Add the watch's findings to its record and its folder, and say what they are."""
    watch = f"{scenario['name']}:{scenario['seed']}"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    # Repeating a watch must repeat its finding, so what this same watch found before does not count as known.
    known = {who: _of_other_watches(found, watch) for who, found in state.get("crew_findings", {}).items()}
    try:
        sim["findings"] = investigate(sim, scenario, known)
    except ReplayMismatch as problem:
        sim["findings"], sim["findings_error"] = [], str(problem)
        print(f"   ⚠️ no finding could be filed: {problem}")
    # Two watches on one day share a folder, and the second overwrites the rest of it. Findings from both are kept.
    path = out_dir / "findings.json"
    earlier = _of_other_watches(json.loads(path.read_text()), watch) if path.exists() else []
    path.write_text(json.dumps(earlier + sim["findings"], indent=2) + "\n")
    for finding in sim["findings"]:
        print(f"   🔎 {finding['found_by']}: {finding['claim']}")
