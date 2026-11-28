# GUMAS SIM — ADDENDUM F
## THE `26_engine` LINEAGE — COMPLETE RECONSTRUCTION

**Date:** 2026-08-18
**Scope:** every `engine*.py` in the Aurora tree — 201 files across 588 archives, reduced to 79 distinct by SHA-256, of which 11 belong to the GUMAS lineage
**Method:** derivational order established by content — pairwise line similarity, function-set Jaccard, and tick-phase structural fingerprint — never by version numbers in paths
**Read-only discipline:** nothing modified, nothing executed. Syntax verified by `ast.parse()` only.

---

## 1. EXECUTIVE FINDING

**`RELEASE_LINE_FORKED_AWAY_FROM_v2.0_AND_NEVER_RETURNED`**

`GUMAS_SIM_2.5` is not a descendant of `26_engine_2.0`. It is **`26_Engine_1.3` with a 0.3% edit.**

| Comparison | Line similarity |
|---|---:|
| `26_Engine_1.3/engine.py` → `GUMAS_SIM_2.5/engine.py` | **0.997** |
| `26_Engine_1.3/engine.py` → `SIM_ENGINE_OUTPUTS/engine_base.py` | **0.989** |
| `26_engine_2.0/…/engine.py` → `GUMAS_SIM_2.5/engine.py` | **0.053** |

`v2.0` — the only engine in the entire tree containing fleet combat — has **no descendants**. Its nearest relative anywhere in the lineage is `v1.0` at 0.081 similarity. Everything shipped after it descends from `v1.3`, dated **2026-02-06 04:33**, thirty-nine hours before v2.0 was written.

Addendum A reported that the "verified baseline" `GUMAS_SIM_2.5.zip` was the pre-tactical *ancestor* rather than a successor. This addendum names the ancestor exactly and dates the fork.

---

## 2. THE LINEAGE

Eleven distinct GUMAS engine files. All parse cleanly; none were executed.

| # | Label | Bytes | LOC | Phases | defs | Banner | Anchor | mtime | SHA-256 (16) |
|---|---|---:|---:|:---:|---:|---|---|---|---|
| 1 | `GUMAS_26_Engine.zip :: engine.py` | 37,128 | 969 | 6 | 27 | 1.0.0 | `…CORE-V1` | 02-05 23:37 | `2c9f4ffb36ec9cd6` |
| 2 | `26_Engine1.1.zip :: engine.py` | 44,546 | 1,120 | 6 | 27 | 1.0.0 | `…CORE-V1` | 02-05 23:50 | `fe0bb570821eaac5` |
| 3 | `26_Engine_1.2 / engine.py` | 54,786 | 1,329 | 6 | 28 | 1.0.0 | `…CORE-V1` | 02-06 00:03 | `e1531aa243b9c41a` |
| 4 | **`26_Engine_1.3.zip :: engine.py`** | 63,012 | 1,541 | 6 | 33 | 1.0.0 | `…CORE-V1` | 02-06 04:33 | `761ed8c2877eec7f` |
| 5 | `26_engine_1.4 / engine.py` | 99,134 | 2,417 | 6 | 43 | 1.0.0 | `…CORE-V1` | 02-06 14:02 | `d0be3ae2429fec98` |
| 6 | **`26_engine_2.0 / modules/gumas/engine.py`** | 64,942 | 1,620 | **15** | **69** | **2.0.0** | **`…CORE-V2`** | 02-07 22:50 | `5a0517646285fcfc` |
| 7 | `GUMAS_SIM_2.5.zip :: engine.py` | 62,909 | 1,539 | 6 | 33 | 1.0.0 | `…CORE-V1` | 02-16 21:30 | `7c807c1e3b3ed4d1` |
| 8 | `FORGE…/engine_v3_patch.py` | 20,799 | 499 | 16–20 | 10 | 3.0.0 | `…V3-PATCH` | 02-19 19:38 | `500bec252ac017c7` |
| 9 | `SIM_ENGINE_OUTPUTS/engine.py` (shim) | 950 | 38 | — | 1 | — | — | 03-05 07:46 | `145733ebbc1af739` |
| 10 | `SIM_ENGINE_OUTPUTS/engine_base.py` | 63,835 | 1,554 | 6 | 33 | 1.0.0 | `…CORE-V1` | 03-15 04:21 | `6ba1c21337b06057` |
| 11 | `SIM_ENGINE_OUTPUTS/engine_advanced.py` | 45,562 | 1,175 | — | 33 | — | — | 03-15 04:22 | `3917d25311f157ae` |

### Derivational tree

```
v1.0 ──0.900──> v1.1 ──0.915──> v1.2 ──0.832──> v1.3
                                                  │
        ┌─────────────────────────────────────────┼──────────────────────────────┐
        │ 0.768                                   │ 0.997                        │ (rewrite)
        ▼                                         ▼                              ▼
      v1.4                            GUMAS_SIM_2.5.zip engine.py         26_engine_2.0
   (monolith, 2,417 LOC,                      (2026-02-16)              (modular, 15 phases,
    6 phases, no combat)                          │                      FLEET COMBAT)
        │                                         ▼ 0.993                        │
        │                                   engine_base.py (03-15)               │
        │                                         ▼ (subclass)                   │
        │                                   engine_advanced.py (03-15) ◄── shim (03-05)
        │                                         ▲                              │
        └── highest Jaccard to v2.0 (0.58) ───────┘                              ✗
                                        engine_v3_patch.py (02-19) ──────────────┘
                                        written for v2.0 · bound to v2.5     NO DESCENDANTS
```

---

## 3. HOW THE ORDER WAS ESTABLISHED

Three independent measures agree. None of them reads a version number.

**3.1 Pairwise line similarity** — nearest relative of each version:

| Version | 1st | 2nd | 3rd |
|---|---|---|---|
| v1.3 | **v2.5 0.997** | v2.5_base 0.989 | v1.1 0.841 |
| v1.4 | v1.3 0.768 | v2.5 0.765 | v2.5_base 0.761 |
| **v2.0** | **v1.0 0.081** | v1.1 0.076 | v1.2 0.071 |
| v2.5 | **v1.3 0.997** | v2.5_base 0.993 | v1.1 0.837 |

v2.0's best match anywhere is 0.081. It is an isolate.

**3.2 Function-set Jaccard** — v1.3 and v2.5 have **identical** function sets (J = 1.00). v2.0's closest is v1.4 at 0.58, consistent with a rewrite that carried structure forward from v1.4 and from nothing after.

**3.3 Tick-phase fingerprint** — the decisive one. Every engine declares its phase sequence explicitly:

- v1.0 – v1.4, v2.5, `engine_base`: **Phases 1–6** (plus a 4.5)
- v2.0: **Phases 1–15**
- `engine_v3_patch`: adds **Phases 16–20**

v2.0's phases 1–6 call the *same six methods in the same order* as v1.3 — `_process_event_queue`, `_update_leader_hooks`, `_evaluate_conflicts`, `_evaluate_treaties`, `_peacetime_recovery`, `_diplomacy_tick`. v2.0 is the 6-phase core plus nine new phases. v2.5 is the 6-phase core plus nothing.

---

## 4. THE V3 PATCH IS WIRED TO THE WRONG ENGINE — PROVEN, NOT INFERRED

Addendum B reported this as a path-resolution problem. The phase fingerprint upgrades it to a proof.

`engine_v3_patch.py` states its base in its own docstring:

> *"This patch uses a mixin / extension pattern: `GUMASEngineV3` inherits from the **v2.0** `GUMASEngine` and overrides the `step()` method to add 5 new phases after the existing 15."*

**"after the existing 15"** is only true of v2.0. And at line 389:

```python
# Attempt to import v2.0 engine from parent directory
parent = os.path.join(os.path.dirname(__file__), "..", "SIM_ENGINE_OUTPUTS")
sys.path.insert(0, parent)
from engine import GUMASEngine
```

`SIM_ENGINE_OUTPUTS/` has never contained v2.0. v2.0 exists at exactly one location in the tree — inside `_REDUNDANT_FILES_ARCHIVED/`. What `from engine import GUMASEngine` actually resolves to today is the 950-byte shim written 2026-03-05:

```python
from engine_advanced import AdvancedTickResult, GUMASAdvancedEngine
GUMASEngine = GUMASAdvancedEngine          # ← v1.3 lineage, 6 phases
```

So Phases 16–20 execute directly after Phase 6. **Nine phases are silently skipped:**

| Phase | v2.0 method | Subsystem |
|---:|---|---|
| 7 | `_coalition_lifecycle` | coalitions |
| **8** | **`_fleet_movement_tick`** | **`FLEET_MOVEMENT`** |
| **9** | **`_combat_resolution_tick`** | **`FLEET_BATTLE`, `CombatResolver`** |
| 10 | `_economic_tick` | `economics.py` |
| 11 | `_media_tick` | `media.py` |
| 12 | `_precursor_tick` | `precursors.py` |
| 13 | `_sentinel_tick` | `sentinels.py` |
| 14 | `_doctrine_tick` | `doctrine.py` |
| 15a | `_culture_tick` | culture |

This is why the 2026-03-05 Forge run emitted zero `FLEET_BATTLE` and zero `FLEET_MOVEMENT` events. Not a data problem — those phases are not in the object that ran.

**This is live tooling, not dead code.** `skills/aurora-quantum-forge-ops/scripts/build_qforge_ops_report.py` does `importlib.import_module("engine_v3_patch")` and instantiates `GUMASEngineV3`, and `FORGE__GUMAS_v3.0__2026-02-19/validate_v3.py` uses it in seven places. Every one of those runs is validating a 6+5-phase engine against a spec written for 15+5.

### Tactical symbol distribution — the whole lineage in one table

| Symbol | v1.0 | v1.1 | v1.2 | v1.3 | v1.4 | **v2.0** | v2.5 | base | adv | v3 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| `CombatResolver` | · | · | · | · | · | **2** | · | · | · | · |
| `FleetState` | · | · | · | · | · | **2** | · | · | · | · |
| `CombatState` | · | · | · | · | · | **1** | · | · | · | · |
| `FLEET_BATTLE` | · | · | · | · | · | **4** | · | · | · | · |
| `FLEET_MOVEMENT` | · | · | · | · | · | **7** | · | · | · | · |
| `calc_combat_outcome` | · | · | · | · | · | **1** | · | · | · | · |
| `topology` | · | · | · | · | · | **22** | · | · | · | · |
| `precursors` / `sentinels` / `forecaster` | · | · | · | · | · | **2/1/1** | · | · | · | · |

Every tactical symbol in the entire Aurora tree lives in one file. That file was condemned by the deduplication pass.

---

## 5. WITHDRAWN — THE CAUSAL CHAIN

This section asserted that the 2026-02-15 deduplication pass "removed the
tactical layer from the import graph immediately before the next release was
cut", implying `GUMAS_SIM_2.5` would otherwise have been built on v2.0.

**Withdrawn 2026-08-19.** v2.0 raises `TypeError` in Phase 2 of 15 under every
scenario it defines (all five share `_build_canonical_factions` and
`_build_canonical_leaders`; `_update_leader_hooks` iterates every faction with a
leader). It could not complete a tick, so it was never a candidate for that
release. The dates are adjacent; the causation was inferred and not tested.

What survives: v2.0 was built 2026-02-07; the dedup pass ran 2026-02-15 and
condemned three of its files by basename; `GUMAS_SIM_2.5` was packaged
2026-02-16 from `26_Engine_1.3`. Three facts, no arrow between them.

The preservation defect stands on its own evidence — see Addendum E, where 169
of 308 records are wrong independently of anything to do with v2.0.

## 6. CORRECTION TO ADDENDUM E

Addendum E §5 stated that `26_engine_1.4/engine.py` is the "only copy under `projects/GUMAS_SIM_2.0/`". **That is wrong.** The `only_copy` flag in the corrected dedup manifest was computed over *loose files only*; byte-identical content also exists inside `02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/26_engine_1.4.zip`, which was never condemned.

The correction does not change Addendum E's risk table — the Aurora-wide survivability scan already found a surviving copy for all 159 loose condemned files. Only that one sentence overstated. Read the `duplicate_copies_in_project` column in the CSV as *loose-file* copies, not container-inclusive copies.

Also corrected: the live `26_engine_1.4/` directory in the staging branch now contains only `test_gumas_integration_v1_1.py` (53,348 B). The dedup pass took its engine out.

---

## 7. THE SIX ENGINE ARCHIVES — A COMPLETE VERSION SERIES

All six sit in `02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/`, uncondemned and intact:

| Archive | SHA-256 (16) | Contents |
|---|---|---|
| `GUMAS_26_Engine.zip` | `063a2bc1af3f51ba` | engine, models, formulas, scenarios, `__init__`, test |
| `26_Engine1.1.zip` | `31016c53af4301ce` | engine, scenarios, test |
| `26_Engine_1.2.zip` | `2c99c7d52c114f9b` | engine, scenarios |
| `26_Engine_1.3.zip` | `a7eda7248b009dae` | engine, models, scenarios, test |
| `26_engine_1.4.zip` | `63c29679f6095932` | engine, integration test (53 KB) |
| `New_Engine_Archive.zip` | `58af1ed63718feb2` | v1.2 + v1.3 side by side — a staging snapshot, 2026-02-06 05:00 |

`New_Engine_Archive.zip` is worth noting: it holds v1.2 at the root and v1.3 under `mnt/user-data/outputs/gumas_engine/modules/gumas/`. That embedded path is the working directory of the session that produced v1.3 — direct evidence of where the engine was being built.

---

## 8. COVERAGE

| Surface | Scanned | Method | Result |
|---|---|---|---|
| Aurora tree, loose `engine*.py` | 51 | full walk, SHA-256 each | 79 distinct across all sources |
| Archives opened by content | 588 | `zipfile` interior enumeration | 150 in-archive `engine*.py` |
| GUMAS-lineage engines identified | 11 / 79 | banner, anchor, class name, phase structure | full lineage |
| Syntax verification | 11 / 11 | `ast.parse()` — no execution | all OK |
| Pairwise similarity | 100 comparisons | `difflib.SequenceMatcher` on lines | matrix in §3 |
| Tactical symbol scan | 11 / 11 | 18 terms, case-insensitive | all hits in v2.0 only |
| Preservation verification | 17 / 17 | `shasum -c` | all OK |

**Gaps:**

| Gap | Reason | How to close |
|---|---|---|
| Non-GUMAS engines (68 distinct) | cloudbank, ace, forecast, biological-pneumatic — different projects | out of scope by design; enumerated in `~/_eng/enum.json` if needed |
| Whether a v2.0-compatible `scenarios.py` was ever wired into 2.5 | requires reading the 2.5 scenario loader against v2.0's `build_default_scenario` signature | next pass |
| Any v2.1–v2.4 | none found on any surface | absence is the finding — 588 archives opened by content |
| Git history for the engine | `projects/GUMAS_SIM_2.0/` is not a git repository | none available |

---

## 9. PRESERVATION

```
recovery/GUMAS_ENGINE_LINEAGE__2026-08-18/
├── MANIFEST_SHA256.txt          (17/17 verified)
├── MANIFEST_LOC.txt             (13,801 lines total)
├── PROVENANCE.tsv               source path, mtime, phases, defs, banner, anchor
├── engines/                     11 engine files, byte-exact
└── source_archives/             the 6 original engine ZIPs, byte-exact
```

Package SHA-256: `0ef4387713f8cb2204c9d95d93ecfb5049b7a7d9ae8d2ca20453cc6845697ebe`

---

## 10. RECOMMENDED ACTIONS

**Preservation — do now**

1. ~~Lock the package locally.~~ **Done — and a standing claim in Addenda A–E was wrong.**

   Every prior report said the device mount refuses `chmod`. That was inferred from `ls -l`, which on this mount always reports a synthetic `0o600` and never changes. Testing behaviour instead of reading the mode bits shows `chmod -R a-w` **is enforced**:

   | Probe | Result |
   |---|---|
   | append to a file inside the locked package | **refused** (`Permission denied`) |
   | create a new file inside the locked directory | **refused** |
   | same two operations on an unlocked sibling in the same directory | **succeeded** |
   | `os.access(path, W_OK)` | returns `True` — also lying |

   Read-only locks are now applied and empirically verified on: `GUMAS_ENGINE_LINEAGE__2026-08-18/` and `.zip`, `GUMAS_V2_TACTICAL_RECOVERY__2026-08-12/` and `.zip`, `UNRECOVERABLE_ZIP_MEMBERS__2026-08-18/`, and **both archive witnesses** `archives/sim_archives/GUMAS_SIM_2.0.zip` and `GUMAS_SIM_2.0 2.zip`. Manifests re-verified after locking: 17/17, 14/14, 68/68; witness hashes unchanged.

   To unlock later: `chmod -R u+w <path>`.

   This was the same failure mode the whole investigation is about — trusting a reported attribute over an observed one. Corrected in place; Addenda A–E still carry the wrong claim in their preservation sections.
2. Copy the six engine ZIPs to cold storage alongside the two `GUMAS_SIM_2.0*.zip` witnesses. They are the only complete record of the v1.x progression. A read-only bit is not a backup — it survives accident, not disk failure. This remains the highest-value outstanding action, and it does need your local shell (no network egress from the device bridge).

**Findings requiring an owner decision — not acted on here**

3. **`aurora-quantum-forge-ops` and `validate_v3.py` are validating the wrong engine.** Every v3 validation run to date exercised a 6+5-phase engine against a 15+5-phase specification. Whether to re-point them at v2.0, re-scope the v3 spec to 6 phases, or treat prior validation results as void is a decision, not a repair.
4. **v2.0 cannot be imported as it stands** even after recovery — `engine.py`, `scenarios.py`, and `modules/gumas/__init__.py` are in `_REDUNDANT_FILES_ARCHIVED/`, not in the staging tree. Restoring them is a one-command move; doing so is out of scope for this pass.
5. **Two combat call sites in v2.0, and they disagree.** Reading them side by side sharpens the 2026-08-12 defect report:

   | Site | Path | Call | Status |
   |---|---|---|---|
   | `engine.py:763` | Phase 9 `_combat_resolution_tick` | `resolve_battle(combat=None, attacker_fleets=…, defender_fleets=…, topology_manager=…)` | correct name, but passes `combat=None` into a parameter typed `CombatState`, which `combat.py:110` dereferences |
   | `engine.py:1388` | event handler `_handle_fleet_battle` | `resolve_combat(fid_a, fleets_a, fid_b, fleets_b, location)` | **method does not exist** — `combat.py:57` `CombatResolver` defines only `resolve_battle`; the signature and arity don't match either |

   These are not one bug twice. The event-driven path (a queued `FLEET_BATTLE` event) raises `AttributeError`; the tick-driven path (Phase 9) raises on the `None` dereference. v2.0 has never executed either. Reported, not repaired.

Per the standing operating rule, no replacement tactical code was created and no defect was repaired.

---

*11 engine files preserved byte-exact. No candidate modified, reformatted, or executed. Syntax verified by AST parse only. All hashes computed on unmodified bytes.*
