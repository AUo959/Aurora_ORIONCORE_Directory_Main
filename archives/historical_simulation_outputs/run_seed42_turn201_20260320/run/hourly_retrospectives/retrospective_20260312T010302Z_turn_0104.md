# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-11T21:03:02.537757-04:00`
- Generated at (UTC): `2026-03-12T01:03:02.537757+00:00`
- Seed: `42`
- Previous turn: `103`
- Current turn: `104`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3730`

## Current Snapshot
- Summary: `Turn 104: stability=0.349, risk=0.659, v3_events=42`
- Stability index: `0.349193`
- Risk index: `0.659237`
- V3 event count: `42`

## Component Metrics
- Avg population stability: `0.072248`
- Avg leader legitimacy: `0.301810`
- Avg trust: `0.533452`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.004596`
- 3-turn risk slope: `-0.004381`
- 6-turn stability volatility: `0.003542`
- 6-turn risk volatility: `0.003450`
- 6-turn mean event count: `39.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## Drift From Prior Run
- Stability delta: `+0.001015`
- Risk delta: `-0.000864`
- Prior summary: `Turn 103: stability=0.348, risk=0.660, v3_events=45`

## Next Step
- Next automation run should resume from turn `104` and advance one additional turn.
