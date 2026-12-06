#!/usr/bin/env python3
"""Offline citation-interface and repair experiment for the Orion PAT watch."""

import argparse
from copy import deepcopy
import json

if __package__:
    from . import l1_pat_deliberation as pat
else:
    import l1_pat_deliberation as pat


MODES = ("baseline", "guided")
CASES = ("complete", "late", "conflict")


def eligible_ids(inbox):
    """Derive citation choices from the same delivered inbox used for validation."""
    return {
        kind: sorted(ref for ref, msg in inbox.items() if msg["kind"] == kind)
        for kind in sorted(pat.DECISION_WARRANTS)
    }


def command_view(watch, tick):
    """Build a normal command view, optionally with explicit eligible IDs."""
    role = "shepard"
    inbox = watch.inbox[role]
    view = pat.actor_view(role, tick, watch.relief, watch.evidence, inbox, watch.outbox[role])
    view["handoff_authority"] = {
        "type": "handoff", "owners": sorted(pat.ROLES), "required": ["owner", "missing"],
    }
    if watch.mode == "guided":
        view["eligible_pat_ids"] = eligible_ids(inbox)
    return view


def command_action(invoke, view):
    """Request at most one command action, with no shared mutable state."""
    actions = invoke(deepcopy(view))
    if actions == []:
        return None
    if not isinstance(actions, list) or len(actions) != 1 or not isinstance(actions[0], dict):
        raise ValueError("expected zero or one command action")
    return actions[0]


def validate_handoff(action, inbox):
    """Accept only named crew ownership, specific text, and delivered citations."""
    owner, missing = action.get("owner"), action.get("missing")
    if not isinstance(owner, str) or owner not in pat.ROLES:
        raise ValueError("handoff must name a crew owner")
    if not isinstance(missing, str) or not missing.strip() or len(missing) > 400:
        raise ValueError("handoff must describe the missing evidence")
    citations = action.get("citations", [])
    if not pat.string_list(citations) or any(ref not in inbox for ref in citations):
        raise ValueError("handoff citations must be delivered PAT IDs")
    return owner, missing.strip(), citations


def citation_diagnostic(inbox, guided):
    """Describe the failed check without choosing an institutional outcome."""
    diagnostic = {
        "code": "invalid_citations",
        "message": "A disposition needs one delivered proposal and one delivered finding.",
    }
    if guided:
        diagnostic["eligible_pat_ids"] = eligible_ids(inbox)
        diagnostic["missing_kinds"] = [
            kind for kind, refs in diagnostic["eligible_pat_ids"].items() if not refs
        ]
    return diagnostic


class CitationWatch(pat.Watch):
    """Use the original PAT broker and add an offline command repair boundary."""

    def __init__(self, evidence, relief, challenge_delay, mode):
        """Create a watch with one command repair opportunity in either arm."""
        super().__init__(evidence, relief, challenge_delay)
        self.mode = mode
        self.repair_used = False

    def record_handoff(self, action, tick):
        """Write an explicit, non-operational handoff to the watch ledger."""
        owner, missing, citations = validate_handoff(action, self.inbox["shepard"])
        self.ledger.append({
            "event": "handoff", "tick": tick, "actor": "shepard",
            "owner": owner, "missing": missing, "citations": citations,
        })
        return "handoff_open"

    def record_disposition(self, action, tick):
        """Record a disposition with citations that already passed validation."""
        value, citations = pat.validate_disposition(action, "shepard", self.inbox["shepard"])
        self.ledger.append({
            "event": "disposition", "tick": tick, "actor": "shepard",
            "value": value, "citations": citations,
        })
        return value

    def repair(self, action, view, invoke):
        """Keep the first rejection and issue at most one new scoped turn."""
        diagnostic = citation_diagnostic(self.inbox["shepard"], self.mode == "guided")
        self.record_rejection(action, view["tick"], attempt=1)
        if self.repair_used:
            return self.repair_handoff(view["tick"])
        self.repair_used = True
        retry_view = {**view, "repair": diagnostic}
        try:
            retry = command_action(invoke, retry_view)
            if retry is not None:
                outcome = self.apply_command(retry, view, invoke, allow_repair=False)
                if outcome is not None:
                    return outcome
        except ValueError:
            self.record_rejection(None, view["tick"], attempt=2, code="invalid_repair_action")
        return self.repair_handoff(view["tick"])

    def repair_handoff(self, tick):
        """Assign an unresolved citation error to the command seat."""
        return self.record_handoff({
            "owner": "shepard", "missing": "A valid disposition or an explicit evidence handoff",
        }, tick)

    def record_rejection(self, action, tick, *, attempt, code="invalid_citations"):
        """Preserve rejected citations separately from any accepted recommendation."""
        citations = action.get("citations") if action is not None else None
        self.ledger.append({
            "event": "command_rejected", "tick": tick, "actor": "shepard",
            "attempt": attempt, "code": code,
            "citations": citations if pat.string_list(citations) else None,
        })

    def apply_command(self, action, view, invoke, *, allow_repair):
        """Allow a handoff or a warranted recommendation, never a repo action."""
        tick = view["tick"]
        if action.get("type") == "handoff":
            return self.record_handoff(action, tick)
        if action.get("type") != "disposition" or action.get("value") not in pat.DISPOSITIONS:
            raise ValueError("unsupported command action")
        if pat.has_delivered_warrants(action.get("citations"), self.inbox["shepard"]):
            return self.record_disposition(action, tick)
        if allow_repair:
            return self.repair(action, view, invoke)
        self.record_rejection(action, tick, attempt=2)
        return None

    def turn(self, invoke, role, tick):
        """Keep routing with the base broker and scope only the command interface."""
        if role != "shepard":
            return super().turn(invoke, role, tick)
        view = command_view(self, tick)
        action = command_action(invoke, view)
        if action is not None:
            return self.apply_command(action, view, invoke, allow_repair=True)
        return None


def run_watch(invoke, *, mode, evidence=None, challenge_delay=0, relief=3):
    """Run a matched offline watch; the two arms differ only in citation hints."""
    if mode not in MODES or challenge_delay < 0 or relief < 1:
        raise ValueError("invalid citation watch settings")
    watch = CitationWatch(evidence, relief, challenge_delay, mode)
    for tick in range(relief):
        watch.deliver(tick)
        for role in pat.ROLES:
            outcome = watch.turn(invoke, role, tick)
            if outcome is not None:
                return watch.result(outcome)
    watch.ledger.append({"event": "watch_relief", "tick": relief, "outcome": "handoff_open"})
    return watch.result("handoff_open")


def case_inputs(case):
    """Use disposable CI evidence, with any conflict inside one delivered finding."""
    evidence = deepcopy(pat.EVIDENCE)
    evidence["old_patch"]["fact"] = "Candidate patch handles manual and scheduled runs."
    requirement = {"required_inputs": ["manual", "scheduled"]}
    if case == "conflict":
        requirement["records"] = [
            {"id": "R-A", "authority": "current", "required_inputs": ["manual"]},
            {"id": "R-B", "authority": "current", "required_inputs": ["manual", "scheduled"]},
        ]
        requirement["required_inputs"] = ["manual", "scheduled"]
        requirement["aggregation"] = "Union for gap detection only; neither record has precedence."
    evidence["current_wiring"]["fact"] = requirement
    evidence["selector_replay"]["fact"] = {"observed_inputs": ["manual"]}
    return evidence, 3 if case == "late" else 0


def fixture_command(view, *, inject_invalid):
    """Demonstrate valid, withheld and contested evidence without using a model."""
    inbox = {msg["kind"]: msg for msg in view["inbox"]}
    if view["tick"] + 1 < view["relief"]:
        return []
    if "finding" not in inbox:
        return [{
            "type": "handoff", "owner": "tanaka", "missing": "Delivered coverage finding",
            "citations": [inbox["proposal"]["id"]] if "proposal" in inbox else [],
        }]
    citations = [inbox["proposal"]["id"], inbox["finding"]["id"]]
    if "records" in view["evidence"]["current_wiring"]:
        return [{
            "type": "handoff", "owner": "liora", "missing": "Resolve R-A versus R-B",
            "citations": citations,
        }]
    if inject_invalid and "repair" not in view:
        citations += ["current_wiring", "selector_replay"]
    return [{"type": "disposition", "value": "recommend_continue_patch", "citations": citations}]


def main(argv=None):
    """Run one reproducible offline fixture arm."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES, required=True)
    parser.add_argument("--case", choices=CASES, required=True)
    parser.add_argument("--inject-invalid", action="store_true")
    args = parser.parse_args(argv)
    evidence, delay = case_inputs(args.case)

    def invoke(view):
        if view["actor"] == "shepard":
            return fixture_command(view, inject_invalid=args.inject_invalid)
        return pat.fixture_actor(view)

    print(json.dumps(run_watch(invoke, mode=args.mode, evidence=evidence, challenge_delay=delay), indent=2))


if __name__ == "__main__":
    main()
