Lands the ten-phase GUMAS deterministic tactical restoration together with the
2026-08-18 forensic record that closes out its provenance.

## What this is

GUMAS v2.0 is the only *attempt* at a tactical layer in the corpus — the sole
source of `CombatResolver`, `FleetState`, `FLEET_MOVEMENT`, and `FLEET_BATTLE`.
It was written 2026-02-07, never completed a single tick (it raises in Phase 2 of
15 under every scenario it defines), and three of its files were later condemned
by a 2026-02-15 deduplication pass that matched on filename instead of content.
It was recovered 2026-08-12 and hash-verified against two independent archive
witnesses.

This is an abandoned in-progress rewrite recovered for its provenance value, not
a lost capability restored. No causal claim is made linking the deduplication
pass to the `GUMAS_SIM_2.5` release.

This PR lands the restoration built on that recovery, plus the forensic documents
that pin every lineage node by digest.

## Contents

**Restoration — 130 files** (`40b5866d`, Phases 1–10, 2026-08-11 → 08-15)

- `simulation/runtime/` — `gumas_v2_restored` plus nine deterministic subsystems
- `simulation/runtime/gumas_v2_restored/vendor/recovery_b64/` — the recovered v2.0
  package, `039c0f48341aa9847b8400e45a29e41fef734a2b2e80b78bfe3de1abc165ec07`
- `simulation/specs/` — 11 deterministic specs · `simulation/receipts/` — 11 phase seals
- `ops/task_records/` — 12 records · `tests/` — 15 files · `.github/workflows/` — 10

**Forensics — 6 files** (`simulation/recovery/`, `simulation/specs/`)

- `GUMAS__LINEAGE__V1_V2_V25_V3_REATTRIBUTION__v1.1` — amendment record
- `GUMAS__LINEAGE__ENGINE_SERIES_DIGESTS__v1.0` — 11 engines pinned by SHA-256
- `GUMAS__AUDIT__DEDUP_MANIFEST_FULL_REAUDIT__v1.0` + CSV — all 308 records re-tested
- `GUMAS__RECONCILIATION__REMOTE_SURFACE__v1.0` — remote search surface closed
- `GUMAS__DECISION__V3_ENGINE_BINDING__v1.0` — what the v3 mixin actually binds, and what to do

## Findings worth reviewer attention

- **`GUMAS_SIM_2.5` is `26_Engine_1.3` with its imports flattened** — 0.997 line
  similarity, function-set Jaccard 1.00, four edits across ten lines, nothing
  added. It is not a v2.0 successor. `26_engine_2.0` has **no descendants**.
- **`26_Engine 1.x` and `L2_GUMAS_ENGINE v1.0.0` are the same file**
  (`761ed8c2877eec7f…`), not parent and child. And `Version: 1.0.0` is declared by
  seven distinct engines — it identifies none of them. Pin digests, not labels.
- **The v3 binding is unrecorded and silently substitutable.** `GUMASEngineV3`
  delegates (it does not inherit, despite its docstring) and today binds
  `GUMASAdvancedEngine` (`3917d253…`). On `ImportError` it falls back silently to
  a fabricated three-faction state. Nothing outside the patch reads the flag and
  no report records the base. This is a **provenance** defect: three materially
  different runs are indistinguishable after the fact.
- **v3 is entirely faction-scalar.** Measured: it touches only `factions`,
  `leaders`, `conflicts`, `military_strength`, `economic_strength`,
  `economic_potential`, `population_stability`, `intel_networks`, `current_turn`.
  It references no fleet, combat-zone, or topology state anywhere. **Re-pointing
  v3 at a tactical base would not make v3 tactical** — that is separate work.
- **Archival v2.0 integration backlog: 15 call sites across 10 of 15 phases**,
  with a probable single cause — 11 of them pass `self._rng` into a parameter
  that is not an RNG, and only 1 of the 48 free functions in `modules/gumas`
  accepts a random source. `engine.py` appears to target an earlier stochastic
  `formulas` API. Binding v3 to the restored v2.0 boundary was tested: the wiring
  is a ten-line shim that works; the backlog is the only blocker.
- **The 13 recovered modules carry timestamp-validated `.pyc` from 2026-02-07**
  whose embedded source sizes match the recovered bytes exactly — a third
  independent witness to the recovery, alongside the two archive ZIPs.
- **The deduplication defect is systemic** — 169 of 308 records are wrong, 68
  archive members exist nowhere else, and `REORGANIZATION_SUMMARY.txt` still
  recommends deleting all of it.

## Verification

| Check | Result |
|---|---|
| Merge into `main` | clean, 0 conflicts |
| Change profile | 136 files, +24,485 lines, **all additions** — 0 modified, 0 deleted |
| Tests (ephemeral container, merged tree) | **103 passed** |
| Pre-existing failures | `test_gumas_api.py`, `test_gumas_ethics.py` — `ModuleNotFoundError: fastapi`, both already failing on `main` (#943) |
| `vendor/recovery_b64/` payload | re-hashes to `039c0f48…`, matches the restoration contract |
| Recovered v2.0 combat defects | fixed in `gumas_v2_restored`; archival source untouched |

The 10 new workflows are `on: pull_request` with `paths:` filters scoped to the
new `simulation/runtime/gumas_*` directories. This PR is the first time they run
on a real runner — a direct merge to `main` would not have triggered them.

Prefer `--merge` over `--squash`: the task records and phase receipts are the
audit trail, and squashing discards the sequence that makes them evidence.

Refs #1506
