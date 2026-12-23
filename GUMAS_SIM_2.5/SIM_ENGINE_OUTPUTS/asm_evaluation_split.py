"""ASM evaluation-only split: an all-test grid checked for leakage against the training grid it evaluates."""

# An evaluation-only grid (asm-002f) has no train split, so the in-grid check in asm_family_split cannot run with
# one family. Its real leakage risk is overlap with the training grid behind the model under test. This rule passes
# only when every family is a test family, no family id is in the reference grid, and no family starts from a world
# that any reference family starts from at the shared world seeds. The grids share seeds, masks and intervention, so
# a shared start world means a shared trajectory (the SCN-0001 case excluded from asm-002e).

from __future__ import annotations

from typing import Any, Dict, Optional, Sequence

import asm_world_adapter as adapter
from asm_family_split import GROUP_KEYS

RULE = "asm.split.evaluation_only_vs_reference_grid/0.1.0"


def start_signatures(family: Optional[Any], world_seeds: Sequence[int], mask: Any) -> frozenset:
    """Return the start-world signatures of one family (None = canonical) at the given world seeds."""
    signatures = set()
    for seed in world_seeds:
        config = adapter.WorldRunConfig(seed, 0, 0, 0, mask, family=family)
        signatures.add(adapter.sha256_ref(adapter.world_slice(adapter.start_world(config).state)))
    return frozenset(signatures)


def grid_signatures(families: Sequence[Optional[Any]], world_seeds: Sequence[int], mask: Any) -> Dict[str, frozenset]:
    """Return family id -> start-world signatures for every family of a grid."""
    return {
        adapter.SCENARIO_FAMILY if family is None else family.family_id: start_signatures(family, world_seeds, mask)
        for family in families
    }


def _overlaps(evaluated: Dict[str, frozenset], reference: Dict[str, frozenset]) -> Dict[str, list]:
    return {
        family: sorted(name for name, theirs in reference.items() if ours & theirs)
        for family, ours in evaluated.items()
        if any(ours & theirs for theirs in reference.values())
    }


def _findings(split_of: Dict[str, str], evaluated: Dict[str, frozenset], reference: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "non_test_families": sorted(family for family in evaluated if split_of.get(family) != "test"),
        "family_ids_in_reference": sorted(set(evaluated) & set(reference["signatures"])),
        "start_world_overlaps": _overlaps(evaluated, reference["signatures"]),
        "unassigned_families": sorted(family for family in evaluated if family not in split_of),
    }


def evaluation_split(
    split_by_family: Sequence[Sequence[str]], evaluated: Dict[str, frozenset], reference: Dict[str, Any]
) -> Dict[str, Any]:
    """Return the split record of an evaluation-only grid and its leakage check against the reference grid."""
    split_of = {family: split for family, split in split_by_family}
    findings = _findings(split_of, evaluated, reference)
    passed = bool(evaluated) and not any(findings.values())
    return {
        "leakage_check": "passed" if passed else "failed",
        "rule": RULE,
        "reference_grid": reference["name"],
        "reference_grid_hash": reference["grid_hash"],
        "reference_family_count": len(reference["signatures"]),
        "families": {family: split_of.get(family, "unassigned") for family in sorted(evaluated)},
        **findings,
        "shared_signatures": sum(len(names) for names in findings["start_world_overlaps"].values()),
        "group_keys": list(GROUP_KEYS),
    }
