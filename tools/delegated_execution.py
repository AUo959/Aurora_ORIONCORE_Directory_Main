"""Validate a delegated-execution envelope and decide its candidate deltas (ORIONCORE #95)."""

# A coordinator and its subagents return findings and candidate state deltas.
# This gate checks the envelope against the root contract and decides each
# delta. It never applies a delta: an accepted staging delta still becomes a
# Canon Operations bridge request, and an accepted runtime delta still goes
# through the owning surface's own transition contract. The final revision is
# recorded only after that surface reports it.

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "catalog" / "contracts" / "aurora_delegated_execution_v1.json"


class EnvelopeError(ValueError):
    """The envelope is malformed or breaks a whole-envelope rule."""


def load_contract(path: Path = CONTRACT_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _private_reasoning_paths(value: object, keys: frozenset[str], path: str = "") -> list[str]:
    if isinstance(value, dict):
        found = [f"{path}/{k}" for k in value if k in keys]
        for key, item in value.items():
            found += _private_reasoning_paths(item, keys, f"{path}/{key}")
        return found
    if isinstance(value, list):
        return [p for i, item in enumerate(value) for p in _private_reasoning_paths(item, keys, f"{path}/{i}")]
    return []


def _agents_by_id(agents: list[dict]) -> dict:
    by_id = {a["agent_id"]: a for a in agents}
    if len(by_id) != len(agents):
        raise EnvelopeError("/agents: duplicate agent_id")
    return by_id


def _reaches_root(agent_id: str, agents: dict) -> bool:
    """Return True when the agent's parent chain ends at the root."""
    seen: set[str] = set()
    current: str | None = agent_id
    while current is not None and current not in seen:
        seen.add(current)
        current = agents[current]["parent_id"]
    return current is None


def _check_tree(envelope: dict) -> None:
    agents = _agents_by_id(envelope["agents"])
    roots = [a["role"] for a in agents.values() if a["parent_id"] is None]
    if roots != ["coordinator"]:
        raise EnvelopeError("/agents: exactly one root, and it must be the coordinator")
    parents = set(agents) | {None}
    orphans = [a["agent_id"] for a in agents.values() if a["parent_id"] not in parents]
    if orphans:
        raise EnvelopeError(f"/agents/{orphans[0]}: parent is not in the tree")
    looped = [agent_id for agent_id in agents if not _reaches_root(agent_id, agents)]
    if looped:
        raise EnvelopeError(f"/agents/{looped[0]}: parent chain loops and never reaches the coordinator")
    _check_owners(envelope, set(agents))


def _check_owners(envelope: dict, agents: set[str]) -> None:
    for section in ("tool_calls", "findings", "candidate_deltas"):
        strangers = [item["agent_id"] for item in envelope[section] if item["agent_id"] not in agents]
        if strangers:
            raise EnvelopeError(f"/{section}: {strangers[0]} is not in the agent tree")


def _check_multi_agent(execution: dict, lifecycle: dict) -> None:
    if execution["model"] not in lifecycle["coordinator_models"]:
        raise EnvelopeError(f"/execution/model: {execution['model']} is not a documented Multi-agent coordinator")
    unsupported = sorted(set(execution["features"]) & set(lifecycle["unsupported"]))
    if unsupported:
        raise EnvelopeError(f"/execution/features: not supported in Multi-agent mode: {', '.join(unsupported)}")


def _check_lifecycle(execution: dict, contract: dict) -> None:
    mode = execution["mode"]
    lifecycle = contract["lifecycles"][mode]
    if mode == "multi_agent":
        _check_multi_agent(execution, lifecycle)
    elif "max_concurrent_subagents" in execution:
        raise EnvelopeError("/execution/max_concurrent_subagents: only meaningful in Multi-agent mode")
    features = set(execution["features"])
    clash = next(((x, y) for x, y in lifecycle["incompatible_pairs"] if {x, y} <= features), None)
    if clash:
        raise EnvelopeError(f"/execution/features: {clash[0]} cannot be combined with {clash[1]} in {mode} mode")
    efforts = contract["lifecycles"]["single_agent"]["reasoning_efforts"].get(execution["model"], [execution["reasoning_effort"]])
    if execution["reasoning_effort"] not in efforts:
        raise EnvelopeError(f"/execution/reasoning_effort: {execution['reasoning_effort']} is not offered by {execution['model']}")


def validate_envelope(envelope: dict, contract: dict) -> None:
    """Raise EnvelopeError when the envelope as a whole cannot be considered."""
    errors = sorted(Draft202012Validator(contract["envelope_schema"]).iter_errors(envelope), key=lambda e: list(e.path))
    if errors:
        first = errors[0]
        raise EnvelopeError("/" + "/".join(str(p) for p in first.path) + f": {first.message}")
    private = _private_reasoning_paths(envelope, frozenset(contract["forbidden"]["private_reasoning_keys"]))
    if private:
        raise EnvelopeError(f"{private[0]}: private model reasoning is not stored in the envelope")
    if envelope["authority_requested"] not in contract["authority_classes"]:
        raise EnvelopeError(f"/authority_requested: unknown authority class {envelope['authority_requested']}")
    _check_tree(envelope)
    _check_lifecycle(envelope["execution"], contract)


def _forbidden(delta: dict, contract: dict) -> str | None:
    forbidden = contract["forbidden"]
    if delta["operation"] in forbidden["operations"]:
        return f"operation {delta['operation']} is reserved to CanonRec's own promotion process"
    if any(delta["surface"].startswith(prefix) for prefix in forbidden["surface_prefixes"]):
        return f"surface {delta['surface']} is canon or deterministic L1 state"
    if delta.get("authority_basis") in forbidden["authority_bases"]:
        return f"{delta['authority_basis']} is not an authority"
    return None


def _class_finding(delta: dict, contract: dict, requested: str) -> str | None:
    classes = contract["authority_classes"]
    spec = classes.get(delta["authority_class"])
    if spec is None:
        return f"unknown authority class {delta['authority_class']}"
    if spec["rank"] > classes[requested]["rank"]:
        return f"authority class {delta['authority_class']} exceeds the requested {requested}"
    if not spec["allows_deltas"]:
        return f"authority class {delta['authority_class']} allows no state change"
    if delta["authority_class"] == "staging_request":
        if delta["surface"] not in spec["surfaces"]:
            return f"surface {delta['surface']} is not a Canon Operations staging surface"
        if delta["operation"] not in spec["operations"]:
            return f"operation {delta['operation']} is not a staging operation"
    elif delta["surface"] not in contract["transition_contracts"]:
        return f"surface {delta['surface']} has no registered transition contract"
    return None


def _evidence_finding(delta: dict, context: dict) -> str | None:
    missing = [c for c in delta["tool_call_ids"] if c not in context["calls"]]
    if missing:
        return f"tool call {missing[0]} is not in the envelope"
    current = context["revisions"].get(delta["surface"])
    if current is None:
        return f"surface {delta['surface']} was not in the bounded input state"
    if delta["base_revision"] != current:
        return "base revision is stale"
    if delta["base_revision"] != context["snapshot"][delta["surface"]]:
        return "base revision is not the one the input snapshot recorded"
    return None


def _judge(delta: dict, context: dict) -> dict:
    contract = context["contract"]
    finding = None
    if context["delta_ids"][delta["delta_id"]] > 1:
        finding = "duplicate delta_id"
    finding = finding or _forbidden(delta, contract)
    finding = finding or _class_finding(delta, contract, context["requested"])
    finding = finding or _evidence_finding(delta, context)
    if finding:
        return {"delta_id": delta["delta_id"], "decision": "rejected", "finding": finding, "commit_path": None}
    return {"delta_id": delta["delta_id"], "decision": "accepted", "finding": None,
            "commit_path": _commit_path(delta, contract)}


def decide(envelope: dict, contract: dict, current_revisions: dict[str, str]) -> dict:
    """Decide each candidate delta. Return the validation block and the commit plan."""
    # ``current_revisions`` is what each surface reports now, so a delta built
    # on an older snapshot is rejected as stale. It must also name the revision
    # its own input snapshot recorded. A delta_id used twice is ambiguous, so
    # every use of it is rejected.
    validate_envelope(envelope, contract)
    context = {
        "contract": contract, "requested": envelope["authority_requested"],
        "delta_ids": Counter(d["delta_id"] for d in envelope["candidate_deltas"]),
        "calls": {c["call_id"] for c in envelope["tool_calls"]},
        "snapshot": {s["surface"]: s["revision"] for s in envelope["input_state"]},
        "revisions": {s["surface"]: current_revisions.get(s["surface"]) for s in envelope["input_state"]},
    }
    results = [_judge(delta, context) for delta in envelope["candidate_deltas"]]
    accepted = [r["delta_id"] for r in results if r["decision"] == "accepted"]
    rejected = [r["delta_id"] for r in results if r["decision"] == "rejected"]
    return {
        "validation": {"status": _status(len(accepted), len(results)), "results": results},
        "commit": {"accepted_delta_ids": accepted, "rejected_delta_ids": rejected, "final_revisions": {}},
    }


def _status(accepted: int, total: int) -> str:
    if accepted == total:
        return "PASS"
    return "PARTIAL" if accepted else "REJECTED"


def _commit_path(delta: dict, contract: dict) -> str:
    if delta["authority_class"] == "staging_request":
        return "canon_ops_intake.submit"
    return contract["transition_contracts"][delta["surface"]]


def record_commit(envelope: dict, decision: dict, reported: dict[str, str]) -> dict:
    """Return the envelope with its decision and the final revisions the owning surfaces reported."""
    touched = {d["surface"] for d in envelope["candidate_deltas"] if d["delta_id"] in decision["commit"]["accepted_delta_ids"]}
    extra = sorted(set(reported) - touched)
    if extra:
        raise EnvelopeError(f"/commit/final_revisions: {extra[0]} had no accepted delta")
    commit = {**decision["commit"], "final_revisions": dict(sorted(reported.items()))}
    return {**envelope, "validation": decision["validation"], "commit": commit}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("envelope", type=Path)
    parser.add_argument("--revisions", type=Path, required=True, help="JSON object of surface to current revision")
    args = parser.parse_args(argv)
    envelope = json.loads(args.envelope.read_text(encoding="utf-8"))
    revisions = json.loads(args.revisions.read_text(encoding="utf-8"))
    try:
        result = decide(envelope, load_contract(), revisions)
    except EnvelopeError as error:
        print(json.dumps({"status": "INVALID", "finding": str(error)}, indent=2))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["validation"]["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
