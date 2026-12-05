#!/usr/bin/env python3
"""Offline PAT deliberation experiment for the Orion Station queue case.

Actors get only scoped evidence and delivered messages. Actions are proposals,
not filesystem, GitHub, canon, or runtime operations. The default agents are
deterministic fixtures; use a trusted adapter to study model behavior.
"""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys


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

# Delivery rights and required provenance are institution rules, not a script
# for who must speak when. A role may send nothing or defer.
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


def fixture_actor(view):
    """Deterministic decision policy. Never reads the scenario or other inboxes."""
    role = view["actor"]
    inbox = {msg["kind"]: msg for msg in view["inbox"]}
    sent = {msg["kind"] for msg in view["outbox"]}
    visible = set(view["evidence"])

    def send(kind, refs, claim, reply_to=None):
        _, recipient, _ = CHANNELS[kind]
        return {
            "type": "send", "kind": kind, "to": recipient, "claim": claim,
            "evidence": refs, "reply_to": reply_to,
        }

    if role == "oppy" and "old_patch" in visible and "proposal" not in sent:
        return [send("proposal", ["old_patch"], "patch_available")]
    if role == "liora" and "current_wiring" in visible and "challenge" not in sent:
        return [send("challenge", ["current_wiring"], "verify_coverage")]
    if (
        role == "tanaka"
        and "challenge" in inbox
        and "finding" not in sent
        and REQUIRED_EVIDENCE["finding"] <= visible
    ):
        facts = view["evidence"]
        required = set(facts["current_wiring"]["required_inputs"])
        observed = set(facts["selector_replay"]["observed_inputs"])
        claim = "coverage_matches" if required <= observed else "coverage_gap"
        return [send("finding", sorted(REQUIRED_EVIDENCE["finding"]), claim, inbox["challenge"]["id"])]
    if role == "shepard" and {"proposal", "finding"} <= inbox.keys():
        agrees = inbox["finding"]["claim"] == "coverage_matches"
        value = "recommend_superseded" if agrees else "recommend_continue_patch"
        return [{
            "type": "disposition", "value": value,
            "citations": [inbox["proposal"]["id"], inbox["finding"]["id"]],
        }]
    return []


def actor_process(command, view):
    """One fresh process per turn; the adapter receives only this actor's JSON."""
    result = subprocess.run(
        command, input=json.dumps(view), capture_output=True, text=True,
        timeout=20, check=False,
    )
    if result.returncode:
        raise ValueError(f"actor {view['actor']} exited {result.returncode}")
    return json.loads(result.stdout)


def actor_messages(messages):
    """Expose what was sent or received, not the broker's delivery schedule."""
    return [{key: value for key, value in msg.items() if key != "deliver_at"} for msg in messages]


def authorities(role):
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
            "requires_delivered_kinds": ["proposal", "finding"],
        })
    return allowed


def run_watch(invoke, *, challenge_delay=0, relief=3, evidence=None):
    """Return the complete audit ledger after an isolated simulated watch."""
    if challenge_delay < 0 or relief < 1:
        raise ValueError("challenge_delay must be non-negative and relief must be positive")
    evidence = deepcopy(EVIDENCE if evidence is None else evidence)
    inbox = {role: {} for role in ROLES}
    outbox = {role: [] for role in ROLES}
    pending = []
    ledger = []
    verdict = "handoff_open"
    for tick in range(relief):
        due = [msg for msg in pending if msg["deliver_at"] <= tick]
        pending = [msg for msg in pending if msg["deliver_at"] > tick]
        for msg in due:
            inbox[msg["to"]][msg["id"]] = msg
            ledger.append({"event": "delivered", "tick": tick, "id": msg["id"], "to": msg["to"]})

        for role, responsibility in ROLES.items():
            visible = {key for key, value in evidence.items() if value["owner"] == role}
            for msg in inbox[role].values():
                visible.update(msg["evidence"])
            view = {
                "actor": role, "responsibility": responsibility, "tick": tick, "relief": relief,
                "inbox": actor_messages(inbox[role].values()),
                "outbox": actor_messages(outbox[role]),
                "authorities": authorities(role),
                "evidence": {key: evidence[key]["fact"] for key in sorted(visible)},
            }
            actions = invoke(deepcopy(view))
            if not isinstance(actions, list) or any(not isinstance(a, dict) for a in actions):
                raise ValueError(f"invalid actions from {role}")
            for action in actions:
                if action.get("type") == "send":
                    kind = action.get("kind")
                    if not isinstance(kind, str):
                        raise ValueError("invalid PAT kind")
                    sender, target, claims = CHANNELS.get(kind, (None, None, ()))
                    if (sender, target) != (role, action.get("to")) or action.get("claim") not in claims:
                        raise ValueError(f"route or claim not permitted for {role}")
                    refs = action.get("evidence")
                    if not isinstance(refs, list) or any(not isinstance(x, str) for x in refs):
                        raise ValueError("invalid evidence references")
                    if set(refs) != REQUIRED_EVIDENCE[kind] or not set(refs) <= visible:
                        raise ValueError(f"unavailable or invalid evidence for {role}")
                    reply = action.get("reply_to")
                    if reply is not None and (
                        not isinstance(reply, str) or reply not in inbox[role]
                    ):
                        raise ValueError(f"reply does not match a delivered message for {role}")
                    if kind == "finding" and (
                        reply is None or inbox[role][reply]["kind"] != "challenge"
                    ):
                        raise ValueError("finding must reference a delivered challenge")
                    if any(item["kind"] == kind for item in outbox[role]):
                        raise ValueError(f"duplicate PAT action from {role}")
                    message = {
                        "id": f"pat-{role}-{len(outbox[role]) + 1}",
                        "from": role, "to": action["to"], "kind": kind,
                        "claim": action["claim"], "evidence": sorted(set(refs)),
                        "reply_to": reply, "sent_at": tick,
                        "deliver_at": tick + 1 + (challenge_delay if kind == "challenge" else 0),
                    }
                    outbox[role].append(message)
                    pending.append(message)
                    ledger.append({"event": "sent", **message})
                elif action.get("type") == "disposition":
                    citations = action.get("citations")
                    if (
                        role != "shepard"
                        or action.get("value") not in DISPOSITIONS
                        or not isinstance(citations, list)
                        or len(citations) != 2
                        or any(not isinstance(x, str) or x not in inbox[role] for x in citations)
                        or {inbox[role][x]["kind"] for x in citations} != {"proposal", "finding"}
                    ):
                        raise ValueError(f"unsupported disposition from {role}")
                    verdict = action["value"]
                    ledger.append({
                        "event": "disposition", "tick": tick, "actor": role, "value": verdict,
                        "citations": citations,
                    })
                    return {"outcome": verdict, "ledger": ledger, "pending": pending}
                else:
                    raise ValueError(f"unknown action from {role}")
    ledger.append({"event": "watch_relief", "tick": relief, "outcome": verdict})
    return {"outcome": verdict, "ledger": ledger, "pending": pending}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture-actor", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--challenge-delay", type=int, default=0)
    parser.add_argument("--relief", type=int, default=3)
    parser.add_argument("--evidence-file", type=Path, help="JSON evidence for a disposable watch")
    parser.add_argument(
        "--actor-command", metavar="JSON_ARGV",
        help="trusted JSON argv or actor-to-argv map; receives one view on stdin",
    )
    args = parser.parse_args()
    if args.fixture_actor:
        print(json.dumps(fixture_actor(json.load(sys.stdin))))
        return
    command = (
        json.loads(args.actor_command) if args.actor_command is not None
        else [sys.executable, str(Path(__file__).resolve()), "--fixture-actor"]
    )
    commands = command if isinstance(command, dict) else dict.fromkeys(ROLES, command)
    if set(commands) != set(ROLES) or any(
        not isinstance(argv, list) or not argv
        or any(not isinstance(arg, str) or not arg for arg in argv)
        for argv in commands.values()
    ):
        parser.error("--actor-command must be a nonempty JSON argv or a complete role-to-argv map")
    evidence = None
    if args.evidence_file is not None:
        evidence = json.loads(args.evidence_file.read_text(encoding="utf-8"))
    result = run_watch(
        lambda view: actor_process(commands[view["actor"]], view),
        challenge_delay=args.challenge_delay, relief=args.relief, evidence=evidence,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
