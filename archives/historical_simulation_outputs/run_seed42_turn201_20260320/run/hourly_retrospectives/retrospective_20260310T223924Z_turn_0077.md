# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-10T18:39:24.876377-04:00`
- Generated at (UTC): `2026-03-10T22:39:24.876377+00:00`
- Seed: `42`
- Previous turn: `76`
- Current turn: `77`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2722`

## Current Snapshot
- Summary: `Turn 77: stability=0.353, risk=0.655, v3_events=41`
- Stability index: `0.353236`
- Risk index: `0.654989`
- V3 event count: `41`

## Component Metrics
- Avg population stability: `0.088271`
- Avg leader legitimacy: `0.290952`
- Avg trust: `0.540221`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.003882`
- 3-turn risk slope: `0.003495`
- 6-turn stability volatility: `0.005365`
- 6-turn risk volatility: `0.004716`
- 6-turn mean event count: `39.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.006 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.006 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0035 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0039 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.006367`
- Risk delta: `+0.006084`
- Prior summary: `Turn 76: stability=0.360, risk=0.649, v3_events=34`

## Next Step
- Next automation run should resume from turn `77` and advance one additional turn.
