# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T14:52:27.449161-04:00`
- Generated at (UTC): `2026-03-08T18:52:27.449161+00:00`
- Seed: `42`
- Previous turn: `36`
- Current turn: `37`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1269`

## Current Snapshot
- Summary: `Turn 37: stability=0.443, risk=0.585, v3_events=44`
- Stability index: `0.442839`
- Risk index: `0.584614`
- V3 event count: `44`

## Component Metrics
- Avg population stability: `0.299256`
- Avg leader legitimacy: `0.350000`
- Avg trust: `0.532397`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.005081`
- 3-turn risk slope: `0.012807`
- 6-turn stability volatility: `0.005449`
- 6-turn risk volatility: `0.010715`
- 6-turn mean event count: `35.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.585 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.443 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.024 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.007 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0128 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0051 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0107 exceeds 0.0100.`

## Drift From Prior Run
- Stability delta: `-0.007488`
- Risk delta: `+0.023580`
- Prior summary: `Turn 36: stability=0.450, risk=0.561, v3_events=39`

## Next Step
- Next automation run should resume from turn `37` and advance one additional turn.
