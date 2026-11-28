# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-10T20:38:48.543686-04:00`
- Generated at (UTC): `2026-03-11T00:38:48.543686+00:00`
- Seed: `42`
- Previous turn: `79`
- Current turn: `80`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `2830`

## Current Snapshot
- Summary: `Turn 80: stability=0.349, risk=0.659, v3_events=35`
- Stability index: `0.349061`
- Risk index: `0.659373`
- V3 event count: `35`

## Component Metrics
- Avg population stability: `0.072616`
- Avg leader legitimacy: `0.296190`
- Avg trust: `0.539153`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.004470`
- 3-turn risk slope: `0.004186`
- 6-turn stability volatility: `0.004410`
- 6-turn risk volatility: `0.004054`
- 6-turn mean event count: `36.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0042 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0045 is below -0.0025.`

## Drift From Prior Run
- Stability delta: `-0.003203`
- Risk delta: `+0.003720`
- Prior summary: `Turn 79: stability=0.352, risk=0.656, v3_events=41`

## Next Step
- Next automation run should resume from turn `80` and advance one additional turn.
