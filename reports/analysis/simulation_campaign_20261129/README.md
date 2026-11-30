# Exploratory simulation development brief — 2026-11-29

Eight completed battles; seven unique configurations plus an exact replay.
All outputs are non-canon development observations. CloudBank is pinned to
`392443885778d815a13699728fa6c68ecb11f6a0`; CanonRec is pinned to the runtime's
required `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`. The accepted engine and
accepted evidence files were not edited.

## Results

Minutes are simulated, not execution wall time. The combat interval runs from
first weapon attempt to terminal resolution and may include quiet periods.
Boarding columns are launched / resolved arrivals / still in flight.

| Case | Steps | Total min | Combat interval min | Termination | Victor | Weapon attempts | Boarding L/A/F |
| --- | ---: | ---: | ---: | --- | --- | ---: | --- |
| class_substitution | 252 | 42.00 | 13.50 | combat_incapacity | rebel | 423 | 2/0/2 |
| control | 262 | 43.67 | 15.17 | rout | rebel | 444 | 3/2/1 |
| control_replay | 262 | 43.67 | 15.17 | rout | rebel | 444 | 3/2/1 |
| polity_substitution | 262 | 43.67 | 15.17 | rout | rebel | 441 | 3/2/1 |
| seed_1337 | 255 | 42.50 | 14.00 | combat_incapacity | rebel | 384 | 2/0/2 |
| seed_42 | 633 | 105.50 | 77.00 | standoff_stalemate | none | 1184 | 3/3/0 |
| velar_derived | 216 | 36.00 | 9.17 | rout | loyalist | 214 | 1/0/1 |
| velar_record | 214 | 35.67 | 8.83 | rout | loyalist | 205 | 1/0/1 |

See [machine-readable results](results/campaign_summary.json) for exact hashes,
side losses, event records, artifact inventories and validation results.

## Findings for development

1. **Repeatability is confirmed for the baseline pair.** Independently executed
   control/replay decoded traces, T0/run identities, final states, ledger chains
   and terminal outcomes match exactly. The independent baseline also matches
   the committed accepted Run-0 final-state hash, ledger-chain hash and outcome.
   This validates the observer's baseline behavior, not all possible scenarios.

2. **Boarding has no realized command-seizure effect in this batch.** Across
   seven unique configurations, 15 teams launched: all seven resolved arrivals
   found their targets already out of action; eight teams remained in flight at
   battle termination.
   In the baseline, initial launches were at about 5,345 and 5,225 km. At 8 km/s,
   their nominal transits are about 668 and 653 seconds. Their targets survived
   only 400 and 90 seconds after those launches. A later launch had about 588
   seconds of transit against 40 seconds of remaining target life. These are
   observed timing inequalities, not a finding that the code's draw is broken.
   Prior #1749 probe findings are corroborated and expanded with pinned traces.

3. **One baseline conceals substantial termination sensitivity.** The accepted
   seed ends by rout at 43.67 total minutes; seed 1337 ends by combat incapacity
   at 42.50; seed 42 reaches a standoff at 105.50. In seed 42, the last effective
   change was at 45.50 minutes and the 60-minute quiet window then completed,
   although weapon attempts continued. The standoff timer therefore distinguishes
   attempts from effective change. This is an observed contrast over three
   selected seeds, not an estimated outcome distribution or a new defect claim.

4. **Substitutions reach observable behavior without guaranteeing a new winner.**
   Class substitution ends 100 seconds sooner than baseline and by combat
   incapacity rather than rout, while preserving the rebel winner. Polity
   substitution changes bound doctrine (coordination 615 to 570; risk tolerance
   540 to 500) but preserves the winner, mode and duration for this seed. Do not
   infer that doctrine has no effect merely because these aggregates match.

5. **The draft Velar comparison remains strongly asymmetric.** Both doctrine
   sources yield a Union rout victory, with one Union hull destroyed in each.
   The authored-record case ends at step 214; derived doctrine at 216. Velar
   destroyed hulls change from 11 to 12, with combat-capable hulls from 3 to 2.
   This single pair does not establish balance or isolate fleet strength from
   doctrine generally. The hardware is DRAFT and must not be presented as canon.

## Next development packet

- Review the attached event timelines against the current boarding/tempo study.
  Compare launch opportunity, target survival after launch, transit, and battle
  termination separately. Do not tune toward an assumed boarding victory.
- Run a paired geometry sweep with unchanged hardware, doctrine and matched
  seeds. Keep approach time separate from the first-fire-to-termination interval.
  Declare valid centroid/formation changes as exploratory inputs; never relabel
  them as formal Phase-11 controls.
- Expand matched-seed repetitions across fleet and doctrine contrasts before
  making balance or probability claims. Add damaged/depleted-fleet scenarios
  through validated inputs rather than hand-editing a sealed checkpoint.
- Preserve this revision as a regression reference. On a later development head,
  repeat selected inputs in a new output directory and compare differences with
  the intended spec amendment. Source identities may change deterministic draws;
  do not treat every different winner after a source change as a regression.

The follow-up is a root task-queue item. No GitHub issue comments, live workflow
activation, source changes, canon promotion or simulation-history registration
were performed by this batch.

## Verification and limits

All eight case traces pass ledger-entry hash, chain-continuity, final-state hash
and summary/trace parity checks. Replay decoded bytes match exactly. The baseline
matches committed evidence. The retained runner refuses an existing case output
directory before resolving inputs or executing macrosteps. No full application
suite was run because engine/application source was unchanged.

Formal Phase-10 report/export regeneration and complete Phase-11 certification
were not performed. These are observer artifacts, not replacement accepted
control receipts. Geometry, propellant and explicit damaged/depleted starts are
next experiments rather than completed cases. Confidence and limitations are
recorded in `confidence_observations.json` and `confidence_followup.json`.

[Methods, input definitions and reproduction](METHODS.md).
