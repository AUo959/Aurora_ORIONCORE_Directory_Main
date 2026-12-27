# Forecasting GUMAS with the June 2026 mechanics: design and pass marks

| Field | Value |
| --- | --- |
| Date | 2026-12-27 |
| Queue item | `aurora-llm-gumas-forecast-with-mechanics` |
| Basis | The scope limit in [ENGINE_FORECAST_DESIGN__2026-12-27.md](../engine_forecast/ENGINE_FORECAST_DESIGN__2026-12-27.md) section 2 |
| Layer | L2 (GUMAS) only. Drawn worlds are generator choices, not canon |
| Training | None. `first_slice.model_training_authorized` stays false |
| Status | Written after a trial on 60 worlds and before any test world was played |

## 1. Question

The engine forecaster was built and tested on the plain engine. GUMAS is also run with the June 2026 mechanics (faction
memory, war weariness, settlements, succession, economy, homeostat; `tools/mech_gov_001.py`). Does the forecaster work
for those runs too, and does it matter which version it plays?

## 2. Two named versions

`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/gumas_versions.py` names them:

| Version | What plays a turn | What it describes |
| --- | --- | --- |
| `plain` (default) | `GUMASAdvancedEngine` | Every sealed asm dataset, asm-003 included, and the scores in `../engine_forecast/` |
| `governed` | The same engine, then the mechanics in the order of `tools/gumas_memory_run.py` | Runs of `gumas_memory_run.py` with memory on, and this test |

- The engine files are unchanged. The mechanics act after a turn, from outside, as they already did.
- The after-turn steps of `gumas_memory_run.py` moved into one class, `MechanicsLayer`, which both that tool and the
  `governed` version use. Its 60-turn output for seeds 42 and 7 is byte-identical before and after the move.
- Every run config, stream and forecast record names its version. A plain config keeps its hash.
- Rebuilt with this code, the plain forecasts of two asm-003 test worlds and the 64-copy branches of two held-out worlds
  equal the ones behind the published scores. Forecast records now also carry `gumas_version`, so a rebuilt forecast
  file has another file hash than the published one while its numbers are the same.
- `tools/observatory_240_cycle.py` keeps its own copy of the loop, because it measures between the steps.

## 3. Test

As in the plain test (same origins, horizons, scenes, state error, event score, 64 guesses and blend weights), except:

- **Worlds:** drawn afresh with the asm-003 recipe and played with the `governed` version. Seeds 31000 to 31599 fit the
  comparison tables and event rates, 31600 to 31659 are the trial, 31700 to 31799 are the test. They are test runs, not
  a dataset: they are made when needed, kept outside Git, and nothing is trained on them.
- **Extra comparison:** the plain forecaster, given the same `governed` runs. It shows what using the wrong version costs.
- **Order:** the test block is played, forecast and scored once, with no change other than a bug fix, which would be
  reported.

The forecaster knows the mechanics' rules, not their hidden histories (memories, grievances, weariness). Its guesses build
their own histories while they follow the shown turns.

## 4. Trial on 60 worlds

| Hidden | State error saved against the tables | Avoidable event error removed (turns 1, 6, 11) | State error saved against the plain forecaster |
| --- | --- | --- | --- |
| Nothing | 25 to 52% | 0.57, 0.35, 0.41 | 41 to 68% |
| Every second faction | 4 to 16% | 0.45, 0.30, 0.34 | 7 to 35% |
| All conflicts and treaties | 14 to 45% | 0.42, 0.18, 0.21 | 19 to 63% |
| All factions | -3 to 4% | 0.06, 0.12, 0.17 | 1 to 29% |

On these runs the plain forecaster is worse than the tables almost everywhere (up to 51% more state error).

## 5. Pass marks

Every line must hold at every origin and horizon on the 100 test worlds, 92 conditions in all. Where a gain is asked for,
it must also exceed two standard errors (leave one world out).

| Hidden | Least state error saved | Least avoidable event error removed | Least state error saved against the plain forecaster |
| --- | --- | --- | --- |
| Nothing | 15% | 0.20 | 10% |
| Every second faction | 2% | 0.10 | 3% |
| All conflicts and treaties | 8% | 0.08 | 10% |
| All factions (guard against harm) | -5% | -0.10 | -2% |

A pass means the forecaster may be used for `governed` runs, played with the `governed` version. It changes nothing about
the plain results and opens no training, no serving and no release. A fail is reported as it stands.
