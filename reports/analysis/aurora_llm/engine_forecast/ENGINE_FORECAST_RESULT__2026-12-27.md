# The engine forecaster passed: result on asm-003

| Field | Value |
| --- | --- |
| Date | 2026-12-27 |
| Queue item | `aurora-llm-gumas-engine-forecast` |
| Design and pass marks | [ENGINE_FORECAST_DESIGN__2026-12-27.md](ENGINE_FORECAST_DESIGN__2026-12-27.md), committed as `4d4832ad` before any validation or test world was forecast |
| GUMAS version | Plain `GUMASAdvancedEngine`, without the June 2026 governance mechanics |
| Layer | L2 (GUMAS) only |
| Training | None |

## 1. Result

All 52 marks passed on the 100 standard test worlds, as they had on validation. The test was forecast and scored once, and
nothing changed after validation.

State error saved against the lookup tables, and share of the turn clock's avoidable event error removed (origins: turns
1, 6, 11):

| Hidden | State, standard test | Events, standard test | State, wide test | Events, wide test |
| --- | --- | --- | --- | --- |
| Nothing | 15 to 29% | 0.61, 0.45, 0.31 | 18 to 34% | 0.69, 0.47, 0.42 |
| Every second faction | 5 to 14% | 0.49, 0.41, 0.28 | 2 to 13% | 0.48, 0.34, 0.31 |
| All conflicts and treaties | 5 to 23% | 0.41, 0.23, 0.15 | 8 to 28% | 0.54, 0.32, 0.29 |
| All factions | -1 to 6% | 0.07, 0.15, 0.12 | -1 to 3% | 0.02, 0.06, 0.07 |

## 2. What it means

- **With nothing hidden, little is left to gain on the state.** The state error is within 11% of a copy of the true engine
  that knows everything, and mostly within 5%. The unseen internals cost little.
- **Hiding still costs a lot.** With every second faction hidden, the error one turn ahead is 0.032 against 0.0024 for
  full information. The forecaster wins back 5 to 14% of the tables' error, not the bulk of it.
- **With every faction hidden it is no better than the tables** in the first turns, as expected. It gains 6% ten turns
  after turn 11.
- **A wrong prior did not break it.** On the wide worlds, drawn with more spread than the forecaster assumes, its lead
  is about the same.
- **Scheduled events do not explain the lead.** On validation, the 50 worlds without one show the same savings as the
  50 with one (with nothing hidden, 12 to 30% against 16 to 30%). This split was not predeclared.

## 3. Limits

- The forecaster knows the engine's rules. This says how well GUMAS forecasts itself, not how well anything forecasts a
  world whose rules are unknown.
- The odds are blended with the turn clock's rates because 64 guesses are noisy. More guesses would need less blending.
- The numbers describe the plain engine only. Runs with the June 2026 mechanics need their own data and test
  (`aurora-llm-gumas-forecast-with-mechanics`).
- State errors cover the faction and conflict fields that exist at the start, not new conflicts or treaties.

## 4. Evidence

| File | SHA-256 | Where |
| --- | --- | --- |
| Validation forecasts (16,000 records) | `ffd1ce1e0b0958a87c41808dfe009157fc5a7377bfba0fc42b3d3ed212b3f36a` | Outside Git; rebuilt by the `forecast` command |
| Test forecasts (32,000 records) | `e46bbd10b01219e5d1c5923e4413090173c425e5d5d2871b3b2f77100f4405dc` | Outside Git; rebuilt by the `forecast` command |
| `validation.json`, `test.json` | In Git | This folder |
