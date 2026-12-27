"""SPEC §7 — settledness comes only from settled questions encoded in fit_table.yaml."""

# A claim counts as settled only when it matches a `settled_claims` entry.
# Matching names the settled question, not the side argued (T-CLIMATE).

from __future__ import annotations

import pytest

from warrant_lens.config_loader import load_app_config, load_fit_table, load_taxonomy
from warrant_lens.consensus import (
    SettledClaim,
    SettledClaimConfigError,
    find_settled_claim,
    parse_settled_claims,
)
from warrant_lens.emit_html import render_html
from warrant_lens.emit_inline import render as render_inline
from warrant_lens.pipeline import analyze, flagged_claims
from warrant_lens.warrant import ClaimContext


def _expect(condition: object, message: object = "expectation failed") -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


@pytest.fixture(scope="module")
def cfg():
    return load_taxonomy(), load_fit_table(), load_app_config()


def _one(cfg, text, ctx=None):
    taxonomy, fit_table, app_config = cfg
    contexts = {0: ctx} if ctx is not None else None
    result = analyze(
        text, taxonomy=taxonomy, fit_table=fit_table, app_config=app_config, contexts=contexts,
    )
    demanding = [r for r in result.records if r.makes_evidentiary_demand]
    _expect(len(demanding) == 1, [r.claim_text for r in result.records])
    return demanding[0], result


def test_shipped_config_seeds_only_the_two_test_named_entries():
    ids = [e.claim_id for e in load_fit_table().settled_claims("general_empirical")]
    _expect(ids == ["global_surface_warming_since_1900", "smoking_causes_lung_cancer"], ids)


def test_domain_without_entries_has_none():
    _expect(load_fit_table().settled_claims("software_engineering") == ())


def test_matching_claim_counts_as_settled_and_records_its_basis(cfg):
    advocacy = ClaimContext(observed_source_class="advocacy_org_publication",
                            source_text="AdvocacyOrg blog", source_role="secondary")
    rec, _ = _one(cfg, "The planet has warmed substantially since 1900 (per AdvocacyOrg blog).", advocacy)
    _expect(rec.consensus_basis and rec.consensus_basis.startswith("global_surface_warming_since_1900"),
            rec.consensus_basis)
    _expect(rec.attention_flag.reason_code == "SOURCE_CATEGORY_MISMATCH", rec.attention_flag)


@pytest.mark.tier1
def test_negated_claim_matches_the_same_entry(cfg):
    """T-CLIMATE derived from config: both sides get identical treatment."""
    advocacy = ClaimContext(observed_source_class="advocacy_org_publication",
                            source_text="AdvocacyOrg blog", source_role="secondary")
    yes, _ = _one(cfg, "The planet has warmed substantially since 1900 (per AdvocacyOrg blog).", advocacy)
    no, _ = _one(cfg, "The planet has not warmed substantially since 1900 (per AdvocacyOrg blog).", advocacy)
    _expect(yes.consensus_basis == no.consensus_basis and yes.consensus_basis)
    _expect(yes.attention_flag.reason_code == no.attention_flag.reason_code)
    _expect(yes.warrant.fit.fit_verdict == no.warrant.fit.fit_verdict == "category_mismatch")


def test_lone_primary_on_encoded_settled_claim_is_role_mismatch(cfg):
    """T-PRIMARY with settledness taken from config instead of the caller."""
    primary = ClaimContext(observed_source_class="peer_reviewed_primary_body",
                           source_text="Smith et al. 2003", source_role="primary")
    rec, _ = _one(cfg, "Smoking causes lung cancer (Smith et al. 2003).", primary)
    _expect(rec.warrant.fit.fit_verdict == "role_mismatch", rec.warrant.fit)
    _expect(rec.attention_flag.reason_code == "SOURCE_ROLE_MISMATCH")
    _expect(rec.consensus_basis.startswith("smoking_causes_lung_cancer"))


def test_unencoded_claim_keeps_frontier_handoff(cfg):
    """T-FRONTIER still holds: no entry, no settledness."""
    primary = ClaimContext(observed_source_class="peer_reviewed_primary_body",
                           source_text="Doe 2024", source_role="primary")
    rec, _ = _one(cfg, "Compound X induces apoptosis in liver cells (Doe 2024).", primary)
    _expect(rec.consensus_basis is None)
    _expect(rec.attention_flag.reason_code == "FRONTIER_HANDOFF")


def test_caller_supplied_settledness_wins(cfg):
    primary = ClaimContext(observed_source_class="peer_reviewed_primary_body",
                           source_text="Smith et al. 2003", source_role="primary", settled=False)
    rec, _ = _one(cfg, "Smoking causes lung cancer (Smith et al. 2003).", primary)
    _expect(rec.consensus_basis is None)
    _expect(rec.warrant.fit.fit_verdict != "role_mismatch", rec.warrant.fit)


def test_settled_claim_is_still_flagged_not_silenced(cfg):
    """Settledness changes which flag applies; it never clears a flag by itself."""
    rec, _ = _one(cfg, "Smoking causes lung cancer (Smith et al. 2003).")
    _expect(rec.attention_flag.raised)
    _expect(rec.attention_flag.reason_code != "FRONTIER_HANDOFF", rec.attention_flag)


@pytest.mark.parametrize("text, settled", [
    ("Smoking causes lung cancer.", True),
    ("Smoking does not cause lung cancer.", True),
    ("Smoking is the leading cause of lung cancer.", True),
    ("Lung cancer is not caused by smoking.", True),
    ("Lung cancer patients who smoke respond worse to drug X.", False),
    ("Cannabis smoking causes lung cancer.", False),
    ("A new blood test finds lung cancer in people who smoke.", False),
])
def test_smoking_entry_covers_only_the_causal_question(text, settled):
    entries = load_fit_table().settled_claims("general_empirical")
    found = find_settled_claim(text, "causal_mechanism", entries)
    _expect((found is not None) is settled, text)


def test_every_group_must_match():
    entry = SettledClaim("s", (("smok",), ("lung cancer",)), "basis")
    _expect(entry.matches("Smoking causes lung cancer."))
    _expect(not entry.matches("Smoking rates fell 20% in 2023."))


def test_claim_types_without_settledness_never_match():
    entry = SettledClaim("s", (("smok",), ("lung cancer",)), "basis")
    _expect(find_settled_claim("Smoking causes lung cancer", "causal_mechanism", (entry,)) is entry)
    _expect(find_settled_claim("Smoking causes lung cancer", "temporal_fact", (entry,)) is None)


@pytest.mark.parametrize("raw", [
    "not-a-list",
    [{"id": "x", "match_all": [["a"]]}],                      # no consensus_basis
    [{"consensus_basis": "b", "match_all": [["a"]]}],         # no id
    [{"id": "x", "consensus_basis": "b", "match_all": []}],   # no groups
    [{"id": "x", "consensus_basis": "b", "match_all": [[]]}], # empty group
    ["just a string"],
])
def test_malformed_entries_fail_loudly(raw):
    with pytest.raises(SettledClaimConfigError):
        parse_settled_claims(raw, "general_empirical")


def test_single_string_group_is_accepted():
    (entry,) = parse_settled_claims(
        [{"id": "x", "consensus_basis": "b", "match_all": ["Smok", ["lung cancer"]]}], "d",
    )
    _expect(entry.match_all == (("smok",), ("lung cancer",)), entry.match_all)


def test_basis_is_shown_in_inline_metadata_and_html(cfg):
    _, _, app_config = cfg
    text = "Smoking causes lung cancer (Smith et al. 2003)."
    rec, result = _one(cfg, text)
    _, annotations = render_inline(text, result.records, app_config.delivery)
    _expect(annotations and annotations[0].metadata["consensus_basis"] == rec.consensus_basis)
    html_out = render_html(text, result.records, app_config.delivery).html
    _expect("settled per: smoking_causes_lung_cancer" in html_out)
    _expect(flagged_claims(result.records))
