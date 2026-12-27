"""Settled-claim lookup from fit_table.yaml (SPEC §7)."""

# SPEC §7: derive a consensus hint ONLY from field-internal consensus-bearing
# artifacts encoded in config, never from public-sentiment signals. When
# nothing in config matches, settledness stays unknown and warrant.py emits
# the frontier handoff.
#
# Each entry under `settled_claim_markers.<domain>.settled_claims` names a
# question the owning field treats as settled and the artifact class that
# settles it. An entry matches a claim when every `match_all` group has at
# least one term in the claim text (case-insensitive substring match) and no
# `exclude_any` term appears. Exclusions name neighbouring, unsettled questions.
#
# Matching identifies the settled QUESTION, not which answer is argued: a
# claim and its negation match the same entry. That keeps the verdict
# independent of the conclusion argued (T-CLIMATE). A contrary claim cited to
# a lone primary study then gets the same role_mismatch a supporting one would.
#
# Precision over recall (SPEC §8.1): entries should be narrow. A miss only
# means the frontier handoff appears; a wrong match would hide it.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

# Settledness only means something for these claim types (warrant.py uses the
# same set for the frontier handoff).
SETTLEDNESS_CLAIM_TYPES = frozenset({
    "consequential_empirical",
    "specific_statistic",
    "causal_mechanism",
})


@dataclass(frozen=True)
class SettledClaim:
    """One encoded settled question for a domain."""

    claim_id: str
    match_all: tuple[tuple[str, ...], ...]
    consensus_basis: str
    exclude_any: tuple[str, ...] = ()

    def matches(self, text: str) -> bool:
        """Return True when every match group has a term in the text and no excluded term is."""
        low = text.lower()
        if any(term in low for term in self.exclude_any):
            return False
        return bool(self.match_all) and all(
            any(term in low for term in group) for group in self.match_all
        )


class SettledClaimConfigError(ValueError):
    """Raised when a settled_claims entry in fit_table.yaml is malformed."""


def parse_settled_claims(raw: Any, domain: str) -> tuple[SettledClaim, ...]:
    """Build SettledClaim entries from the YAML list for one domain."""
    if raw is None:
        return ()
    if not isinstance(raw, list):
        raise SettledClaimConfigError(f"{domain}.settled_claims must be a list")
    return tuple(_parse_entry(entry, domain) for entry in raw)


def _parse_entry(entry: Any, domain: str) -> SettledClaim:
    if not isinstance(entry, dict):
        raise SettledClaimConfigError(f"{domain}.settled_claims entries must be mappings")
    claim_id = str(entry.get("id", "")).strip()
    basis = str(entry.get("consensus_basis", "")).strip()
    groups = entry.get("match_all") or []
    if not claim_id or not basis:
        raise SettledClaimConfigError(
            f"{domain}.settled_claims entry needs both id and consensus_basis"
        )
    if not isinstance(groups, list) or not groups:
        raise SettledClaimConfigError(f"{domain}.settled_claims[{claim_id}] needs match_all groups")
    parsed = tuple(_parse_group(g, claim_id) for g in groups)
    raw_exclude = entry.get("exclude_any")
    exclude = _parse_group(raw_exclude, claim_id) if raw_exclude is not None else ()
    return SettledClaim(claim_id=claim_id, match_all=parsed, consensus_basis=basis, exclude_any=exclude)


def _parse_group(group: Any, claim_id: str) -> tuple[str, ...]:
    terms = [group] if isinstance(group, str) else group
    if not isinstance(terms, list) or not terms:
        raise SettledClaimConfigError(f"settled_claims[{claim_id}] has an empty match group")
    cleaned = tuple(str(t).lower().strip() for t in terms if str(t).strip())
    if not cleaned:
        raise SettledClaimConfigError(f"settled_claims[{claim_id}] has an empty match group")
    return cleaned


def find_settled_claim(
    text: str,
    claim_type: str,
    entries: tuple[SettledClaim, ...],
) -> Optional[SettledClaim]:
    """Return the first entry that matches this claim, or None."""
    if claim_type not in SETTLEDNESS_CLAIM_TYPES:
        return None
    return next((e for e in entries if e.matches(text)), None)
