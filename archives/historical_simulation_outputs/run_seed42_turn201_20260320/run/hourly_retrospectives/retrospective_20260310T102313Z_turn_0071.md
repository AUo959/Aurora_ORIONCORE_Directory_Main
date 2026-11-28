# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-10T06:23:13.176420-04:00`
- Generated at (UTC): `2026-03-10T10:23:13.176420+00:00`
- Seed: `42`
- Previous turn: `70`
- Current turn: `71`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2487`

## Current Snapshot
- Summary: `Turn 71: stability=0.372, risk=0.653, v3_events=38`
- Stability index: `0.371956`
- Risk index: `0.653288`
- V3 event count: `38`

## Component Metrics
- Avg population stability: `0.135584`
- Avg leader legitimacy: `0.299048`
- Avg trust: `0.539148`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.007022`
- 3-turn risk slope: `0.007144`
- 6-turn stability volatility: `0.006195`
- 6-turn risk volatility: `0.006265`
- 6-turn mean event count: `37.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.372 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.007 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.008 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0071 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0070 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.007515`
- Risk delta: `+0.007226`
- Prior summary: `Turn 70: stability=0.379, risk=0.646, v3_events=35`

## Next Step
- Next automation run should resume from turn `71` and advance one additional turn.
