# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-10T09:44:15.150300-04:00`
- Generated at (UTC): `2026-03-10T13:44:15.150300+00:00`
- Seed: `42`
- Previous turn: `72`
- Current turn: `73`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2565`

## Current Snapshot
- Summary: `Turn 73: stability=0.365, risk=0.661, v3_events=43`
- Stability index: `0.364872`
- Risk index: `0.660540`
- V3 event count: `43`

## Component Metrics
- Avg population stability: `0.112534`
- Avg leader legitimacy: `0.301810`
- Avg trust: `0.539770`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.003564`
- 3-turn risk slope: `0.003770`
- 6-turn stability volatility: `0.007048`
- 6-turn risk volatility: `0.007154`
- 6-turn mean event count: `38.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.661 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.365 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.007 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.007 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 43 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0038 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0036 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.006536`
- Risk delta: `+0.006609`
- Prior summary: `Turn 72: stability=0.371, risk=0.654, v3_events=35`

## Next Step
- Next automation run should resume from turn `73` and advance one additional turn.
