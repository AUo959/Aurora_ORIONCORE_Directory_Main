# GUMAS independent review and re-baseline — 2026-11-29

Eight new completed runs on CloudBank `cc65c919a181077c5e71d8f645d0b4b29dbc808f`,
using CanonRec `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`. The original
`39244388` campaign is preserved separately. No engine or canon source changed.

## Comparison

Intervals below run from first weapon attempt to terminal resolution, in simulated
minutes; they include quiet intervals. Boarding is launched / arrived / in flight
at termination. Friendly salvos count actual releases at an objective on the
boarding side on strictly later steps while its team is in flight.

| Case | Old interval min | New interval min | New termination / victor | Boarding L/A/F | Friendly objective salvos |
| --- | ---: | ---: | --- | --- | ---: |
| class_substitution | 13.50 | 14.33 | rout / loyalist | 0/0/0 | 0 |
| control | 15.17 | 22.83 | rout / rebel | 4/0/4 | 11 |
| control_replay | 15.17 | 22.83 | rout / rebel | 4/0/4 | 11 |
| polity_substitution | 15.17 | 22.83 | rout / rebel | 4/0/4 | 11 |
| seed_1337 | 14.00 | 14.17 | rout / rebel | 0/0/0 | 0 |
| seed_42 | 77.00 | 22.50 | rout / loyalist | 3/2/1 | 13 |
| velar_derived | 9.17 | 12.50 | rout / loyalist | 1/0/1 | 4 |
| velar_record | 8.83 | 12.33 | rout / loyalist | 1/0/1 | 4 |

Both the new replay and independent committed baseline comparisons pass:
ledger/state identities and decoded replay trace bytes match. All eight traces
pass entry-seal, continuity, final-state and summary-parity validation.

The unique configurations generated 13 boarding launches: two arrivals found their
target already out of action, and eleven teams remained in flight at termination.
No command ship was seized. There were 43 friendly fired salvos against in-flight
friendly boarding objectives across the seven unique configurations. The control
alone had 11. These are observations of missing coordination, not simulated
friendly-team injuries, which the current engine does not represent.

The new control has 308 steps: 51.33 total simulated minutes and 22.83 minutes
from first fire. Its conditional median first-delivered-hit to destroyed/disabled
is 130 seconds among 33 out-of-action ships. Flagships differ: loyalist 920
seconds and rebel 190 seconds. Surviving hit ships are censored explicitly in the
subject table. The all-hull median must not be labeled capital survivability.

Seed 42 changes from the old standoff to a loyalist rout victory, while class
substitution changes from a rebel incapacity victory to a loyalist rout victory.
These are revision differences, not isolated treatment effects: source hashes
participate in child draws, so the same numeric seed does not preserve random
numbers across revisions. Correct calibration or a probability distribution is
not established by these eight runs.

## Independent audit disposition

[Review receipt](../peer_reviews/pr-20261129-gumas-class-kit-audit.md): **changes
requested on the committed summary**; the vessel/class/kit fidelity direction is
supported. No P1 implementation patch is approved here.

- Confirmed missing vessel-record input, narrow material scaling and missing
  executable carrier/support/boarding coordination mechanisms.
- Corrected the claim that carrier projection and endurance are unread: carrier
  opportunity already influences policy; endurance already affects T0 armor/hull.
- Established a conflicting Hunter/Phantom/Sentinel attribution with a measurable
  six-axis capability effect. No unsupported 40-person Sentinel complement was
  inferred and no canon was retagged.
- Recorded the Marshal battleship versus naval frigate Vanguard name ambiguity.
- Defined named-instance versus class-template and field-certainty boundaries
  for P1 in [the candidate review matrix](P1_REVIEW_MATRIX.md).
- The full external Claude matrix/boarding artifact could not be retrieved. The
  committed audit summary and owning source files were reviewed; inaccessible
  details remain outside this verdict.

## Artifacts and verification

- [Machine-readable campaign](results/campaign_summary.json)
- [Survivability, firing and per-hull subjects](results/survivability_details.json)
- [Read-only source probes](audit_probes.json)
- [Methods and reproduction](METHODS.md)
- `results/<case>/`: exact resolved inputs, ledger/observation trace, final state,
  checkpoint, first-fire sample and run summary.
- `verify_audit.py`: deterministic read-only consumer/scaling probes.
- 42 focused heat, regeneration and control-contract tests passed, with two
  focused-environment pytest configuration warnings.
- Formal Phase-10 exports, full Phase-11 certification, production L1 and the full
  application suite were not exercised. This is an exploratory observer corpus.

The shared coordination checkpoint is
`catalog/handoffs/GUMAS__CODEX_REVIEW_COORDINATION__2026-11-29.md`. Claude retains
implementation ownership; Codex has returned this review and comparison basis.
