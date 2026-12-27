# ASM-003 design: varied start worlds first, interventions as coverage (2026-12-27)

Status: DESIGN (queue item `aurora-llm-asm-varied-intervention-dataset`). Section 4 is APPROVED for internal generation (RULING-2026-12-27-ASM-003-LICENSE, section 7). Section 5 stays a proposal until a run is approved. No model was trained for this document.
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only.

## 1. Summary

1. **Interventions change state, but they are not a learning problem.** A fixed table of average changes explains at least 93% of what one injected event does to state, on held-out families and pooled over event types.
2. **No effect of one injected event on event odds could be measured** once the event's own label is left out.
3. **Varied start worlds matter more.** They raise the most a perfect forecaster can gain over the turn clock from 0.6% to 2.6% at turn 1, and from 1.7% to 4.8% at turn 6 (Brier skill).
4. **That limit is still low.** Most GUMAS events are dice rolls. A model that captures 20 to 40% of the limit improves the clock's Brier score by 2% at most.
5. **The engine is already the perfect forecaster when the full state is known.** 32 copies over 10 turns take about one second. A learned model is only worth more than that where part of the state is hidden, or where the engine cannot run.

Point 1 corrects the run 7 receipts, which treated the missing intervention data as the main gap.

## 2. What was measured

Tools: `asm_intervention_study.py` and `asm_drawn_worlds.py` in `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/`. Engine rollouts only, on families already seen and world seeds from 10000.

- Each expected value is estimated twice with separate dice, and squared sizes multiply the two estimates. Noise then averages to zero.
- A "sham" arm injects nothing and uses other dice. It shows how large pure noise looks.
- Effects: 8 training and 4 held-out families, 4 worlds each, 32 copies, injected at turn 5 or 11, severity 0.6, 16 event arms.
- Sizes below are x 1000, on held-out families, pooled over the 16 arms. "Bare world" is how far a world without the event differs from the training average, which is the signal state alone carries.

### 2.1 What the engine accepts

Of 17 event types, 11 have a handler. `LEADER_CHANGE`, `TREATY_PROPOSAL`, `INTELLIGENCE_LEAK`, `HUMANITARIAN_CRISIS`, `INTERNAL_COUP` and `CUSTOM` do nothing. `TREATY_VIOLATION` at severity 0.6 changed nothing in any world tested.

### 2.2 One event (`effects_once.json`)

| Injected at | Quantity | Step 1 | Step 5 | Left after the table, step 5 | Bare world, step 5 |
| --- | --- | --- | --- | --- | --- |
| Turn 5 | State | 33.9 | 39.2 | 1.5 (4%) | 24.5 |
| Turn 11 | State | 32.6 | 36.8 | 2.4 (7%) | 29.3 |
| Turn 5 | Event odds | 4.1 | 6.5 | not resolved | 34.9 |
| Turn 11 | Event odds | 5.4 | 2.4 | not resolved | 69.6 |

- The event sizes are inside the noise: the sham arm alone ranges from -21 to 25.
- Exceptions on state, where the table leaves more: escalating an existing conflict (14 to 27% at step 5), a shock to an already weak economy and the asm-001 mediation offer at turn 11 (about 21% each). These depend on the conflict's phase, on a floor in the handler, or on whether mediation was already open.

### 2.3 The same event five turns in a row (`effects_five_turns.json`)

- State: the size grows to 269 at step 5, and the table still explains 97 to 99%.
- Event odds: steps 6 to 10 average 11 against a bare-world 18. The sham arm averages -2 but swings from -31 to 35, so this is a hint, not a result.

### 2.4 Start worlds (`start_worlds.json`)

Best possible Brier skill over the turn clock, steps 1 to 5, 48 worlds per row, with the jackknife standard error:

| Start worlds | From turn 1 | From turn 6 | From turn 11 |
| --- | --- | --- | --- |
| One family (one start world) | 0.000 (0.001) | 0.020 (0.004) | 0.033 (0.004) |
| The families used so far | 0.006 (0.002) | 0.017 (0.004) | 0.034 (0.004) |
| Random knobs | 0.027 (0.003) | 0.037 (0.005) | 0.055 (0.006) |
| **Random knobs and per-faction jitter** | **0.026 (0.003)** | **0.048 (0.006)** | **0.054 (0.005)** |

The gain over the families used so far is clear at all three turns (3 or more standard errors). Jitter adds little over random knobs alone.

### 2.5 A trap in the labels

On the turn an event is injected, the engine lists it among that turn's events. Every sealed dataset therefore carries `gumas.mediation_offer` at turn 5. So far this was harmless, because the clock knows it too. With varied timing it would give any model that copies its input a large free gain over the clock. **The injected event's own label must not be scored on that turn.**

### 2.6 Correction made in review

Codex found two errors in the first version of the tool, before this design merged. One table was subtracted from both halves, which let its noise into the residual, and an event's own label was left out on every step instead of only on injection steps. Both are fixed and tested, and all three reports were regenerated. Start worlds now use the draw code asm-003 will use. No conclusion changed.

## 3. Consequences

- Interventions stay in the data so the state tables can cover them, not as the reason to train.
- Start worlds should be drawn, not read from scenario cards. This also ends the shortage of unused cards, and drawn worlds contain no card text or card-derived setting.
- One fixed family per test gave captured shares from 0.123 to 0.404 for the same model. A test set of many start worlds measures the typical case instead.

## 4. Dataset asm-003 0.1.0

| Item | Value |
| --- | --- |
| Start world | Canonical GUMAS state, six knobs drawn uniformly from 0 to 1, then each faction's economy, stability, military, reputation and trust shifted by up to 0.15, and each conflict's phase drawn from tension, escalation and open conflict |
| Label | Generator choice, not canon. No scenario card is used |
| Train | 600 streams, one start world each, world seeds 30000-30599 |
| Validation | 100 streams, 30600-30699 |
| Test | 100 streams, 30700-30799, same distribution, never scored before the one evaluation |
| Wide test | 100 streams, 30800-30899, jitter 0.25. Reported, not gated |
| Interventions | Half the streams have none. The other half have one event at a turn drawn from 2 to 15: one of 10 types (the 11 with a handler, minus treaty violation), severity 0.3 to 0.9, valid parties drawn at random |
| Sidecars | One-step event odds (32 copies) for all streams. Branch odds (64 copies) from turns 1, 6 and 11, and paired runs without the event, for validation and test |
| Splits | Each start world is its own family, so no start world crosses a split |
| Host, cost, storage | CPU, about an hour (asm-002d took 45 minutes for 650 streams), $0. Shards stay outside Git (TR-10) |

The generator needs three additions: drawn families, per-stream interventions, and a leakage check that compares start worlds rather than family names. Earlier grid hashes must not change.

## 5. Proposed test for the next event model: metric `asm-eval-metrics/0.6.0`

Metrics 0.2.0 to 0.5.0 and their results stay as they are.

| Check | Bar | Why |
| --- | --- | --- |
| Captured share of the event gain, steps 1 to 5, mean over turns 1, 6 and 11 | at least 0.20 | Twice the old bar |
| The same, lower end of the 95% bootstrap interval over start worlds | at least 0.10 | A thin pass on a few worlds no longer counts |
| The same, at each of turns 1, 6 and 11 | above 0 | No origin made worse than the clock |
| The same mean, minus frozen run 7 on the same streams | at least 0.05 | Tests what the new run trains |
| State error against the best untrained table (phase table plus an effect table by event type and party role) | at most 1.0 x | State stays untrained unless a model beats the table |
| Size of the error in predicted event effects on state, against predicting no effect | at most 0.25 x | A table should pass this. It catches a model that ignores interventions |
| Injected event's own label | not scored on its turn | Section 2.5 |
| Invented fields, invalid transitions, invariant violations | as in 0.5.0 | Unchanged |

**Disclosure.** These bars were written knowing run 7's captured shares on two families (0.404 and 0.123) and the section 2 results. No model has been scored on drawn worlds. The role-keyed effect table has not been built, so the 0.25 bar is a judgement. It may be changed on validation data before the test set is scored, and not after.

## 6. Hidden information

If the forecaster sees the full state, the engine beats any model (section 1, point 5). The case where learning can win is a forecaster that sees only part of the state, as the contract's evidence masks already allow. With one start world per family that case was weak, because hidden fields could be looked up by turn. With drawn worlds they cannot.

Asm-003 stores the full state, so a mask can be applied afterwards without generating new data. **Before any run on it, measure on the training split how much worse the tables get when conflicts or factions are hidden.** If the loss is large, the next run should target hidden state. If it is small, the case for more ASM training is weak, and this program should say so.

## 7. Decision

**RULING-2026-12-27-ASM-003-LICENSE** (Travis, decision card, 2026-12-27 04:38:29 UTC): chose "License and generate the data" on "Generate the new varied-worlds data next, without training on it yet?". The option read: "Licenses asm-003 for internal use. I build, seal and measure it: $0, about 1 to 2 hours of computing. Any training run comes back to you."

It covers asm-003 for internal use, and generating, sealing and measuring it. It does not cover training, scoring a model on the test streams, or public release. The data contains no scenario-card text or card-derived setting, so there is no third-party material to review.

The options were:

| Option | What it means |
| --- | --- |
| **A. License asm-003 for internal use (recommended)** | Build, review, generate and seal the data, then measure section 6. No training. A run needs its own go, with those numbers |
| B. Forecast with the engine | Pause ASM training. Design forecasts that copy and run the engine directly. Best where the full state is known |

A and B do not exclude each other. A costs an hour or two of CPU time and helps settle whether more training is worth it.

## 8. Limits

- One severity, 16 arms and 16 held-out worlds. Small effects on event odds, below about a sixth of the bare-world signal, cannot be ruled out.
- State sizes leave out `turns_active`, a turn counter that would swamp fields between 0 and 1. Fields created after the injection, such as a new conflict, are not measured either.
- The start-world study used 48 worlds and steps 1 to 5 only.
