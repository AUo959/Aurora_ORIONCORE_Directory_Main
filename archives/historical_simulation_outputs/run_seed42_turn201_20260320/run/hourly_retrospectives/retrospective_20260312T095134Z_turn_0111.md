# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-12T05:51:34.673995-04:00`
- Generated at (UTC): `2026-03-12T09:51:34.673995+00:00`
- Seed: `42`
- Previous turn: `110`
- Current turn: `111`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3989`

## Current Snapshot
- Summary: `Turn 111: stability=0.346, risk=0.663, v3_events=36`
- Stability index: `0.345672`
- Risk index: `0.662617`
- V3 event count: `36`

## Component Metrics
- Avg population stability: `0.064840`
- Avg leader legitimacy: `0.297333`
- Avg trust: `0.535113`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002164`
- 3-turn risk slope: `0.002308`
- 6-turn stability volatility: `0.001671`
- 6-turn risk volatility: `0.001741`
- 6-turn mean event count: `37.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.663 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.346 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `-0.001104`
- Risk delta: `+0.001036`
- Prior summary: `Turn 110: stability=0.347, risk=0.662, v3_events=46`

## Next Step
- Next automation run should resume from turn `111` and advance one additional turn.
