# The engine forecaster also works on GUMAS with the June 2026 mechanics

| Field | Value |
| --- | --- |
| Date | 2026-12-27 |
| Queue item | `aurora-llm-gumas-forecast-with-mechanics` |
| Design and pass marks | [GOVERNED_FORECAST_DESIGN__2026-12-27.md](GOVERNED_FORECAST_DESIGN__2026-12-27.md), committed as `804eb8bf` before any test world was played |
| GUMAS version | `governed`: the plain engine followed, after every turn, by the June 2026 mechanics |
| Layer | L2 (GUMAS) only |
| Training | None |

## 1. Result

All 92 marks passed on the 100 test worlds, as they had on the 60 trial worlds. The code did not change in between.

| Hidden | State error saved against the tables | Avoidable event error removed (turns 1, 6, 11) | State error saved against the plain forecaster |
| --- | --- | --- | --- |
| Nothing | 22 to 50% | 0.61, 0.47, 0.42 | 41 to 67% |
| Every second faction | 3 to 14% | 0.47, 0.37, 0.34 | 6 to 35% |
| All conflicts and treaties | 10 to 44% | 0.45, 0.24, 0.23 | 18 to 62% |
| All factions | -4 to 0% | 0.07, 0.15, 0.13 | 1 to 30% |

## 2. What it means

- **The version matters.** Used on these runs, the plain forecaster has up to 53% more state error than the lookup tables.
  A forecast must be made with the version that made the run.
- **The unseen histories cost something here.** With nothing hidden, the state error is up to 27% above that of a copy of
  the true run that knows everything. In the plain engine that gap was at most 11%. What is missing are the memories,
  grievances and weariness that the mechanics keep and the shown state leaves out.
- **With every faction hidden it is no better than the tables**, as expected.
- **The lead over the tables is not comparable with the plain test.** The tables are weaker here, because the mechanics
  add changes that depend on more than turn and conflict phase.

## 3. Course of the test

The first run of the forecast command was cut off by a restart of the machine after 12,680 of 16,000 `governed` records,
before anything was scored. It was started again from the same commit. The records of the cut-off run are identical to
the first 12,680 of the finished one. The test was scored once.

## 4. Limits

- The forecaster knows the rules of the engine and the mechanics. This says how well GUMAS forecasts itself.
- The numbers describe `governed` runs only. asm-003 and the scores in `../engine_forecast/` still describe `plain` runs.
- `tools/observatory_240_cycle.py` runs its own copy of the same mechanics loop and was not tested here.

## 5. Evidence

Forecasts and branches stay outside Git and are rebuilt by the `forecast` command. Their hashes are in `trial.json` and
`test.json` in this folder, under `files_sha256`.
