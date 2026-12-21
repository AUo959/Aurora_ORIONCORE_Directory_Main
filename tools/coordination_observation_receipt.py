#!/usr/bin/env python3
"""Project local observations into a portable, non-authoritative receipt."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z")
PLATFORMS = {"codex", "claude-code", "chatgpt", "other"}
READ_ONLY = {"read_only", "planning", "advisory_only"}
SCOPES = {"local_checkout_only_not_a_claim_or_global_clearance"}
MINUTES = 30


def utc(value):
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("timestamp requires timezone")
    return dt.astimezone(timezone.utc)


def stamp(dt):
    return dt.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def name(value):
    if not isinstance(value, str) or not NAME.fullmatch(value):
        raise ValueError("invalid public identifier")
    return value


def array(value):
    if not isinstance(value, list):
        raise ValueError("expected list")
    return value


def freshness(observed_at, now):
    observed = utc(observed_at)
    if observed > now:
        return "future_timestamp"
    if now - observed > timedelta(minutes=MINUTES):
        return "stale"
    return "fresh_at_evaluation"


def digest(payload):
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def is_count(value):
    """A non-negative int that is not a bool."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def check_tree_state(status, dirty):
    """An observed tree asserts clean or dirty; an unknown tree asserts neither."""
    if status not in {"observed", "unknown"}:
        raise ValueError("invalid tree status")
    if status == "unknown" and dirty is not None:
        raise ValueError("unknown tree cannot assert dirty or clean")
    if status == "observed" and not isinstance(dirty, bool):
        raise ValueError("observed tree requires boolean dirty state")


def tree_summary(tree):
    """Reduce one worktree observation to state, temporary flag and unique count."""
    status, dirty = tree["status"], tree["dirty"]
    check_tree_state(status, dirty)
    unique = tree["unique_commits"]
    if unique is not None and not is_count(unique):
        raise ValueError("invalid unique commit count")
    temporary = tree["temporary"]
    if not isinstance(temporary, bool):
        raise ValueError("invalid temporary flag")
    return {
        "state": "unknown" if dirty is None else ("dirty" if dirty else "clean"),
        "temporary": temporary,
        "unique_commits": unique if status == "observed" else None,
    }


REPO_STATE_ERRORS = {
    "observed": "contradictory observed repository",
    "unknown": "unknown repository cannot assert worktrees",
    "partial": "partial repository lacks unknown worktree",
}


def repo_state_holds(state, trees):
    """Observed: all trees known. Unknown: no trees. Partial: some trees unknown."""
    unknown = any(t["state"] == "unknown" for t in trees)
    holds = {"observed": bool(trees) and not unknown, "unknown": not trees,
             "partial": bool(trees) and unknown}
    return holds[state]


def check_repo_state(state, trees):
    """The repository status must agree with its worktree observations."""
    if state not in REPO_STATE_ERRORS:
        raise ValueError("invalid repository observation")
    if not repo_state_holds(state, trees):
        raise ValueError(REPO_STATE_ERRORS[state])


def repo_counts(state, trees):
    """Aggregate worktree observations; no paths, branches or heads survive."""
    dirty = [t for t in trees if t["state"] == "dirty"]
    return {
        "observation": state,
        "worktree_count": len(trees),
        "clean": sum(t["state"] == "clean" for t in trees),
        "dirty": len(dirty),
        "unknown": sum(t["state"] == "unknown" for t in trees),
        "temporary_dirty": sum(t["temporary"] for t in dirty),
        "dirty_zero_unique": sum(t["unique_commits"] == 0 for t in dirty),
        "dirty_comparison_unknown": sum(t["unique_commits"] is None for t in dirty),
    }


def project_worktrees(audit):
    """Project a schema-1 worktree inventory into per-repository counts."""
    if audit["schema_version"] != 1 or audit["evidence_scope"] not in SCOPES:
        raise ValueError("unsupported worktree audit contract")
    result = {}
    for repo in array(audit["repositories"]):
        key = name(repo["repo"])
        if key in result:
            raise ValueError("duplicate repository")
        state = repo["status"]
        if state not in {"observed", "partial", "unknown"}:
            raise ValueError("invalid repository observation")
        trees = [tree_summary(tree) for tree in array(repo["worktrees"])]
        check_repo_state(state, trees)
        result[key] = repo_counts(state, trees)
    if "root" not in result:
        raise ValueError("root observation missing")
    return result


def claim_bucket(claim, listed):
    if claim.get("valid") is not True:
        return "invalid"
    status = claim.get("status")
    if status == "active":
        try:
            expiry = utc(claim.get("expires_at"))
        except (ValueError, TypeError):
            return "expiry_unknown"
        return "expired_at_listing" if expiry <= listed else "reported_active"
    return status if status in {"stale", "released"} else "unknown"


def claim_platform(claim):
    """The reporting platform, or other when absent or unrecognized."""
    platform = claim.get("platform")
    return platform if isinstance(platform, str) and platform in PLATFORMS else "other"


def claim_posture(claim):
    """Collapse a reported mutation posture to unknown, non-mutating or mutating."""
    posture = claim.get("mutation_posture")
    if not isinstance(posture, str) or not posture:
        return "unknown"
    return "non_mutating" if posture in READ_ONLY else "reported_mutating"


def mapped(claim, names):
    """True for a valid claim on an observed repository."""
    return isinstance(claim, dict) and claim.get("valid") is True and claim.get("repo") in names


def project_claims(snapshot, names):
    """Group a schema-2 claim snapshot by repo, platform, posture and status only."""
    if snapshot is None:
        return {"coverage": "not_supplied", "listed_at": None, "repositories": [],
                "unmapped_or_invalid": None}
    if snapshot["schema_version"] != 2:
        raise ValueError("unsupported claim snapshot")
    listed = utc(snapshot["listed_at"])
    groups = Counter()
    unmapped = 0
    for claim in array(snapshot["claims"]):
        if not mapped(claim, names):
            unmapped += 1
            continue
        groups[(claim["repo"], claim_platform(claim), claim_posture(claim),
                claim_bucket(claim, listed))] += 1
    return {
        "coverage": "supplied_local_snapshot_not_global",
        "listed_at": stamp(listed),
        "repositories": [
            {"repo": repo, "platform": platform, "posture": posture, "reported_status": status,
             "count": count}
            for (repo, platform, posture, status), count in sorted(groups.items())
        ],
        "unmapped_or_invalid": unmapped,
    }


def build(audit, claims, observer, now):
    repos = project_worktrees(audit)
    claim_view = project_claims(claims, set(repos))
    payload = {
        "schema_version": 1,
        "kind": "coordination_observation_receipt",
        "observer_alias": name(observer),
        "created_at": stamp(now),
        "worktree_observed_at": stamp(utc(audit["observed_at"])),
        "freshness_window_minutes": MINUTES,
        "authority": "none_observation_only",
        "scope": "local_only_no_global_clearance",
        "repositories": [{"repo": key, **repos[key]} for key in sorted(repos)],
        "claims": claim_view,
    }
    validate_projection(payload)
    return {"payload": payload, "sha256": digest(payload)}


def exact_keys(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys.split()):
        raise ValueError("unexpected receipt fields")


COUNT_FIELDS = ("worktree_count", "clean", "dirty", "unknown",
                "temporary_dirty", "dirty_zero_unique", "dirty_comparison_unknown")
CLAIM_POSTURES = {"unknown", "non_mutating", "reported_mutating"}
CLAIM_STATUSES = {"invalid", "expiry_unknown", "expired_at_listing",
                  "reported_active", "stale", "released", "unknown"}


def counts_add_up(total, clean, dirty, unknown, temp, zero, unknown_base):
    """Worktree states sum to the total; dirty sub-counts never exceed dirty."""
    return total == clean + dirty + unknown and temp <= dirty and zero + unknown_base <= dirty


def check_repo_counts(repo):
    """Counts must be non-negative and add up, and agree with the observation."""
    counts = [repo[k] for k in COUNT_FIELDS]
    if not all(is_count(n) for n in counts):
        raise ValueError("invalid repository counts")
    if not counts_add_up(*counts):
        raise ValueError("inconsistent repository counts")
    total, unknown = counts[0], counts[3]
    valid_state = {"observed": total > 0 and unknown == 0,
                   "partial": total > 0 and unknown > 0, "unknown": total == 0}
    if not valid_state.get(repo["observation"], False):
        raise ValueError("inconsistent repository state")


def validate_repositories(rows):
    """Validate each repository row and return the set of repository names."""
    seen = set()
    for repo in array(rows):
        exact_keys(repo, "repo observation " + " ".join(COUNT_FIELDS))
        key = name(repo["repo"])
        if key in seen:
            raise ValueError("duplicate repository")
        seen.add(key)
        check_repo_counts(repo)
    if "root" not in seen:
        raise ValueError("root observation missing")
    return seen


def valid_claim_group(group, seen):
    """A claim group names an observed repo, known labels and a positive count."""
    return (group["repo"] in seen and group["platform"] in PLATFORMS
            and group["posture"] in CLAIM_POSTURES
            and group["reported_status"] in CLAIM_STATUSES
            and is_count(group["count"]) and group["count"] >= 1)


def empty_claims(claims):
    """A not-supplied claim section carries no timestamp, groups or count."""
    return (claims["listed_at"] is None and claims["repositories"] == []
            and claims["unmapped_or_invalid"] is None)


def validate_claims(claims, seen):
    """Validate the claim section, whether supplied or not."""
    exact_keys(claims, "coverage listed_at repositories unmapped_or_invalid")
    if claims["coverage"] == "not_supplied":
        if not empty_claims(claims):
            raise ValueError("contradictory missing claims")
        return
    if claims["coverage"] != "supplied_local_snapshot_not_global":
        raise ValueError("unsupported claim coverage")
    utc(claims["listed_at"])
    if not is_count(claims["unmapped_or_invalid"]):
        raise ValueError("invalid unmapped count")
    for group in array(claims["repositories"]):
        exact_keys(group, "repo platform posture reported_status count")
        if not valid_claim_group(group, seen):
            raise ValueError("invalid claim group")


def validate_projection(payload):
    """Reject any receipt payload that is not exactly a valid projection."""
    exact_keys(payload, "schema_version kind observer_alias created_at worktree_observed_at freshness_window_minutes authority scope repositories claims")
    name(payload["observer_alias"])
    if payload["freshness_window_minutes"] != MINUTES:
        raise ValueError("unsupported freshness window")
    seen = validate_repositories(payload["repositories"])
    validate_claims(payload["claims"], seen)


def inspect(receipt, now):
    exact_keys(receipt, "payload sha256")
    payload = receipt["payload"]
    if receipt["sha256"] != digest(payload):
        raise ValueError("receipt digest mismatch")
    if payload["schema_version"] != 1 or payload["kind"] != "coordination_observation_receipt":
        raise ValueError("unsupported receipt")
    if payload["authority"] != "none_observation_only" or payload["scope"] != "local_only_no_global_clearance":
        raise ValueError("unsupported authority or scope")
    validate_projection(payload)
    listed = payload["claims"]["listed_at"]
    return {
        "integrity": "digest_matches_not_authentication",
        "evaluated_at": stamp(now),
        "worktree_freshness": freshness(payload["worktree_observed_at"], now),
        "claim_freshness": freshness(listed, now) if listed else "not_supplied",
        "receipt_freshness": freshness(payload["created_at"], now),
        "authorization": "not_granted",
        "ownership": "not_established",
    }


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("build")
    create.add_argument("--audit", required=True)
    create.add_argument("--claims")
    create.add_argument("--observer", required=True, help="Non-personal, operator-chosen alias")
    verify = sub.add_parser("inspect")
    verify.add_argument("receipt")
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    try:
        if args.command == "build":
            value = build(load(args.audit), load(args.claims) if args.claims else None,
                          args.observer, now)
        else:
            value = inspect(load(args.receipt), now)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        parser.exit(2, f"Invalid input: {type(exc).__name__}\n")
    print(json.dumps(value, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
