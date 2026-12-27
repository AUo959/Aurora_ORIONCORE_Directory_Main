# Forecasting GUMAS with its own engine: design and pass marks

| Field | Value |
| --- | --- |
| Date | 2026-12-27 |
| Queue item | `aurora-llm-gumas-engine-forecast` |
| Ruling | RULING-2026-12-27-GUMAS-ENGINE-FORECAST: Travis picked "Forecast with the engine" on the card "Forecast GUMAS with its own engine instead of training another model?" (2026-12-27 13:09 UTC). State-model training is paused; this work costs $0 |
| Layer | L2 (GUMAS) only. Drawn worlds are generator choices, not canon |
| Training | None. `first_slice.model_training_authorized` stays false |
| Status | Written after a trial on 60 training worlds and before any validation or test world was forecast or scored |

## 1. Question

Earlier work showed that a copy of the true engine forecasts better than any table or model. That copy knows everything.
Can a forecaster that sees only the shown part of the state, and has to guess the rest, still beat the untrained lookup
tables?

## 2. Which GUMAS this forecasts

The plain engine, `engine_advanced.GUMASAdvancedEngine`, because it made every asm dataset. The June 2026 governance
mechanics (faction memory, war weariness, succession, homeostat; `tools/mech_gov_001.py`) are not in it: they are used
by `tools/gumas_memory_run.py` and `tools/observatory_240_cycle.py` only. A result here says nothing about runs made
with those mechanics. Forecasting them would need this forecaster to step that richer loop, and data made with it.

## 3. What the forecaster cannot see

| Part | Seen? | How it is guessed |
| --- | --- | --- |
| Faction and conflict fields of the world slice, treaties | Yes, unless the scene hides them | Taken over exactly after every turn |
| Hidden factions or conflicts | No | Drawn from the asm-003 start-world prior, then played forward |
| Leaders' stress and bias, technology, population, spy networks, unrest | Never | The engine's standing cast, then played forward beside the shown turns |
| Internal pressure and mediation in a conflict | Never | Solved from the shown de-escalation odds, whose formula the engine fixes |
| War costs of a conflict that breaks out mid-run | Never | The engine's rise at a middling severity |
| The dice | Never | Own dice, far from every data and branch seed |

The method: 64 guesses. Out of 1,024 drawn knob settings, keep the 64 that fit the shown starting factions best. Step each
guess beside the observed turns, taking over the shown values each time. To forecast, copy the guesses and run them ahead.
The state forecast is their median; the event forecast is the share of guesses in which an event happens.

**Assumed knowledge.** The forecaster knows the engine's rules, its standing cast, the shape of the start-world prior
(jitter 0.15) and the event schedule, which is a contract input. It does not get the family id, seeds, knobs, labels or
any hidden value; a test changes all of those and checks that the forecast stays the same. Part of its lead over the
tables comes from this knowledge: the tables ignore scheduled events. The wide test worlds (jitter 0.25) show what a
wrong prior costs.

## 4. Test

- **Data:** sealed asm-003. Tables and event rates come from the 600 training worlds. Validation has 100 worlds. The test
  has 100 standard worlds, which are gated, and 100 wide worlds, which are only reported.
- **Origins and horizons:** before turn 1 (20 turns ahead), before turns 6 and 11 (10 turns ahead).
- **Scenes:** nothing, every second faction, all factions, or all conflicts and treaties hidden.
- **State:** mean absolute error over the faction and conflict fields that exist at the start, at 1, 5, 10 and 20 turns.
  The comparison is the run-7 phase table for seen fields and the training median of the target turn for hidden ones.
- **Events:** share of the turn clock's avoidable Brier error that disappears over the first 5 turns, against the odds of
  64 copies of the true engine. The step on which a scheduled event is injected is left out, since it echoes as its own
  label.
- **Blend:** with 64 guesses the event shares are noisy, so they are averaged with the clock's rates. The weights (0.5,
  0.5, 0.4 and 0.3 for nothing, every second faction, conflicts and all factions hidden) were picked on the 60 trial
  worlds and are fixed.
- **Order:** validation first. The test split is forecast and scored once, with no change after validation other than a
  bug fix, which would be reported.

## 5. Trial on training worlds

60 training worlds with 32 guesses, tables fitted on the other 540:

| Hidden | State error saved against the tables | Avoidable event error removed (blend 0.4) |
| --- | --- | --- |
| Nothing | 15 to 29% | 0.46, 0.34, 0.22 (turns 1, 6, 11) |
| Every second faction | 3 to 16% | 0.35, 0.29, 0.18 |
| All conflicts and treaties | 5 to 22% | 0.33, 0.16, 0.09 |
| All factions | -2 to 7% | -0.05, 0.11, 0.07 |

With every faction hidden, almost nothing shown says how the factions stand, so no gain is expected there.

## 6. Pass marks

Every line must hold at every origin and horizon on the 100 standard test worlds. Where a gain is asked for, it must also
exceed two standard errors (leave one world out).

| Hidden | Least state error saved | Least avoidable event error removed |
| --- | --- | --- |
| Nothing | 10% | 0.15 |
| Every second faction | 2% | 0.10 |
| All conflicts and treaties | 2% | 0.05 |
| All factions (guard against harm) | -5% | -0.10 |

A pass means the engine forecaster replaces the tables as the state and event forecast for plain-engine GUMAS. It opens
no training, no serving and no release. A fail is reported as it stands.
