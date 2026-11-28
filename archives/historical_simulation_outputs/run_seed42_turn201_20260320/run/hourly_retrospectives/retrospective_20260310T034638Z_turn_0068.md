# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-09T23:46:38.291316-04:00`
- Generated at (UTC): `2026-03-10T03:46:38.291316+00:00`
- Seed: `42`
- Previous turn: `67`
- Current turn: `68`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2380`

## Current Snapshot
- Summary: `Turn 68: stability=0.381, risk=0.644, v3_events=44`
- Stability index: `0.381341`
- Risk index: `0.643517`
- V3 event count: `44`

## Component Metrics
- Avg population stability: `0.168849`
- Avg leader legitimacy: `0.292381`
- Avg trust: `0.538119`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.004829`
- 3-turn risk slope: `0.004759`
- 6-turn stability volatility: `0.003746`
- 6-turn risk volatility: `0.003730`
- 6-turn mean event count: `39.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.644 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.381 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.006 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.006 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0048 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0048 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.005908`
- Risk delta: `+0.006017`
- Prior summary: `Turn 67: stability=0.387, risk=0.638, v3_events=39`

## Next Step
- Next automation run should resume from turn `68` and advance one additional turn.
