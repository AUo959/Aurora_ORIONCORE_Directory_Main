# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T21:52:55.661231-04:00`
- Generated at (UTC): `2026-03-09T01:52:55.661231+00:00`
- Seed: `42`
- Previous turn: `43`
- Current turn: `44`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1512`

## Current Snapshot
- Summary: `Turn 44: stability=0.419, risk=0.590, v3_events=35`
- Stability index: `0.419040`
- Risk index: `0.590175`
- V3 event count: `35`

## Component Metrics
- Avg population stability: `0.258420`
- Avg leader legitimacy: `0.317048`
- Avg trust: `0.533914`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.007480`
- 3-turn risk slope: `-0.001413`
- 6-turn stability volatility: `0.006997`
- 6-turn risk volatility: `0.003348`
- 6-turn mean event count: `34.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.590 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.419 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.008 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.008 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0075 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.008278`
- Risk delta: `+0.007687`
- Prior summary: `Turn 43: stability=0.427, risk=0.582, v3_events=33`

## Next Step
- Next automation run should resume from turn `44` and advance one additional turn.
