# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T22:53:17.537010-04:00`
- Generated at (UTC): `2026-03-09T02:53:17.537010+00:00`
- Seed: `42`
- Previous turn: `44`
- Current turn: `45`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1549`

## Current Snapshot
- Summary: `Turn 45: stability=0.415, risk=0.594, v3_events=37`
- Stability index: `0.415390`
- Risk index: `0.593778`
- V3 event count: `37`

## Component Metrics
- Avg population stability: `0.248785`
- Avg leader legitimacy: `0.316190`
- Avg trust: `0.533832`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.005805`
- 3-turn risk slope: `0.005889`
- 6-turn stability volatility: `0.008728`
- 6-turn risk volatility: `0.003818`
- 6-turn mean event count: `34.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.594 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.415 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0059 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0058 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.003650`
- Risk delta: `+0.003603`
- Prior summary: `Turn 44: stability=0.419, risk=0.590, v3_events=35`

## Next Step
- Next automation run should resume from turn `45` and advance one additional turn.
