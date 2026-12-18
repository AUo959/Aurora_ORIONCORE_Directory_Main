# 8Y · How Vel-Surak selects research questions

Offline L2 study on [8X](ORION__REPORT__INDEPENDENT_INVESTIGATION__v1.0__2026-12-17.md) at e79bfc2f24502ed13c4866a2dce78ab015b2acfb. For each notice schedule the 8T model reconstructs the open-hearing path and checks its totals against 8X. The desks receive one period at a time. They cannot see the selected path, future notices or other histories. Their inquiries cannot change these archived decisions.

## One period, two counterexamples

In the mixed run the residential supply desk saw twelve arrivals alongside zero unmet units in period 7. It asked whether the next period with zero unmet units would again bring more than six arrivals. Transport noticed six arrivals with zero backlog growth in period 8 and asked whether the next six-arrival period would again add fewer than twelve equipment units.

Period 9 brought six arrivals, zero unmet units and 24 additional equipment units aboard. Both predictions failed. The desks used different evidence from the same day. Neither test can establish a cause.

Transport had also opened a question in period 4 about zero backlog growth. It ran out of time in period 7. The event recurred in period 8 while a competing question took priority. In period 12 the desk recognized its earlier question and reopened it. The record ends before an answer.

## Controlled comparisons

Each row spans three desks and four twelve-period histories. Starts include reopened questions. A repeat means one matching observation. An abandoned question timed out without a usable recurrence. Open questions at the boundary remain unresolved.

| Conditions | Starts | Reopened | Repeats | Counterexamples | Abandoned | Still open |
|---|---:|---:|---:|---:|---:|---:|
| Paired measures | 32 | 4 | 17 | 2 | 6 | 7 |
| Single measure | 24 | 5 | 15 | 0 | 4 | 5 |
| Other duties in periods 5 and 6 | 28 | 1 | 14 | 1 | 8 | 5 |
| No archive | 32 | 0 | 17 | 2 | 6 | 7 |

Single-measure investigators can only ask about recurrence. Their lack of counterexamples follows from the question format. Archive access restored provenance in four cases. No rejected prediction recurred exactly in these histories. Only a synthetic regression exercises the rule that redirects attention after a previous counterexample.

## Assumptions and limits

Transport sees new arrivals and equipment backlog growth. Trade sees backlog growth and unmet units. Residential supply sees unmet units and arrivals. Only the first measure in each pair is available in the single-measure comparison. Secondary access is a proposed permission. The frequency and expenditure desks remain outside this study.

Each desk compares current values with the median of the three previous observations. It ranks absolute deviations divided by the largest absolute recent value with a floor of one. Ties favor the first field. With two deviations the larger supplies the trigger and the other supplies a directional prediction against its frozen median. With one deviation it asks about exact recurrence. One active question occupies the desk for up to three subsequent periods. Opening or testing costs one slot. Duty periods preclude work but routine records persist. A previously disproved pair reverses priority on an exact repeat.

These are deterministic research heuristics. The software supplies the observation fields and question forms. No specific metric pair, threshold value or outcome is supplied to the generic selection function. No autonomous scientific reasoning, institutional communication or live GUMAS behavior is demonstrated. No canon or deployment changes.

Run [analysis](../tools/ORION__ANALYSIS__RESEARCH_PRIORITIES__v1.0__2026-12-17.py) then [tests](../tests/ORION__TEST__RESEARCH_PRIORITIES__v1.0__2026-12-17.py) using the 8X environment. Inspect [event records](../catalog/ORION__RESULTS__RESEARCH_PRIORITIES__v1.0__2026-12-17.json) or open the [research log](ORION__MODEL__RESEARCH_PRIORITIES__v1.0__2026-12-17.html). A next experiment could compare isolated desks with desks that exchange a dated counterexample at a real cost.
