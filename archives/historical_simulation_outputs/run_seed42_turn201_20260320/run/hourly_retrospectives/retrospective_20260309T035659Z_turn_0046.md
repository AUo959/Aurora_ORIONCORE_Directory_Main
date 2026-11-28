# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T23:56:59.635133-04:00`
- Generated at (UTC): `2026-03-09T03:56:59.635133+00:00`
- Seed: `42`
- Previous turn: `45`
- Current turn: `46`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1588`

## Current Snapshot
- Summary: `Turn 46: stability=0.417, risk=0.609, v3_events=39`
- Stability index: `0.417118`
- Risk index: `0.608828`
- V3 event count: `39`

## Component Metrics
- Avg population stability: `0.251865`
- Avg leader legitimacy: `0.318000`
- Avg trust: `0.534263`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.000941`
- 3-turn risk slope: `0.009414`
- 6-turn stability volatility: `0.008436`
- 6-turn risk volatility: `0.008068`
- 6-turn mean event count: `34.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.609 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.417 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.015 (threshold +0.005).`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0094 exceeds +0.0025.`

## Drift From Prior Run
- Stability delta: `+0.001729`
- Risk delta: `+0.015050`
- Prior summary: `Turn 45: stability=0.415, risk=0.594, v3_events=37`

## Next Step
- Next automation run should resume from turn `46` and advance one additional turn.
