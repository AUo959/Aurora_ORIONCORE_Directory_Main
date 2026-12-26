#!/usr/bin/env python3
"""Offline experiment: coordinate retrieval of a filed finding without authorizing a decision."""

import argparse
import json
import re

if __package__:
    from . import l1_pat_deliberation as pat
else:
    import l1_pat_deliberation as pat


HANDOFF_TASKS = {
    "pending": "request_delivery",
    "failed": "reconcile_delivery",
    "expired": "reconcile_expired_finding",
}


class FilingWatch(pat.Watch):
    """One case in a disposable watch; the broker alone issues coordination receipts."""

    def __init__(self, *, case, relief, finding_delay, ttl, fail_delivery, evidence=None):
        """Validate the case scope and watch timing before any PAT moves."""
        super().__init__(evidence, relief, challenge_delay=0)
        if not re.fullmatch(r"[a-z][a-z0-9-]{0,39}", case):
            raise ValueError("invalid case identifier")
        if finding_delay < 0 or ttl < 1 or relief < 1:
            raise ValueError("delay must be non-negative and ttl and relief must be positive")
        self.case = case
        self.finding_delay = finding_delay
        self.ttl = ttl
        self.fail_delivery = fail_delivery
        self.filing = None

    def delivery_tick(self, kind, tick):
        return super().delivery_tick(kind, tick) + (self.finding_delay if kind == "finding" else 0)

    def send(self, action, role, tick, visible):
        super().send(action, role, tick, visible)
        if action["kind"] == "finding":
            msg = self.outbox[role][-1]
            self.filing = {
                "pat_id": msg["id"], "recipient": msg["to"],
                "expires_at": tick + self.ttl, "state": "pending",
            }
            self.record_notice(tick)

    def receipt(self, role):
        """Return routing metadata only to the authorized recipient."""
        f = self.filing
        if f is None or role != f["recipient"]:
            return None
        return {
            "id": f"notice:{self.case}:finding", "case": self.case,
            "author": "tanaka", "kind": "finding", "state": f["state"],
        }

    def record_notice(self, tick):
        recipient = self.filing["recipient"]
        self.ledger.append({
            "event": "filing_status", "tick": tick,
            "to": recipient, **self.receipt(recipient),
        })

    def terminal_state(self, message, tick):
        """Expiration wins at the deadline, including ties with scheduled delivery."""
        due = message["deliver_at"]
        expires = self.filing["expires_at"]
        if expires <= min(due, tick):
            return "expired"
        if due <= tick:
            return "failed" if self.fail_delivery else "delivered"
        return None

    def deliver(self, tick):
        f = self.filing
        if f is None or f["state"] != "pending":
            return super().deliver(tick)
        message = next(msg for msg in self.pending if msg["id"] == f["pat_id"])
        state = self.terminal_state(message, tick)
        if state in {"failed", "expired"}:
            self.pending.remove(message)
        super().deliver(tick)
        if state is not None:
            f["state"] = state
            self.record_notice(tick)

    def coordination_view(self, view, role):
        view["case"] = self.case
        receipt = self.receipt(role)
        view["coordination"] = [receipt] if receipt else []
        if receipt and view["tick"] == self.relief - 1 and receipt["state"] in HANDOFF_TASKS:
            view["authorities"].append({
                "type": "handoff", "task": HANDOFF_TASKS[receipt["state"]],
                "owner": receipt["author"], "notice": receipt["id"],
            })
        return view

    def record_handoff(self, actions, role, tick):
        receipt = self.receipt(role)
        task = HANDOFF_TASKS.get(receipt["state"]) if receipt else None
        if task is None or tick != self.relief - 1 or len(actions) != 1:
            raise ValueError("handoff requires one current coordination receipt at cutoff")
        action = actions[0]
        expected = {
            "type": "handoff", "task": task,
            "owner": receipt["author"], "coordination_refs": [receipt["id"]],
        }
        if action != expected:
            raise ValueError("invalid coordination handoff")
        self.ledger.append({
            "event": "coordination_handoff", "tick": tick, "actor": role, **expected,
        })

    def turn(self, invoke, role, tick):
        def invoke_scoped(view):
            actions = invoke(self.coordination_view(view, role))
            if isinstance(actions, list) and any(
                isinstance(item, dict) and item.get("type") == "handoff" for item in actions
            ):
                self.record_handoff(actions, role, tick)
                return []
            return actions

        start = len(self.ledger)
        outcome = super().turn(invoke_scoped, role, tick)
        if len(self.ledger) > start and self.ledger[-1]["event"] == "coordination_handoff":
            return "handoff_open"
        return outcome


def run_watch(invoke, *, case="archive", relief=5, finding_delay=0, ttl=8,
              fail_delivery=False, evidence=None):
    """Run an isolated watch and evaluate a command handoff at actual relief."""
    watch = FilingWatch(case=case, relief=relief, finding_delay=finding_delay, ttl=ttl,
                        fail_delivery=fail_delivery, evidence=evidence)
    for tick in range(relief):
        watch.deliver(tick)
        for role in pat.ROLES:
            outcome = watch.turn(invoke, role, tick)
            if outcome == "handoff_open":
                break  # Record the same relief marker as an unfiled watch.
            if outcome is not None:
                return watch.result(outcome)
    watch.ledger.append({"event": "watch_relief", "tick": relief, "outcome": "handoff_open"})
    return watch.result("handoff_open")


def fixture_actor(view):
    """Use the baseline fixture until relief; coordinate only if evidence is still absent."""
    actions = pat.fixture_actor(view)
    if actions or view["tick"] != view["relief"] - 1:
        return actions
    for authority in view["authorities"]:
        if authority["type"] == "handoff":
            return [{
                "type": "handoff", "task": authority["task"], "owner": authority["owner"],
                "coordination_refs": [authority["notice"]],
            }]
    return []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--case", default="archive")
    parser.add_argument("--relief", type=int, default=5)
    parser.add_argument("--finding-delay", type=int, default=0)
    parser.add_argument("--ttl", type=int, default=8)
    parser.add_argument("--fail-delivery", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = run_watch(fixture_actor, **vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
