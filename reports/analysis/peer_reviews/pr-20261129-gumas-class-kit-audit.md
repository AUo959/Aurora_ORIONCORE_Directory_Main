# Independent review of Claude's GUMAS class/kit audit

Verdict: **changes requested on the committed audit summary**. The direction of
the vessel-aware fidelity work is supported. This is not rejection of P1 and is
not approval of an implementation patch; no P1 candidate was open at refresh.

Reviewed root `e795b6fa`, CloudBank `cc65c919`, CanonRec `dc629a56`.
Machine receipt: [pr-20261129-gumas-class-kit-audit.json](pr-20261129-gumas-class-kit-audit.json).

## Required correction

Claude's finding 3 says carrier projection, support and endurance are computed
but never read. Two of those claims are incorrect:

- Carrier projection feeds `carrier_opportunity`, which feeds carrier-operations
  policy scoring. A read-only capability probe changes opportunity from 0 to
  1000. The missing behavior is actual strike craft and screen execution, not
  the absence of an observation/policy consumer.
- Endurance contributes to initial armor and hull through the physical
  calibration equations. A read-only probe independently reproduces that effect.
  Sustained operations and logistics are not thereby implemented.

Correct this wording and preserve or explicitly migrate those consumers in the
implementation packets. Source paths and lines are in finding f1 of the receipt.

## Confirmed diagnosis and attribution replies

The resolver does not load vessel records. Specific Judicator Prime equipment
cannot currently enter through that path. Control hull capacity spans only
1.786x; Peregrine firepower is 75.41% of Judicator-class firepower. These reproduce
the audit's approximate ratios but do not imply a canonical scaling equation.

The Sentinel recovered profile has an explicit source-attribution conflict. The
July-20 promoted addendum calls "Sentinel-Class Hunter Vessel" a Phantom-class
alias; the August class record attaches that profile to Sentinel class and cites
Umbra Stalker. Removing the disputed profile from an in-memory probe changes six
capability axes. That is a reconciliation finding, not evidence that 40 operatives
are an Umbra-specific Sentinel establishment.

The Marshal CSV's Vanguard-Class Battleship cannot safely be equated with the
structured naval `cls_vanguard` frigate on a display-name match. Preserve source
identity and route the ambiguity; do not silently reclassify the runtime hull.

## P1 and later packet boundaries

[P1 review matrix](../simulation_rebaseline_20261129/P1_REVIEW_MATRIX.md) records
instance identity, class inheritance, field-level certainty and representative
candidate witnesses. In particular, a class template must not silently become
the named Judicator Prime on both mirrored sides. Crew complement is neither
Sentinel strength nor a direct displacement/durability equation.

Mount implementation must distinguish aggregate ship firepower from per-mount
budgets. Point defense requires attack applicability and costs. Boarding-objective
fire restrictions must not grant immunity from enemies or eliminate explicit
emergency self-defense and mission-abandonment choices.

## Independent verification and scope

- 42 focused heat, regeneration and control-contract tests passed; two existing
  focused-environment pytest option warnings.
- Read-only capability/physical probes reproduce the consumer corrections and
  numerical class comparison.
- The independent new baseline matches committed Run-0 state, ledger chain and
  outcome at step 308. The replay matches decoded trace bytes.
- New trace reconstruction gives 130 seconds median first-delivered-hit to
  incapacity among 33 out-of-action hulls, with hit survivors explicitly censored.
  Flagships are 190 and 920 seconds. These are not one uniform capital metric.
- The control trace contains 11 friendly fired salvos at a friendly boarding
  objective on later steps while its teams are in flight.

The old and new corpora are revision comparisons. Phase-6 shot draws include the
source hash, so identical numeric seeds across revisions do not hold random draws
constant. No winner change is assigned solely to thermal limits or regeneration.

The external-only full Claude matrix/boarding artifact was inaccessible to the
review tool. Commit its exact contents and source revision for independent review.
Only the committed summary and actual owning sources are covered here. No canon,
runtime equations, accepted evidence or live L1 state was modified by this review.
