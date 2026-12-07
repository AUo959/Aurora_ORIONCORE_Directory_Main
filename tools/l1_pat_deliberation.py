#!/usr/bin/env python3
"""Offline PAT deliberation experiment for the Orion Station queue case."""

# Actors get only scoped evidence and delivered messages. Actions are proposals,
# not filesystem, GitHub, canon, or runtime operations.

import argparse
from copy import deepcopy
import json
import multiprocessing
from pathlib import Path


ROLES = {
    "oppy": "Engineering relay: inspect the historical branch and propose a disposition.",
    "liora": "Research relay: raise relevant repository evidence with Engineering.",
    "tanaka": "Systems engineer: check claims against the independent replay record.",
    "shepard": "Deputy commander: issue a recommendation only on sufficient delivered evidence.",
}

EVIDENCE = {
    "old_patch": {"owner": "oppy", "fact": "Historical patch intended dynamic CI pin selection."},
    "current_wiring": {
        "owner": "liora",
        "fact": {"required_inputs": ["baseline", "alternate_registry"]},
    },
    "selector_replay": {
        "owner": "tanaka",
        "fact": {"observed_inputs": ["baseline", "alternate_registry"]},
    },
}

CHANNELS = {
    "proposal": ("oppy", "shepard", ("patch_available",)),
    "challenge": ("liora", "tanaka", ("verify_coverage",)),
    "finding": ("tanaka", "shepard", ("coverage_matches", "coverage_gap")),
}
REQUIRED_EVIDENCE = {
    "proposal": {"old_patch"},
    "challenge": {"current_wiring"},
    "finding": {"current_wiring", "selector_replay"},
}
DISPOSITIONS = ("recommend_superseded", "recommend_continue_patch")
DECISION_WARRANTS = {"proposal", "finding"}
ACTOR_TIMEOUT = 20
MAX_ACTOR_RESPONSE = 1024 * 1024


def fixture_sender(kind, claim, reply_to=None):
    """Build a fixture send with the route and evidence for its message kind."""
    _, recipient, _ = CHANNELS[kind]
    return {
        "type": "send", "kind": kind, "to": recipient, "claim": claim,
        "evidence": sorted(REQUIRED_EVIDENCE[kind]), "reply_to": reply_to,
    }


def fixture_finding(view, inbox):
    """Compare the requirement with the audit after receiving the challenge."""
    facts = view["evidence"]
    required = set(facts["current_wiring"]["required_inputs"])
    observed = set(facts["selector_replay"]["observed_inputs"])
    claim = "coverage_matches" if required <= observed else "coverage_gap"
    return fixture_sender("finding", claim, inbox["challenge"]["id"])


def fixture_decision(inbox):
    """Recommend a disposition from the delivered engineering finding."""
    agrees = inbox["finding"]["claim"] == "coverage_matches"
    return {
        "type": "disposition",
        "value": "recommend_superseded" if agrees else "recommend_continue_patch",
        "citations": [inbox["proposal"]["id"], inbox["finding"]["id"]],
    }


def fixture_initial_action(view, kind, claim):
    """Send a proposal or challenge only once and only with local evidence."""
    sent = {msg["kind"] for msg in view["outbox"]}
    if kind not in sent and REQUIRED_EVIDENCE[kind] <= view["evidence"].keys():
        return [fixture_sender(kind, claim)]
    return []


def fixture_engineering_action(view, inbox):
    """Send a finding when the delivered challenge has a complete warrant."""
    sent = {msg["kind"] for msg in view["outbox"]}
    if "challenge" in inbox and "finding" not in sent:
        if REQUIRED_EVIDENCE["finding"] <= view["evidence"].keys():
            return [fixture_finding(view, inbox)]
    return []


def fixture_actor(view):
    """Apply deterministic fixture policy to one actor's view."""
    role = view["actor"]
    if role == "oppy":
        return fixture_initial_action(view, "proposal", "patch_available")
    if role == "liora":
        return fixture_initial_action(view, "challenge", "verify_coverage")
    inbox = {msg["kind"]: msg for msg in view["inbox"]}
    if role == "tanaka":
        return fixture_engineering_action(view, inbox)
    if role == "shepard" and DECISION_WARRANTS <= inbox.keys():
        return [fixture_decision(inbox)]
    return []


# Only reviewed-in-source callables can run through the CLI. Neither actor
# messages nor operator-supplied executable strings can extend this registry.
ADAPTERS = {"fixture": fixture_actor}


def _adapter_turn(name, view, writer):
    """Run a registered adapter and send its JSON response to the broker."""
    with writer:
        actions = ADAPTERS[name](view)
        writer.send_bytes(json.dumps(actions).encode("utf-8"))


def _stop_process(process):
    """Reap a finished adapter or stop it if it outlives the turn."""
    process.join(timeout=0.2)
    if process.is_alive():
        process.terminate()
        process.join(timeout=1)
    if process.is_alive():
        process.kill()
        process.join()
    process.close()


def adapter_process(name, view, *, timeout=ACTOR_TIMEOUT):
    """Run one trusted registered adapter in a fresh spawned Python process."""
    if name not in ADAPTERS:
        raise ValueError(f"unknown registered adapter: {name}")
    context = multiprocessing.get_context("spawn")
    reader, writer = context.Pipe(duplex=False)
    process = context.Process(target=_adapter_turn, args=(name, view, writer))
    with reader, writer:
        process.start()
        try:
            writer.close()
            if not reader.poll(timeout):
                raise TimeoutError(f"adapter timed out for {view['actor']}")
            try:
                return json.loads(reader.recv_bytes(MAX_ACTOR_RESPONSE))
            except (EOFError, OSError, ValueError) as exc:
                raise ValueError(
                    f"adapter failed to return bounded JSON for {view['actor']}"
                ) from exc
        finally:
            _stop_process(process)


def actor_messages(messages):
    """Expose what was sent or received, not the broker's delivery schedule."""
    return [{key: value for key, value in msg.items() if key != "deliver_at"} for msg in messages]


def authorities(role):
    """Describe available actions without singling out an expected outcome."""
    allowed = [
        {"type": "send", "kind": kind, "to": target, "claims": list(claims),
         "evidence_required": sorted(REQUIRED_EVIDENCE[kind]),
         "reply_required_kind": "challenge" if kind == "finding" else None}
        for kind, (sender, target, claims) in CHANNELS.items()
        if sender == role
    ]
    if role == "shepard":
        allowed.append({
            "type": "disposition", "values": list(DISPOSITIONS),
            "requires_delivered_kinds": sorted(DECISION_WARRANTS, reverse=True),
        })
    return allowed


def actor_view(role, tick, relief, evidence, inbox, outbox):
    """Limit evidence to personal records and already-delivered references."""
    visible = {key for key, value in evidence.items() if value["owner"] == role}
    for msg in inbox.values():
        visible.update(msg["evidence"])
    return {
        "actor": role, "responsibility": ROLES[role], "tick": tick, "relief": relief,
        "inbox": actor_messages(inbox.values()), "outbox": actor_messages(outbox),
        "authorities": authorities(role),
        "evidence": {key: evidence[key]["fact"] for key in sorted(visible)},
    }


def string_list(value):
    """Check an adapter field before using it as a reference collection."""
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def validate_route(action, role):
    """Enforce who may send each message kind and to whom."""
    kind = action.get("kind")
    if not isinstance(kind, str):
        raise ValueError("invalid PAT kind")
    sender, target, claims = CHANNELS.get(kind, (None, None, ()))
    if (sender, target) != (role, action.get("to")) or action.get("claim") not in claims:
        raise ValueError(f"route or claim not permitted for {role}")
    return kind


def validate_evidence(refs, kind, visible, role):
    """Reject missing, extra or unseen evidence."""
    if not string_list(refs):
        raise ValueError("invalid evidence references")
    required = REQUIRED_EVIDENCE[kind]
    if set(refs) != required or not required <= visible.keys():
        raise ValueError(f"unavailable or invalid evidence for {role}")


def validate_reply(reply, kind, inbox, role):
    """Bind replies to delivered PATs and findings to delivered challenges."""
    if reply is not None and (not isinstance(reply, str) or reply not in inbox):
        raise ValueError(f"reply does not match a delivered message for {role}")
    if kind == "finding" and (reply is None or inbox[reply]["kind"] != "challenge"):
        raise ValueError("finding must reference a delivered challenge")


def has_delivered_warrants(citations, inbox):
    """Check that citations reference the required types of delivered messages."""
    if not string_list(citations) or len(citations) != 2:
        return False
    if any(ref not in inbox for ref in citations):
        return False
    return {inbox[ref]["kind"] for ref in citations} == DECISION_WARRANTS


def validate_disposition(action, role, inbox):
    """Require the authorized role, neutral option and valid delivered warrants."""
    value, citations = action.get("value"), action.get("citations")
    if role != "shepard" or value not in DISPOSITIONS or not has_delivered_warrants(citations, inbox):
        raise ValueError(f"unsupported disposition from {role}")
    return value, citations


class Watch:
    """The offline broker owns time, delivery, and the audit ledger."""

    def __init__(self, evidence, relief, challenge_delay):
        """Create an independent watch with its own evidence and PAT ledgers."""
        self.evidence = deepcopy(EVIDENCE if evidence is None else evidence)
        self.relief = relief
        self.challenge_delay = challenge_delay
        self.inbox = {role: {} for role in ROLES}
        self.outbox = {role: [] for role in ROLES}
        self.pending = []
        self.ledger = []

    def deliver(self, tick):
        """Deliver exactly the messages due before any actor takes a turn."""
        due = [msg for msg in self.pending if msg["deliver_at"] <= tick]
        self.pending = [msg for msg in self.pending if msg["deliver_at"] > tick]
        for msg in due:
            self.inbox[msg["to"]][msg["id"]] = msg
            self.ledger.append({"event": "delivered", "tick": tick, "id": msg["id"], "to": msg["to"]})

    def delivery_tick(self, kind, tick):
        """Schedule a validated PAT on the broker's simulated clock."""
        return tick + 1 + (self.challenge_delay if kind == "challenge" else 0)

    def send(self, action, role, tick, visible):
        """Record a validated message and schedule its delivery."""
        kind = validate_route(action, role)
        validate_evidence(action.get("evidence"), kind, visible, role)
        validate_reply(action.get("reply_to"), kind, self.inbox[role], role)
        if any(msg["kind"] == kind for msg in self.outbox[role]):
            raise ValueError(f"duplicate PAT action from {role}")
        message = {
            "id": f"pat-{role}-{len(self.outbox[role]) + 1}",
            "from": role, "to": action["to"], "kind": kind,
            "claim": action["claim"], "evidence": sorted(REQUIRED_EVIDENCE[kind]),
            "reply_to": action.get("reply_to"), "sent_at": tick,
            "deliver_at": self.delivery_tick(kind, tick),
        }
        self.outbox[role].append(message)
        self.pending.append(message)
        self.ledger.append({"event": "sent", **message})

    def turn(self, invoke, role, tick):
        """Get one scoped actor response and dispatch permitted actions."""
        view = actor_view(role, tick, self.relief, self.evidence, self.inbox[role], self.outbox[role])
        actions = invoke(deepcopy(view))
        if not isinstance(actions, list) or any(not isinstance(action, dict) for action in actions):
            raise ValueError(f"invalid actions from {role}")
        for action in actions:
            if action.get("type") == "send":
                self.send(action, role, tick, view["evidence"])
            elif action.get("type") == "disposition":
                value, citations = validate_disposition(action, role, self.inbox[role])
                self.ledger.append({
                    "event": "disposition", "tick": tick, "actor": role,
                    "value": value, "citations": citations,
                })
                return value
            else:
                raise ValueError(f"unknown action from {role}")
        return None

    def result(self, outcome):
        """Return the audit data and any unanswered handoff."""
        return {"outcome": outcome, "ledger": self.ledger, "pending": self.pending}


def run_watch(invoke, *, challenge_delay=0, relief=3, evidence=None):
    """Return the complete audit ledger after an isolated simulated watch."""
    if challenge_delay < 0 or relief < 1:
        raise ValueError("challenge_delay must be non-negative and relief must be positive")
    watch = Watch(evidence, relief, challenge_delay)
    for tick in range(relief):
        watch.deliver(tick)
        for role in ROLES:
            verdict = watch.turn(invoke, role, tick)
            if verdict is not None:
                return watch.result(verdict)
    watch.ledger.append({"event": "watch_relief", "tick": relief, "outcome": "handoff_open"})
    return watch.result("handoff_open")


def main(argv=None):
    """Run the offline CLI with a source-registered adapter."""
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--challenge-delay", type=int, default=0)
    parser.add_argument("--relief", type=int, default=3)
    parser.add_argument("--evidence-file", type=Path, help="JSON evidence for a disposable watch")
    parser.add_argument("--adapter", choices=sorted(ADAPTERS), default="fixture")
    args = parser.parse_args(argv)
    evidence = None
    if args.evidence_file is not None:
        evidence = json.loads(args.evidence_file.read_text(encoding="utf-8"))
    result = run_watch(
        lambda view: adapter_process(args.adapter, view),
        challenge_delay=args.challenge_delay, relief=args.relief, evidence=evidence,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
