# Does the conditional fire hold undo the fast-boarding loss?

2026-12-26. 144 battles: three arms over 48 fresh seeds. The plan was committed before the campaign ran
([METHODS.md](METHODS.md)). Results are exploratory and non-canon.

## Result

**Yes, the loss is gone, but fast boarding still gives the boarding side no advantage.** At the assumed
25 km/s insertion speed, the boarding side wins 37 of 48 battles under the new rule and 25 of 48 under
the old one (exact McNemar p = 0.004). Without boarding missions it wins 38 of 48.

| Arm | Loyalist / rebel / no victor | Battles with a hold | Battles with a flagship seized |
| --- | --- | ---: | ---: |
| No boarding (P3) | 38 / 9 / 1 | 0 | 0 |
| New rule (Phase 6 v1.8.0) | 37 / 10 / 1 | 6 | 1 |
| Always hold (the old rule) | 25 / 21 / 2 | 35 | 12 |

| Comparison | Battles gained / lost | Win-rate difference, 95% interval | p |
| --- | --- | --- | ---: |
| New rule against always hold (primary) | 14 / 2 | +0.25 [0.10, 0.40] | 0.004 |
| New rule against no boarding (estimate only) | 0 / 1 | -0.02 [-0.06, 0.00] | |
| Always hold against no boarding (descriptive) | 2 / 15 | -0.27 [-0.42, -0.13] | |

The last row repeats the first campaign's finding on new seeds (36 to 25 there, 38 to 25 here).

## What it means

- The guns usually finish the flagship before the craft arrive, so the new rule rarely holds fire: in 6
  battles, for about 10 steps each.
- Boarding therefore rarely decides anything in this scenario. One flagship was seized in 48 battles.
  The model also gives a seizure no value beyond taking the ship out of action, which gunfire does too.
- In one battle (seed 44) the rule held fire and the boarding side lost a battle that it won without
  boarding. One battle cannot show whether the rule still costs a little.
- 48 seeds cannot show that the new rule equals no boarding. No loss is shown.

All 144 battles ended normally. The 25 km/s speed is an assumption. At the default 8 km/s no insertion
fits, so neither rule applies.

## After review (Phase-6 fix 992c0be1)

Codex found that the rule missed damage done in the step a mission is committed. That is now counted.
The 48 `new_rule` battles were rerun with the fix and with the measured engine's Phase-6 source hash, so
the draws are the same. This check was not part of the plan. Three battles changed: seed 17 no longer
holds fire (same result), seed 42 holds for 7 steps instead of 10 (same result), and seed 44 is now a
loyalist win. The new rule therefore wins 38 of 48, the same as without boarding. The tables above keep
the declared run.

## Files

`run_hold.py` and `analyze_hold.py` import the first campaign's runner and tests. `battles.jsonl` has one
row per battle, and `summary.json` has the declared comparisons.
`battles_after_review.jsonl` has the 48 reruns after the review fix.
