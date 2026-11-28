# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T12:03:45.493484-04:00`
- Generated at (UTC): `2026-03-08T16:03:45.493484+00:00`
- Seed: `42`
- Previous turn: `30`
- Current turn: `31`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1054`

## Current Snapshot
- Summary: `Turn 31: stability=0.463, risk=0.567, v3_events=29`
- Stability index: `0.462578`
- Risk index: `0.566542`
- V3 event count: `29`

## Component Metrics
- Avg population stability: `0.327074`
- Avg leader legitimacy: `0.383333`
- Avg trust: `0.532408`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.004211`
- 3-turn risk slope: `0.012271`
- 6-turn stability volatility: `0.005154`
- 6-turn risk volatility: `0.010710`
- 6-turn mean event count: `32.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.567 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.463 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.024 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.008 (threshold -0.005).`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0123 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0042 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0107 exceeds 0.0100.`

## Drift From Prior Run
- Stability delta: `-0.007592`
- Risk delta: `+0.023959`
- Prior summary: `Turn 30: stability=0.470, risk=0.543, v3_events=36`

## Next Step
- Next automation run should resume from turn `31` and advance one additional turn.
