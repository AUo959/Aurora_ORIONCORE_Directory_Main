# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-12T06:30:18.515078-04:00`
- Generated at (UTC): `2026-03-12T10:30:18.515078+00:00`
- Seed: `42`
- Previous turn: `112`
- Current turn: `113`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4058`

## Current Snapshot
- Summary: `Turn 113: stability=0.348, risk=0.660, v3_events=36`
- Stability index: `0.348265`
- Risk index: `0.660401`
- V3 event count: `36`

## Component Metrics
- Avg population stability: `0.065604`
- Avg leader legitimacy: `0.306095`
- Avg trust: `0.533902`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001133`
- 3-turn risk slope: `-0.001299`
- 6-turn stability volatility: `0.001461`
- 6-turn risk volatility: `0.001693`
- 6-turn mean event count: `36.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.660 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.348 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `-0.001301`
- Risk delta: `+0.001332`
- Prior summary: `Turn 112: stability=0.350, risk=0.659, v3_events=33`

## Next Step
- Next automation run should resume from turn `113` and advance one additional turn.
