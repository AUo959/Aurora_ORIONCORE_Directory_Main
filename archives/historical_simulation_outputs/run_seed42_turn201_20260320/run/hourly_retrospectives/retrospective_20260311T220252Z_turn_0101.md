# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-11T18:02:52.862843-04:00`
- Generated at (UTC): `2026-03-11T22:02:52.862843+00:00`
- Seed: `42`
- Previous turn: `100`
- Current turn: `101`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3605`

## Current Snapshot
- Summary: `Turn 101: stability=0.340, risk=0.668, v3_events=35`
- Stability index: `0.340235`
- Risk index: `0.667614`
- V3 event count: `35`

## Component Metrics
- Avg population stability: `0.056600`
- Avg leader legitimacy: `0.290286`
- Avg trust: `0.533355`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002383`
- 3-turn risk slope: `0.002307`
- 6-turn stability volatility: `0.001628`
- 6-turn risk volatility: `0.001665`
- 6-turn mean event count: `37.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.668 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.340 is below threshold 0.480.`
- [medium] STABILITY_DROPPING: `Stability changed by -0.005 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `-0.005078`
- Risk delta: `+0.004926`
- Prior summary: `Turn 100: stability=0.345, risk=0.663, v3_events=36`

## Next Step
- Next automation run should resume from turn `101` and advance one additional turn.
