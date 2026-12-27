# ASM run 2: event-label diagnosis (2026-12-12)

**Finding: run 2 missed G3 on events because it picked one hard mode per label on a single validation family, and several of those picks reversed on the test family.** A count-based event head pooled over all train families does better on most held-out families. Nothing here trains a model: the statistics are label counts on the sealed asm-002b shards, of the same kind as the harness's empirical-frequency baseline.

## 1. How run 2 chose labels

Run 2 picked, per label, whichever of persistence, always, never and ridge had the fewest false positives plus false negatives on validation (SCN-0005). Two problems follow:

- **One family decides.** Base rates move between families, so a label near 50% flips between "always" and "persistence". For example, `gumas.trade_agreement` fires on 68% of SCN-0005 turns and 83% of SCN-0009 turns. Validation chose persistence (cost 48 against 78 for always). On test, persistence cost 72 against 42 for always.
- **The cost is not the metric.** G3 scores micro-F1, which rewards a true positive more than it penalizes a false positive. With F1 near 0.81, emitting a label pays off once its probability is above about 0.4, not 0.5.

Also, on the first turn of each stream, persistence has no previous turn. The three labels that fire on every turn (`INTELLIGENCE_COMPROMISE`, `POPULATION_MIGRATION` and `SURVEILLANCE_EXPANSION`) each lose 12 true positives there.

## 2. Structure in the labels (asm-002b, all six families, 1,440 episodes)

| Pattern | Labels |
|---|---|
| Fire on every turn | INTELLIGENCE_COMPROMISE, POPULATION_MIGRATION, SURVEILLANCE_EXPANSION |
| Fixed turn | TECH_NODE_UNLOCKED (turn 1 only), mediation_offer (turn 5 only) |
| Late onset | REFUGEE_CRISIS (≥ 92% from turn 6), MASS_CONSCRIPTION (from turn 10), CIVIL_WAR_ONSET (from turn 14) |
| Sticky | trade_agreement, DIPLOMATIC_AGREEMENT, TECH_DIFFUSION, infrastructure_investment |
| Rare and noisy | cultural_movement, rebellion_onset, technology_breakthrough, ultimatum pair |

## 3. Candidate event heads, leave one family out

Train = the asm-002b train families other than the held-out one; scores are micro-F1 on the held-out family.

| Held out | Empirical baseline | Persistence | Markov, threshold 0.4 | Markov + pure turn rules, threshold 0.4 |
|---|---|---|---|---|
| canonical | 0.7810 | 0.7163 | 0.8111 | 0.8146 |
| SCN-0805 | 0.7967 | 0.8043 | 0.8410 | 0.8449 |
| SCN-0903 | 0.7735 | 0.7062 | 0.8035 | 0.8065 |
| SCN-0307 | 0.7988 | 0.7228 | 0.8154 | 0.8197 |
| SCN-0005 | 0.7980 | 0.7477 | 0.8071 | 0.8113 |
| SCN-0009 | 0.8140 | 0.7281 | 0.8138 | 0.8211 |

- **Markov:** p(label | previous turn had it), p(label | previous turn lacked it) and p(label | first turn), each with a Laplace prior.
- **Pure turn rules:** a cell of (label, turn, previous state) seen at least 24 times in train, where the label always or never fired, is used as 1 or 0.
- Conditioning every label on the turn overfit: with 36 episodes per turn per family, F1 fell on 4 of 6 families. Only the pure cells are kept.

The chosen head (last column) beats the empirical baseline by +0.034, +0.048, +0.033, +0.021, +0.013 and +0.007, a mean of +0.026. The G3 bar is +0.020 over the best baseline. **A pass on a fresh family is plausible but not assured** (INFERRED).

## 4. Run-3 design that follows

- **State:** unchanged from run 2, which passed G3 with a 28% margin.
- **Events:** the Markov head plus pure turn rules, fitted on all train families. One emit threshold is chosen on validation by micro-F1 from {0.30, 0.35, 0.40, 0.45, 0.50}. Code: `tools/asm_run3_events.py`, `tools/asm_run3_train.py`, `catalog/asm_run3_config.json`.
- **Data (asm-002c):** SCN-0009 joins train (it has been scored, so it is no longer held out), SCN-0005 stays validation, and fresh Core-set SCN-0006 "The Infiltration Test" is the test family. SCN-0006 was never used for any choice above.
