# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-09T02:23:30.802120-04:00`
- Generated at (UTC): `2026-03-09T06:23:30.802120+00:00`
- Seed: `42`
- Previous turn: `47`
- Current turn: `48`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1651`

## Current Snapshot
- Summary: `Turn 48: stability=0.412, risk=0.613, v3_events=44`
- Stability index: `0.412327`
- Risk index: `0.613406`
- V3 event count: `44`

## Component Metrics
- Avg population stability: `0.241864`
- Avg leader legitimacy: `0.313524`
- Avg trust: `0.534470`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.002336`
- 3-turn risk slope: `0.002203`
- 6-turn stability volatility: `0.004606`
- 6-turn risk volatility: `0.011192`
- 6-turn mean event count: `34.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.613 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.412 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.007 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.008 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0112 exceeds 0.0100.`

## Drift From Prior Run
- Stability delta: `-0.007646`
- Risk delta: `+0.007225`
- Prior summary: `Turn 47: stability=0.420, risk=0.606, v3_events=19`

## Next Step
- Next automation run should resume from turn `48` and advance one additional turn.
