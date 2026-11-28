# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-08T20:52:42.427248-04:00`
- Generated at (UTC): `2026-03-09T00:52:42.427248+00:00`
- Seed: `42`
- Previous turn: `42`
- Current turn: `43`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `1477`

## Current Snapshot
- Summary: `Turn 43: stability=0.427, risk=0.582, v3_events=33`
- Stability index: `0.427318`
- Risk index: `0.582488`
- V3 event count: `33`

## Component Metrics
- Avg population stability: `0.271911`
- Avg leader legitimacy: `0.329048`
- Avg trust: `0.533739`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.004841`
- 3-turn risk slope: `-0.003756`
- 6-turn stability volatility: `0.003876`
- 6-turn risk volatility: `0.003136`
- 6-turn mean event count: `34.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.582 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.427 is below threshold 0.480.`
- [medium] STABILITY_DROPPING: `Stability changed by -0.006 (threshold -0.005).`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0048 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.006254`
- Risk delta: `-0.010748`
- Prior summary: `Turn 42: stability=0.434, risk=0.593, v3_events=39`

## Next Step
- Next automation run should resume from turn `43` and advance one additional turn.
