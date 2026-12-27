# Orion 8O · A research week in the Observatory

[Week records and replay results](../catalog/ORION__RESULTS__RESEARCH_WEEK__v1.0__2026-12-17.json) · [Study](../tools/ORION__ANALYSIS__RESEARCH_WEEK__v1.0__2026-12-17.py) · [Tests](../tests/ORION__TEST__RESEARCH_WEEK__v1.0__2026-12-17.py) · [Original observations](../reports/simulation/observatory_240_cycle__2026-06-15/per_turn.csv)

**Recommendation.** Protect scheduled observations. Let a sponsor request follow-up time from open blocks. If the week ends before the review, preserve the evidence and the pending decision. Moving another program should require an explicit release that names the displaced work.

## What drew attention

The June 15 Observatory exercise contains 720 turn records. An exploratory screen of seed 42 found 16 technology advances at turn 126 and 48 at turn 140. Both counts recur at the same turns in seeds 7 and 99. The cutoff of 16 was chosen after viewing the archive. This is a pattern worth checking, with no statistical significance claim.

Four fresh runs of the shipped 240-turn driver reproduced both peaks, including seed 808 outside the archive. **None of the three matching seeds reproduced the entire archived breakthrough series.** Seed 42 shows six advances on turn 142 in the archive and sixteen in the fresh run. The reason for the difference remains open. Keep both records. Replicating a statistic does not validate the full trajectory.

### What the instrument counts

One advance is one faction crossing one technology category threshold. Thirteen factions start with eight categories each. The replay reads the initialized research allocation, capacity and level, computes each first crossing at unchanged rates, and compares those estimates to actual events. The following counts held separately for each fresh run.

| Predicted first crossing | Faction/category pairs | On time | Later after incoming diffusion | Beyond the 240-turn window |
|---:|---:|---:|---:|---:|
| 126 | 16 | 16 | 0 | 0 |
| 140 | 72 | 48 | 24 | 0 |
| 283 | 14 | 0 | 0 | 14 |
| 396 | 2 | 0 | 0 | 2 |

The [technology mechanic](../GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/technology.py) accumulates progress until it reaches five points. For a category starting at level 1, the initial rate is approximately 0.03578 points per turn. Incoming diffusion can raise its level directly. That narrows the remaining distance to the ceiling and lowers the rate at which research points accumulate. All 24 late pairs received diffusion before their first counted breakthrough. An observer looking only at breakthrough dates could mistake earlier access to technology for slower progress.

This is an association with a plausible mechanism. We did not disable diffusion or establish exclusive causation. No evidence here establishes collaboration between factions. A useful next instrument would show technology level, incoming diffusion and accumulated research points together, on the same turn.

## Seven review windows

These are hypothetical sponsors on Shepard's 8F leave roster. Roles draw on the [earlier Observatory exercise](../reports/simulation/observatory_240_cycle__2026-06-15/observatory_session.md). Lin's migration proposal and the assignments below are fixtures. Each candidate is checked against two nominal on-duty hours. No seat, relationship, interest, attendance or qualification is created by the study.

| Day | Crew time | Sponsor | Work |
|---|---|---|---|
| 1 | 08–10 | Maya Shepard | Review conflict load |
| 2 | 08–10 | Jiro Tanaka | Check instrumentation and flag timing peaks |
| 3 | 16–18 | Amina Velin | Compare two other archived seeds |
| 4 | 16–18 | Amira Sato | Retain the leadership legitimacy study |
| 5 | 08–10 | Jiro Tanaka | Examine new runs and first crossings |
| 6 | 08–10 | Varya Lin | Retain the migration study |
| 7 | 08–10 | Alex Thorne | Consider a narrow finding with dissent retained |

The four booked reviews read the relevant metric and range. They do not constitute full scientific analyses. Three open blocks are a sensitivity assumption about competition for senior review time. They do not set chamber capacity. The projected seven 24-hour crew days follow the existing roster. The 22.1-hour reference day in [station purpose](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md) is a separate clock. No crew day is mapped to 240 turns.

## When the plan changes

- With sponsorship and approval, the follow-up uses open blocks on days 3, 5 and 7. All four bookings stand. The final review accepts only the timing observation in this fixture.
- Without sponsorship all three blocks stay open. With no signal, the negative control also leaves them open.
- A day 3 cancellation pushes comparison to day 5 and mechanism review to day 7. Final review remains pending. A day 5 evidence gap also carries review forward.
- Explicitly releasing day 4 after cancellation permits completion but leaves Sato's study outstanding. A missing endorsement leaves the decision pending even with all observations complete.

The study reuses 8N's imported 8H command review, 8M stable roster, and 8F proposal and duty windows. Thorne's presence is tested only for the disposition. Aurora and ethics concurrence are positive fixtures. No project rule requires command attendance at every scientific session. Unavailability here defers ordinary work and changes nothing about automatic emergency succession. The operator remains nonmilitary and unspecified.

## Evidence and scope

Parent 6c7df4fd314d435e6bd1d31fd7914bed92a3dd4c. Use the 8N layout and PYTHONHASHSEED=0. Run the linked Python study then the tests. The output includes the archive digest, seed, turn, counts, pending work and disposition. Fresh runs use a private readout of [run_seed](../tools/observatory_240_cycle.py) with the original harvest and writeback in memory. They are computed once and shared across scheduling comparisons. No L2 event writes into station state.

This is a read-only instrument and allocation study. No crew actor independently chose an agenda. No live immersive voyage, room turnover, guaranteed staff availability, full watch transfer, recurring future booking or deployment was demonstrated. The 8N access, bilateral relief and technical continuity checks remain separate. No canon changes.
