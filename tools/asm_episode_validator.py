#!/usr/bin/env python3
"""Check ASM episode, trace and teacher-sufficiency records for semantic consistency."""

# Root review finding f4 (queue aurora-llm-asm-canonrec-validator-requirements): the v2 JSON
# schemas accept records that are well-formed but internally inconsistent. This validator
# adds the semantic checks, each with a stable rejection code, so the ASM-001 generator,
# the G2 dataset seal and a later CanonRec adoption (ASM-005) share one definition.
#
# It reads records only. It adds no canon fact and never changes a record.

from __future__ import annotations

import argparse
import copy
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

VALIDATOR_VERSION = "asm-semantic-validator/0.1.0"
# World slices are rounded to 6 dp and deltas are rounded differences, so before + delta can
# differ from after by up to two rounding steps.
FLOAT_TOLERANCE = 2.5e-6

CODES = {
    "ASM-V001": "world_state_after is not world_state_before with state_delta applied",
    "ASM-V002": "targets.state_delta differs from teacher.state_delta",
    "ASM-V003": "targets.event_labels differ from the teacher's event types",
    "ASM-V004": "scenario.turn_index is beyond scenario.total_turns",
    "ASM-V005": "episode and epistemic trace do not reference each other",
    "ASM-V006": "a simulation-authority record is marked eligible for promotion",
    "ASM-V007": "a state_delta op cannot be applied to world_state_before",
    "ASM-V101": "effective_family_count exceeds declared_family_count",
    "ASM-V102": "G1.5 is passed although a measurement is below its predeclared threshold",
}


@dataclass(frozen=True)
class Rejection:
    """One failed semantic check on one record."""

    code: str
    record_id: str
    detail: str

    def to_dict(self) -> Dict[str, str]:
        """Return the rejection as a plain mapping."""
        return {"code": self.code, "record_id": self.record_id, "detail": self.detail}


# --------------------------------------------------------------------------- JSON Pointer state


def _unescape(token: str) -> str:
    return token.replace("~1", "/").replace("~0", "~")


def _split(path: str) -> List[str]:
    if not path.startswith("/"):
        raise ValueError(f"not a JSON Pointer: {path!r}")
    return [_unescape(token) for token in path[1:].split("/")]


def _parent(state: Dict[str, Any], tokens: Sequence[str]) -> Dict[str, Any]:
    node = state
    for token in tokens[:-1]:
        node = node[token]
    return node


def apply_op(state: Dict[str, Any], op: Dict[str, Any]) -> None:
    """Apply one increment/set/add/remove op to state in place."""
    tokens = _split(op["path"])
    parent = _parent(state, tokens)
    key = tokens[-1]
    kind = op["op"]
    if kind == "increment":
        parent[key] = parent[key] + op["value"]
    elif kind in ("set", "add"):
        parent[key] = copy.deepcopy(op["value"])
    elif kind == "remove":
        del parent[key]
    else:
        raise ValueError(f"unknown op {kind!r}")


def apply_delta(before: Dict[str, Any], delta: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """Return a copy of before with every op of delta applied in order."""
    state = copy.deepcopy(before)
    for op in delta:
        apply_op(state, op)
    return state


def _numbers_close(left: Any, right: Any) -> bool:
    both_numbers = all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (left, right))
    return both_numbers and abs(float(left) - float(right)) <= FLOAT_TOLERANCE


def _dict_mismatch(left: Dict[str, Any], right: Dict[str, Any], path: str) -> Optional[str]:
    for key in sorted(set(left) | set(right)):
        if key not in left or key not in right:
            return f"{path}/{key}"
        found = first_mismatch(left[key], right[key], f"{path}/{key}")
        if found is not None:
            return found
    return None


def first_mismatch(left: Any, right: Any, path: str = "") -> Optional[str]:
    """Return the first JSON Pointer where left and right differ beyond the float tolerance."""
    if isinstance(left, dict) and isinstance(right, dict):
        return _dict_mismatch(left, right, path)
    if left == right or _numbers_close(left, right):
        return None
    return path or "/"


# --------------------------------------------------------------------------- episode checks


def _state_rejections(episode: Dict[str, Any], record_id: str) -> List[Rejection]:
    before = episode["input"]["world_state_before"]
    try:
        rebuilt = apply_delta(before, episode["teacher"]["state_delta"])
    except (KeyError, TypeError, ValueError) as exc:
        return [Rejection("ASM-V007", record_id, f"{type(exc).__name__}: {exc}")]
    where = first_mismatch(rebuilt, episode["teacher"]["world_state_after"])
    return [] if where is None else [Rejection("ASM-V001", record_id, f"first difference at {where}")]


def _target_rejections(episode: Dict[str, Any], record_id: str) -> List[Rejection]:
    teacher, targets = episode["teacher"], episode["targets"]
    found = []
    if targets["state_delta"] != teacher["state_delta"]:
        found.append(Rejection("ASM-V002", record_id, "state_delta lists differ"))
    labels = sorted({event["event_type"] for event in teacher.get("events", [])})
    if targets.get("event_labels", []) != labels:
        found.append(Rejection("ASM-V003", record_id, f"expected {labels}"))
    return found


def _scenario_rejections(episode: Dict[str, Any], record_id: str) -> List[Rejection]:
    scenario = episode["scenario"]
    if scenario["turn_index"] > scenario["total_turns"]:
        detail = f"turn_index {scenario['turn_index']} > total_turns {scenario['total_turns']}"
        return [Rejection("ASM-V004", record_id, detail)]
    return []


def _promotion_rejections(record: Dict[str, Any], record_id: str) -> List[Rejection]:
    if record.get("authority") == "simulation" and record.get("promotion", {}).get("eligible"):
        return [Rejection("ASM-V006", record_id, "promotion.eligible is true")]
    return []


def _link_rejections(episode: Dict[str, Any], trace: Dict[str, Any], record_id: str) -> List[Rejection]:
    linked = episode["teacher"].get("epistemic_trace_ref") == trace.get("trace_id")
    linked = linked and trace.get("episode_id") == episode["episode_id"]
    return [] if linked else [Rejection("ASM-V005", record_id, f"trace {trace.get('trace_id')}")]


def validate_episode(episode: Dict[str, Any], trace: Optional[Dict[str, Any]] = None) -> List[Rejection]:
    """Return every semantic rejection for one episode and, when given, its trace."""
    record_id = episode.get("episode_id", "<no episode_id>")
    found = _state_rejections(episode, record_id)
    found += _target_rejections(episode, record_id)
    found += _scenario_rejections(episode, record_id)
    found += _promotion_rejections(episode, record_id)
    if trace is not None:
        found += _link_rejections(episode, trace, record_id)
        found += _promotion_rejections(trace, trace.get("trace_id", "<no trace_id>"))
    return found


# --------------------------------------------------------------------------- report checks


def _below(value: Any, threshold: Any) -> bool:
    return value is None or threshold is None or value < threshold


def _measurements_below(report: Dict[str, Any]) -> List[str]:
    events, spread, diversity = report["event_information"], report["trajectory_spread"], report["scenario_diversity"]
    low = []
    if _below(events["conditional_entropy_bits_per_atom"], events["minimum_conditional_entropy_bits"]):
        low.append("conditional_entropy_bits_per_atom")
    observed = [item["spread"] for item in spread["observations"]]
    if not observed or _below(max(observed), spread["minimum_meaningful_spread"]):
        low.append("trajectory_spread")
    # Evaluation-only grids report diversity as not_evaluated (it is a training-data requirement).
    evaluated = not (diversity["status"] == "not_evaluated" and diversity.get("evaluation_only_reference"))
    if evaluated and _below(diversity["effective_family_count"], diversity["minimum_effective_family_count"]):
        low.append("effective_family_count")
    return low


def validate_teacher_report(report: Dict[str, Any]) -> List[Rejection]:
    """Return every semantic rejection for one teacher-sufficiency report."""
    record_id = report.get("report_id", "<no report_id>")
    found = []
    diversity = report["scenario_diversity"]
    effective = diversity["effective_family_count"]
    if effective is not None and effective > diversity["declared_family_count"]:
        found.append(Rejection("ASM-V101", record_id, f"{effective} > {diversity['declared_family_count']}"))
    if report["gate"]["status"] == "passed":
        low = _measurements_below(report)
        if low:
            found.append(Rejection("ASM-V102", record_id, ", ".join(low)))
    return found


# --------------------------------------------------------------------------- CLI


def _read_jsonl(path: Path) -> List[Dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def validate_shards(episodes: Path, traces: Optional[Path]) -> List[Rejection]:
    """Validate a JSONL episode shard, pairing traces by trace_id when a trace shard is given."""
    by_id = {record["trace_id"]: record for record in _read_jsonl(traces)} if traces else {}
    found: List[Rejection] = []
    for episode in _read_jsonl(episodes):
        trace = by_id.get(episode["teacher"].get("epistemic_trace_ref")) if traces else None
        if traces and trace is None:
            found.append(Rejection("ASM-V005", episode["episode_id"], "trace missing from shard"))
        found += validate_episode(episode, trace)
    return found


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Validate shards or a teacher report and print rejections as JSON; exit 1 on any rejection."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=Path, help="JSONL episode shard")
    parser.add_argument("--traces", type=Path, help="JSONL epistemic trace shard")
    parser.add_argument("--teacher-report", type=Path, help="teacher-sufficiency report JSON")
    args = parser.parse_args(argv)
    found: List[Rejection] = []
    if args.episodes:
        found += validate_shards(args.episodes, args.traces)
    if args.teacher_report:
        found += validate_teacher_report(json.loads(args.teacher_report.read_text(encoding="utf-8")))
    print(json.dumps({"validator": VALIDATOR_VERSION, "rejections": [r.to_dict() for r in found]}, indent=2))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
