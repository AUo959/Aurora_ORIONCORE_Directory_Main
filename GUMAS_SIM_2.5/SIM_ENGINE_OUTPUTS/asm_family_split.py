"""ASM family-grouped split: world-transition signatures, effective families and the leakage check."""

# System spec section 13: splits are grouped by scenario family (with generator version,
# intervention lineage and near-duplicate content hash), and a leakage check may pass only with
# at least two effective scenario families. A stream result here is anything with
# .config.scenario_family and .pairs (a list of (episode, trace) pairs).

from __future__ import annotations

from typing import Any, Dict, List, Sequence, Tuple

import asm_world_adapter as adapter

MIN_EFFECTIVE_FAMILIES = 2
SPLITS = ("train", "validation", "test")
GROUP_KEYS = ("scenario_family", "generator_version", "intervention_lineage", "near_duplicate_content_hash")


def world_signature(episodes: Sequence[Dict[str, Any]]) -> str:
    """Return the canonical world-transition signature of one stream (before, delta, event types)."""
    return adapter.sha256_ref(
        [
            [e["input"]["world_state_before"], e["teacher"]["state_delta"], e["targets"]["event_labels"]]
            for e in episodes
        ]
    )


def unique_world_streams(results: Sequence[Any]) -> List[List[Dict[str, Any]]]:
    """Return the distinct world trajectories (masks and epistemic seeds do not change the world)."""
    seen: Dict[str, List[Dict[str, Any]]] = {}
    for result in results:
        episodes = [episode for episode, _ in result.pairs]
        seen.setdefault(world_signature(episodes), episodes)
    return list(seen.values())


def family_signatures(results: Sequence[Any]) -> Dict[str, frozenset]:
    """Return scenario_family -> the set of its world-transition signatures."""
    by_family: Dict[str, set] = {}
    for result in results:
        by_family.setdefault(result.config.scenario_family, set()).add(
            world_signature([episode for episode, _ in result.pairs])
        )
    return {family: frozenset(signatures) for family, signatures in by_family.items()}


def effective_family_count(results: Sequence[Any]) -> int:
    """Return the number of families left after merging families with identical transition signatures."""
    return len(set(family_signatures(results).values()))


def _signature_splits(results: Sequence[Any], split_of: Dict[str, str]) -> Dict[str, set]:
    signatures: Dict[str, set] = {}
    for result in results:
        split = split_of.get(result.config.scenario_family, "unassigned")
        signatures.setdefault(world_signature([e for e, _ in result.pairs]), set()).add(split)
    return signatures


def _leakage(results: Sequence[Any], split_of: Dict[str, str], families: List[str]) -> Dict[str, Any]:
    shared = [sig for sig, splits in _signature_splits(results, split_of).items() if len(splits) > 1]
    unassigned = [family for family in families if family not in split_of]
    known = set(split_of.values()) <= set(SPLITS)
    passed = known and not shared and not unassigned
    return {"leakage_check": "passed" if passed else "failed", "shared": shared, "unassigned": unassigned}


def split_assignment(results: Sequence[Any], split_by_family: Sequence[Tuple[str, str]]) -> Dict[str, Any]:
    """Return the family-grouped split and its leakage check (system spec section 13)."""
    split_of = dict(split_by_family)
    if effective_family_count(results) < MIN_EFFECTIVE_FAMILIES or not split_of:
        return {"leakage_check": "not_run", "families": {}, "reason": "fewer than two effective families"}
    families = sorted(family_signatures(results))
    leakage = _leakage(results, split_of, families)
    return {
        "leakage_check": leakage["leakage_check"],
        "families": {family: split_of.get(family, "unassigned") for family in families},
        "shared_signatures": len(leakage["shared"]),
        "unassigned_families": leakage["unassigned"],
        "group_keys": list(GROUP_KEYS),
    }


def with_start_world_check(split: Dict[str, Any], results: Sequence[Any]) -> Dict[str, Any]:
    """Return the split record of a drawn grid; it fails when two families start from the same world."""
    owners: Dict[str, set] = {}
    for result in results:
        start = adapter.sha256_ref(result.pairs[0][0]["input"]["world_state_before"])
        owners.setdefault(start, set()).add(result.config.scenario_family)
    shared = sum(1 for names in owners.values() if len(names) > 1)
    checked = dict(split, start_worlds=len(owners), shared_start_worlds=shared)
    return dict(checked, leakage_check="failed") if shared else checked
