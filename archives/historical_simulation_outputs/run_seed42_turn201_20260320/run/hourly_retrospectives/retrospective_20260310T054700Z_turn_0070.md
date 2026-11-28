# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-10T01:47:00.094413-04:00`
- Generated at (UTC): `2026-03-10T05:47:00.094413+00:00`
- Seed: `42`
- Previous turn: `69`
- Current turn: `70`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2449`

## Current Snapshot
- Summary: `Turn 70: stability=0.379, risk=0.646, v3_events=35`
- Stability index: `0.379471`
- Risk index: `0.646062`
- V3 event count: `35`

## Component Metrics
- Avg population stability: `0.152003`
- Avg leader legitimacy: `0.305476`
- Avg trust: `0.538508`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.000765`
- 3-turn risk slope: `0.001031`
- 6-turn stability volatility: `0.004647`
- 6-turn risk volatility: `0.004776`
- 6-turn mean event count: `38.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.646 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.379 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.007 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.007 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `-0.006947`
- Risk delta: `+0.006966`
- Prior summary: `Turn 69: stability=0.386, risk=0.639, v3_events=34`

## Next Step
- Next automation run should resume from turn `70` and advance one additional turn.
