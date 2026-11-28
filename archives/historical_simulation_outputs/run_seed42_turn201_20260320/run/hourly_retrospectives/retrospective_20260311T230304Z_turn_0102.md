# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-11T19:03:04.815885-04:00`
- Generated at (UTC): `2026-03-11T23:03:04.815885+00:00`
- Seed: `42`
- Previous turn: `101`
- Current turn: `102`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3643`

## Current Snapshot
- Summary: `Turn 102: stability=0.340, risk=0.668, v3_events=38`
- Stability index: `0.339546`
- Risk index: `0.668287`
- V3 event count: `38`

## Component Metrics
- Avg population stability: `0.054886`
- Avg leader legitimacy: `0.290000`
- Avg trust: `0.533345`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002727`
- 3-turn risk slope: `0.002644`
- 6-turn stability volatility: `0.002269`
- 6-turn risk volatility: `0.002335`
- 6-turn mean event count: `37.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.668 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.340 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0026 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0027 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.000688`
- Risk delta: `+0.000673`
- Prior summary: `Turn 101: stability=0.340, risk=0.668, v3_events=35`

## Next Step
- Next automation run should resume from turn `102` and advance one additional turn.
