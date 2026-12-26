# Do GUMAS fidelity packets P3 to P6 change battle outcomes?

2026-12-26. 336 battles: 7 committed Judicator Prime scenarios over 48 shared seeds. The plan was
committed before the campaign ran ([METHODS.md](METHODS.md)). Results are exploratory and non-canon.

## Result

**Only one of the 18 declared tests shows an effect, and it is harmful.** Boarding missions at the
assumed 25 km/s insertion speed cut loyalist victories from 36 to 25 of 48 (Holm-adjusted p = 0.018).
Only the loyalist side has boarding missions, so the side that boards loses more often.

A follow-up run shows why. P5 stops the boarding side from firing on the enemy flagship while craft are
in flight. With that hold lifted, all 35 affected battles return to their P3 winner.

No outcome shift was shown for P3, P4 or P6. At 48 seeds that rules out only large shifts.

## Outcomes by arm

| Arm | Loyalist / rebel / no victor | Median steps (10 s) | Mean ships out, loyalist / rebel |
| --- | --- | ---: | --- |
| P2 size tier | 31 / 13 / 4 | 309 | 15.4 / 16.1 |
| P3 point defence | 36 / 11 / 1 | 297 | 15.1 / 16.4 |
| P4 massed | 36 / 12 / 0 | 294.5 | 15.0 / 16.4 |
| P4 split | 28 / 16 / 4 | 317.5 | 16.0 / 16.3 |
| P5 missions, 8 km/s | 36 / 11 / 1 | 297 | 15.1 / 16.4 |
| P5 missions, 25 km/s | 25 / 20 / 3 | 307 | 15.5 / 16.5 |
| P6 logistics | 42 / 6 / 0 | 298 | 14.1 / 16.3 |

## Declared tests

Mean paired difference with its unadjusted 95% bootstrap interval. P2 is the reference for P3, and P3
for the rest. Loss balance is rebel minus loyalist ships out, so positive favours the loyalist side.

| Arm | Loyalist win rate | Battle length, steps | Loss balance, ships |
| --- | --- | --- | --- |
| P3 | +0.10 [-0.02, 0.23] | -55 [-121, -2] | +0.63 [0.17, 1.10] |
| P4 massed | 0.00 [-0.17, 0.15] | -11 [-33, 7] | +0.02 [-0.60, 0.67] |
| P4 split | -0.17 [-0.35, 0.02] | +35 [-6, 79] | -0.98 [-1.65, -0.31] |
| P5, 8 km/s | 0.00 | 0 | 0.00 |
| P5, 25 km/s | **-0.23 [-0.35, -0.10]** | +15 [-16, 47] | -0.35 [-0.75, 0.02] |
| P6 | +0.13 [0.00, 0.25] | -11 [-34, 8] | +0.83 [0.25, 1.42] |

Three loss-balance results have unadjusted p below 0.05 but do not survive the correction: P3 (0.016),
P4 split (0.007) and P6 (0.010). They are leads for a larger run, not findings.

## What each packet did

- **P3:** the declared tests show no shift. Stalemates went from 4 to 1, which was not tested.
- **P4:** mounts raise shots per battle from 448 to about 1,100 and the median peak on one target from
  4 to 10 or 11. Massed fire gave nearly the same totals as P3. Split fire leaned against the loyalist
  side. The single-seed winner flips in CloudBank #1852 are within ordinary seed variation.
- **P5 at the default 8 km/s:** winner, length and ship losses match P3 in all 48 seeds. About 60
  commits per battle are refused because insertion takes longer than the shields stay down. Two battles
  committed missions, and none reached insertion. As calibrated, the packet has no effect here.
- **P5 at 25 km/s:** every battle committed missions, 35 reached insertion and 14 seized the flagship.
- **P6:** it is active (about 175 resupply transfers and 129 armor repairs per battle) and had the most
  loyalist victories, 42 of 48, but the shift is not shown.

## Why fast boarding hurts the boarding side

This probe is post hoc. It reruns the 35 seeds that reached insertion and lifts only the fire hold, in
memory ([probe_fire_hold.py](probe_fire_hold.py)).

| 35 seeds | Loyalist / rebel / no victor | Mean steps under hold | Median step rebel flagship leaves action | Flagship never out |
| --- | --- | ---: | ---: | ---: |
| P3 | 28 / 6 / 1 | 0 | 281 | 1 |
| P5, 25 km/s | 18 / 14 / 3 | 15.4 | 293 | 6 |
| P5, 25 km/s, hold lifted | 28 / 6 / 1 | 0 | 281 | 0 |

The medians cover battles in which the flagship left action. The hold starts when the flagship's
shields are down, which is when gunfire would finish it. Where it left action in both P3 and P5, it did
so later in 26 of 28 seeds, by a median of 9 steps (90 seconds). Losing the flagship is what breaks a
side's cohesion, so the delay costs battles. Lifting the hold changes 10 winners, all to the loyalist
side.

Lifting the hold restores P3 but does not beat it. In this scenario guns disable the flagship at least
as fast as a boarding party can.

## Known P5 bug in 3 of the measured battles

Codex's review of CloudBank #1854, completed after this campaign, found that a mission still launches
when its carrier was already disabled or destroyed. A rerun of the 35 insertion seeds found this in
3 battles: seeds 7, 18 and 20, with a seizure in 7 and 20. The result does not depend on them. Without
those seeds, P5 at 25 km/s loses the loyalist victory in 10 battles and gains none (exact p = 0.002,
Holm-adjusted 0.035). This exclusion is post hoc.

## Limits

- One fleet pairing on one geometry, with Judicator Prime always on the loyalist side.
- P4, P5 and P6 are each added to P3 alone. Combinations were not run.
- A win-rate shift below roughly 25 to 30 points can be missed.
- The 25 km/s speed and every packet rate are scenario calibration, not canon.
- The planned size-tier split of losses is missing. The committed battle state does not carry the tier,
  so the rows show `UNSTATED`.

## Next steps

1. **Decide the P5 fire hold.** In canon, Sentinel boarding was central to the Battle of
   Kaelor's Rift (`event_battle_of_kaelors_rift`, a shipyard), so a packet that only ever costs battles
   deserves a second look. Candidates are holding only when an estimated seizure beats the
   guns, or a shorter hold near contact. Either is a runtime change with its own PR and Codex review.
2. **Test P6 and P4 split on fresh seeds** if their effect sizes matter. Do not add seeds to this set.

## Checks

- All 336 battles ended normally. None failed or hit the step limit.
- The campaign used a speedup helper. Seven full battles matched the unmodified engine in every field:
  four before the campaign, and three campaign rows rerun with the committed runner.
- The probe reproduced the campaign's final state in all 35 seeds, for both P3 and P5.

## Files

- [battles.jsonl](battles.jsonl): one row per battle with ledger and final-state hashes.
- [summary.json](summary.json): arm summaries and all 18 tests from [analyze.py](analyze.py).
- [probe_fire_hold.jsonl](probe_fire_hold.jsonl): the 105 follow-up battles.
- [run_multiseed.py](run_multiseed.py): the runner.
