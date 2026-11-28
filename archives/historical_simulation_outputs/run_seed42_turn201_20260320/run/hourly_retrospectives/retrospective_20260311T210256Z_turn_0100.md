# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-11T17:02:56.177675-04:00`
- Generated at (UTC): `2026-03-11T21:02:56.177675+00:00`
- Seed: `42`
- Previous turn: `99`
- Current turn: `100`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3570`

## Current Snapshot
- Summary: `Turn 100: stability=0.345, risk=0.663, v3_events=36`
- Stability index: `0.345312`
- Risk index: `0.662688`
- V3 event count: `36`

## Component Metrics
- Avg population stability: `0.068523`
- Avg leader legitimacy: `0.293238`
- Avg trust: `0.533430`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000656`
- 3-turn risk slope: `-0.000656`
- 6-turn stability volatility: `0.000799`
- 6-turn risk volatility: `0.000806`
- 6-turn mean event count: `38.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.663 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.345 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `+0.000364`
- Risk delta: `-0.000418`
- Prior summary: `Turn 99: stability=0.345, risk=0.663, v3_events=38`

## Next Step
- Next automation run should resume from turn `100` and advance one additional turn.
