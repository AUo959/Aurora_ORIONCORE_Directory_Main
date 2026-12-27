# ASM G3 event gate: predeclaration for run 4 (2026-12-13)

**RULING-2026-12-13-ASM-G3-EVENT-METRIC.** The owner chose "Add a probabilistic event gate" on the decision card at 2026-12-13T02:46:24Z. Card text: run 4 is also judged on how well it predicts each event's odds (Brier score against the frequency baseline). The threshold is set and committed before any run. State stays judged as now.

Evidence for the choice: `ASM_EVENT_CEILING_AND_DATA_PLAN__2026-12-13.md`. GUMAS events are random draws inside the engine, so the old +0.02 micro-F1 margin sits at or near the estimated full-state oracle gain on several families (sampled estimates, not proven bounds).

## Gate (metric version asm-eval-metrics/0.2.0, harness asm-eval-harness/0.2.0)

This gate is scored on the test split, as before. Each check compares the candidate with the best baseline (no_change, empirical_frequency or persistence) on the same split.

| Check | Bar | Change |
|---|---|---|
| State MAE | At least 5% below the best baseline | Unchanged |
| **Event Brier skill** | `1 - Brier(candidate) / Brier(best baseline)` ≥ **0.03** | New |
| Event micro-F1 | Not below the best baseline (margin 0.0) | Was +0.02 above the best baseline |
| Invalid transitions | ≤ 1% | Unchanged |

How each check reads the card:
- "Also judged on the odds": the Brier bar is the event requirement. Micro-F1 remains a guard: the model may not emit worse event lists than the best baseline.
- The +0.02 F1 margin is retired, because the noise study estimates it sits at or near the full-state ceiling on several families, so passing it would depend heavily on sampling luck. Runs 1 to 3 were judged under metric 0.1.x, and their receipts are unchanged.

## Brier definition

- For each valid episode and each label in the vocabulary, the error term is `(p - y)^2`.
  - The vocabulary is fixed per split: the train-split labels plus every label that occurs anywhere in the scored split. Each label is therefore scored on its negative episodes too, so a label that appears only in the held-out family is not rewarded for overconfident predictions.
  - `y` is 1 when the teacher emitted the label.
  - `p` is the prediction's `event_probabilities[label]`, clipped to [0, 1]. A prediction without a probability for a label scores 1 when it lists the label in `event_labels`, and 0 otherwise.
- Baselines:
  - empirical_frequency predicts the train-split rate of each label.
  - persistence and no_change predict hard 0/1.
- A candidate with no Brier value cannot pass.

## Why 0.03

The full-state oracle uses the replicate-rollout probabilities from the noise study (12 seeds × 20 turns, K = 40, per family). It is scored against the frequency baseline fitted on the five train families (300 seeds each):

| Family | Frequency Brier | Oracle Brier | Oracle skill |
|---|---|---|---|
| canonical | 0.0994 | 0.0878 | 0.117 |
| SCN-0805 | 0.0990 | 0.0863 | 0.128 |
| SCN-0903 | 0.1014 | 0.0907 | 0.105 |
| SCN-0307 | 0.1072 | 0.0946 | 0.118 |
| SCN-0005 | 0.1036 | 0.0891 | 0.140 |
| SCN-0009 | 0.0996 | 0.0842 | 0.154 |
| SCN-0006 | 0.0961 | 0.0836 | 0.130 |

- Persistence (about 0.19) and no_change (about 0.38) are far worse, so the frequency baseline sets the bar in practice.
- A bar of 0.03 is under a third of the estimated oracle skill on the hardest family (0.105). The oracle values are sampled estimates, not bounds. A model that sees only public state, without the hidden leader variables, has a lower ceiling than the oracle. Under this bar it has to beat the base rates by a real margin.
- The K = 40 estimate makes the oracle Brier slightly too high, so the true ceiling is a little above these values.
- Reference baselines on asm-002c under metric 0.2.0:
  - Test (SCN-0006): frequency 0.0979, persistence 0.1845.
  - Validation: frequency 0.1052.
- No candidate model was scored under metric 0.2.0 before this bar was set.

## Scope and what remains for run 4

- Layer: L2 only (GUMAS events). See "Layer scope" in the plan receipt.
- Candidate predictions should carry `event_probabilities` (label → p). Without them, hard labels are scored as 0/1 and will usually fail the Brier bar.
- Run 4 also needs:
  - a fresh held-out family (SCN-0005, 0006 and 0009 are already seen);
  - preferably the replicate-rollout probability targets (queue `aurora-llm-asm-event-probability-targets`);
  - a new owner go.
