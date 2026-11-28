# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T12:06:20.424105-04:00`
- Generated at (UTC): `2026-03-08T16:06:20.424105+00:00`
- Seed: `42`
- Previous turn: `31`
- Current turn: `32`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1089`

## Current Snapshot
- Summary: `Turn 32: stability=0.458, risk=0.571, v3_events=35`
- Stability index: `0.457946`
- Risk index: `0.571207`
- V3 event count: `35`

## Component Metrics
- Avg population stability: `0.313277`
- Avg leader legitimacy: `0.384048`
- Avg trust: `0.532340`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.006027`
- 3-turn risk slope: `0.014103`
- 6-turn stability volatility: `0.006783`
- 6-turn risk volatility: `0.014226`
- 6-turn mean event count: `33.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.571 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.458 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0141 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0060 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0142 exceeds 0.0100.`

## Drift From Prior Run
- Stability delta: `-0.004632`
- Risk delta: `+0.004664`
- Prior summary: `Turn 31: stability=0.463, risk=0.567, v3_events=29`

## Next Step
- Next automation run should resume from turn `32` and advance one additional turn.
