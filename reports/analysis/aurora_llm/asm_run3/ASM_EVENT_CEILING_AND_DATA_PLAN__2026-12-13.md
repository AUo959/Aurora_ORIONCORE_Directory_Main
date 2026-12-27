# ASM events: data volume, noise ceiling, and a plan for continuous simulation output (2026-12-13)

**Finding: the event F1 gate is limited mainly by randomness inside the simulator, not by data volume or the model.** GUMAS draws most events as weighted coin flips each turn. A sampled full-state predictor (event probabilities estimated from 40 replicate rollouts per state, including the hidden leader variables) beats the frequency baseline by only an estimated +0.017 to +0.035 F1 (mean +0.026). These are empirical estimates, not proven upper bounds. The G3 event bar is +0.020. More data helps the current head, but only up to about half of that ceiling gap.

No model was trained for this. The numbers come from engine rollouts and label counts, generated locally and kept outside Git.

## 1. More data (volume), same event head

Engine-only rollouts: 300 seeds per family across 7 families (2,100 streams, 42,000 turns, 82 s on one CPU). The run-3 event head was trained on the five train families and scored on SCN-0006 using all 300 of its seeds (6,000 turns).

| Seeds per train family | Frequency baseline | Run-3 event head | Gain |
|---|---|---|---|
| 12 (current datasets) | 0.8166 | 0.8147 | −0.002 |
| 50 | 0.8166 | 0.8303 | +0.014 |
| 150 | 0.8166 | 0.8301 | +0.014 |
| 300 | 0.8166 | 0.8272 | +0.011 |

| Train families (150 seeds each) | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| Gain on SCN-0006 | +0.010 | +0.011 | +0.011 | +0.014 |

Volume matters up to about 50 seeds per family, then flattens. Adding families helps a little.

## 2. Noise ceiling (estimated, not a bound)

From each of 12 seeds × 20 turns × 7 families, the full engine was copied and stepped one turn 40 times with fresh random seeds. That gives each event's true probability in that exact state. The "oracle" emits an event when its probability is above the threshold and is scored against what actually happened.

| Family | Frequency baseline | Oracle (full state) | Oracle gain |
|---|---|---|---|
| canonical | 0.8103 | 0.8370 | +0.027 |
| SCN-0805 | 0.8071 | 0.8395 | +0.032 |
| SCN-0903 | 0.8063 | 0.8230 | +0.017 |
| SCN-0307 | 0.7980 | 0.8199 | +0.022 |
| SCN-0005 | 0.8049 | 0.8348 | +0.030 |
| SCN-0009 | 0.8081 | 0.8431 | +0.035 |
| SCN-0006 | 0.8115 | 0.8382 | +0.027 |

The noisiest labels are infrastructure_investment, economic_shock, trade_agreement, rebellion_onset and technology_breakthrough. Each is close to a coin flip given the state (mean min(p, 1−p) between 0.22 and 0.43). Four labels are fully deterministic.

**Reading:** a model that sees only the public world state can at best approach these oracle numbers, and the hidden leader variables push its ceiling lower. These are estimates: Monte Carlo error (K = 40), the threshold grid and 240 evaluation turns per family can all leave the sampled oracle below the true optimum, so they do not prove that +0.020 is impossible on any family. They do show the bar sits at or near the estimated ceiling on several families, which makes it a test of luck as much as of the model. Run 3's +0.004 on SCN-0006 is low partly because that family was scored on only 12 streams.

## 3. What would help the learner

| Change | Why | Needs |
|---|---|---|
| **Event probability targets from the simulator** (replicate rollouts per state) | Gives the learner the true event probabilities instead of one coin flip per turn. This is the "digestible output" the learner lacks. | Generator option; dataset version asm-002d; G0–G2 as usual |
| **Volume: 50 to 150 seeds per family** | The learning curve flattens past about 50 seeds. Current datasets have 12. | Mac CPU time only (about 3 min per 1,000 streams with QSFE) |
| **More families** from Core-set SCN cards | Small but steady gain. It also lowers the variance of each test score. | Knob positions per card (generator choice, not canon) |
| **A probabilistic event gate** (Brier or log loss against the frequency baseline) alongside or instead of the micro-F1 bar | F1 on coin-flip labels caps every model near the oracle. A probability score rewards being right about the odds. | **Owner decision** (it changes a predeclared G3 threshold). It must be set before the next run, never after one. |

## 4. Plan for producing simulation output continuously

1. **Nightly battery on the Mac** (recommended first). A launchd job regenerates a sealed dataset from a pinned commit into `~/dev/aurora-asm-data/`, with N seeds × the chosen families and replicate-rollout probability targets. G0, G1 and G1.5 run automatically. G2 needs the license confirmation for any new card set. Only manifests and hashes reach Git. Cost: $0. Fits TR-10.
2. **Aurora's live loop (Vercel)**: not a source for this model. The loop observes Orion Station (L1) state, while every dataset here is L2 GUMAS. Its observations stay telemetry under ASM-INV-012 and could only evaluate a future L1 model (see Layer scope).
3. **Vercel Sandbox for heavy batteries**: not needed at this scale. One Mac CPU produces about 25,000 engine turns a minute. Running it would also move training data off the Mac, which needs an owner decision under TR-10.

## Layer scope (added 2026-12-13)

GUMAS is L2 (galactic simulation). Everything in this receipt, and every ASM dataset and run so far (ASM-001, asm-002a/b/c, runs 1 to 3), is L2:

| Part of an episode | Source | Layer |
|---|---|---|
| World state, `state_delta`, `event_labels` | Root GUMAS advanced engine | L2 |
| Scenario families | `catalog/l2_scenario_seed_catalog.json` cards (generator choice, not canon) | L2 |
| `belief_delta_summary`, `probability_targets` | CloudBank QSFE (QGIA forecast engine) run directly on masked GUMAS evidence | QGIA engine applied to L2 evidence; see open question |

- Nothing here models Orion Station (L1) or the L3 symbolic and ethics mesh. A result on these datasets says nothing about L1.
- QSFE beliefs (resolved by RULING-2026-12-13-AURORA-LLM-LAYERS: "the learner is only for L2"):
  - Canonical design (CloudBank `docs/architecture/QGIA_SIM_BRIDGE.md`) routes QGIA to L2 only through L1 mediation: QGIA → L1 crew and relays → GUMAS.
  - The ASM-002 bridge instead feeds GUMAS evidence straight into QSFE, so its belief values are a generator construct, not an L1-mediated signal. Belief values were model inputs in runs 1 to 3.
  - From run 4 on, the L2 learner drops `belief_delta_summary` and `probability_targets` from its features and targets. asm-002d can then be generated engine-only, without QSFE. Runs 1 to 3 and their receipts are unchanged.
- L1 teacher: not needed for this learner (the same ruling). For the future three-layer Aurora LLM (charter section 1a) it is UNKNOWN; the nearest candidate is CloudBank's governed L1 runtime (`simulation/l1_runtime.py`, `docs/architecture/AURORA_L1_RUNTIME_CONTRACT.md`), which has no ASM adapter; T3 Phase 0 reached preflight, tick 0 only.

## Method notes

- The rollout and volume scripts are engine-only (no QSFE); the seeds are 5000+ for the ceiling and 20000+ for volume. Copying an engine and reseeding its single shared RNG (`engine._rng`) leaves the original stream unchanged.
- The oracle probabilities come from 40 replicates per state, so the oracle F1 is slightly understated.
- The label sets match the adapter's `event_labels` (the set of event types per tick, without interventions).
