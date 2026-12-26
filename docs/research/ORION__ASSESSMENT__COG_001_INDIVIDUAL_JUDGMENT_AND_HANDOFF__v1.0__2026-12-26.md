# COG-001 · Individual judgment across a change of watch

L1 research design · 26 December 2026 · Proposed acceptance criteria with COG-009 and ORI-R02

[Research protocol](ORION__PROTOCOL__RESEARCH_OPERATIONS_AND_DEVELOPMENT__v1.0__2026-12-25.md) · [Synthetic checks](../../tests/test_cog001.py)

## Decision to test

If two researchers receive the same measurement and later inherit each other's work, what survives? Preserve the original measurement, individually attributable interpretations, the timing of subsequent evidence and the distinction between accepting responsibility and accepting a claim. Allow both independent convergence and disagreement. No role, biography or prompt should prescribe an answer.

## Existing evidence and implementation gaps

CloudBank at [592d842a3](https://github.com/AUo959/aurora-cloudbank-symbolic/commit/592d842a38cf173120871b85b3cd174422eb4166) is the inspected baseline. These are source observations. This assessment did not run CloudBank or establish that a missing behavior is absent elsewhere.

| Transition | Existing mechanism | Next evidence needed |
|---|---|---|
| Observation to evidence | [EpistemicRecord](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/592d842a38cf173120871b85b3cd174422eb4166/simulation/l1_runtime_types.py) separates observation, belief, testimony, inference and station records with provenance and tick. | CloudBank should export stable source IDs so a reviewer can follow a correction back to a single measurement. |
| Delivery to interpretation | [Direct delivery and belief recording](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/592d842a38cf173120871b85b3cd174422eb4166/simulation/l1_runtime.py) copy testimony to a recipient and separately append a supplied belief. | Test that testimony confidence 1.0 denotes receipt fidelity without dictating belief confidence. Demonstrate a learned interpretation independently of a supplied value. |
| Delay and correction | [Runtime tests](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/592d842a38cf173120871b85b3cd174422eb4166/tests/test_l1_runtime.py) cover positive time advancement before delivery and payload isolation across ledgers. | COG-003/004/007 should replay a late correction through a restart and verify that only actual recipients can cite the update. |
| Changing personnel | Root protocol requires acknowledgment. [Crew task example](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/592d842a38cf173120871b85b3cd174422eb4166/src/agents/crew/park.py) illustrates a predefined response. | ORI-R02 should identify the applicable watch receipt and verify release, qualification and acknowledgment. A predetermined task return cannot demonstrate independent inquiry. |
| Institutional research | Proposed [8O](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/286), [8Y](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/296), [8Z](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/297) and [9A](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/298) address research weeks, priorities and the research community. | Reconcile the relevant branch versions and resource assumptions with their owners before adopting fixtures. No staff assignment follows here. |

## What the checks establish

The example uses anonymous researchers, one timing observation and a later calibration. Receipt does not update a belief. A watch acknowledgment transfers responsibility for the work. It does not imply reading the calibration. The test deliberately injects exposure leakage, missing acknowledgment and overwritten evidence. A label permutation is a negative control and agreement is valid.

These are tests of an event contract. The example supplies the interpretations and therefore cannot count as discovery. The oracle checks receipt of cited evidence only. It cannot detect all hidden information flows, infer semantic correctness or grant operational authority. No L2 result changes L1 and no private reasoning transcript is needed.

## Next experiment

1. Recover dated experience records through CanonRec COG-002/ORI-R01. Keep gaps and conflicting histories explicit. Select participants only after checking dates, workload, qualification and release. Keep all experimental copies isolated from canon.
2. In CloudBank, adapt actual run receipts to the public event fields in the example. Preserve original event IDs, versions and the mapping from runtime ticks. Add a delayed delivery and an acknowledged transfer across restart. Prove the adapter detects an injected early update.
3. Give matched individuals equal resources and equivalent access. Vary prior calibration practice, unrelated practice and labels separately. Hold back independent scenarios. Researchers may consult one another in the collaborative condition. Attribute hints from Aurora separately.
4. Freeze scoring before confirmation. Measure useful discriminating tests chosen, prediction accuracy, corrections after receipt, lost dissent, elapsed time and review cost. Blind reviewers to labels. Compare against a single solver with equal resources and independent pooled attempts. A role-only effect or an advantage explained by extra evidence defeats the experience claim.
5. Record failed studies and the next watch's ability to reproduce the measurement. Reopen review on conflicting results. Resource decisions remain with authorized operators and promotion requires its own review.

Run `python3 -m unittest discover -s tests -p test_cog001.py`. First engineering handoff is an isolated CloudBank trace adapter with provenance and restart tests. Avoid duplicating the existing epistemic ledger.
