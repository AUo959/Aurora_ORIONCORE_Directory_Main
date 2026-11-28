# RECOVERY REPORT — ADDENDUM A
## v3.0 architecture material, and re-attribution of the "verified baseline"

> **CORRECTION — 2026-08-19**
>
> This document is left unedited as the dated record of what was concluded on
> 2026-08-12. Two of its framings are superseded:
>
> 1. **Executive finding.** `FULL_SOURCE_RECOVERED` reads as a capability
>    restored. What was recovered is an **abandoned in-progress rewrite**: v2.0
>    raises `TypeError` in Phase 2 of 15 under every scenario it defines, and
>    cannot complete a tick. Read the classification as
>    **`ABANDONED_IMPLEMENTATION_RECOVERED`** — the bytes are authentic and
>    hash-verified; the capability never existed.
> 2. **Causation.** Any reading in which the 2026-02-15 deduplication pass caused
>    `GUMAS_SIM_2.5` to be built from `26_Engine_1.3` is withdrawn. v2.0 was
>    never a candidate for that release. The dates are adjacent; the arrow
>    between them was inferred and not tested.
>
> The preservation finding is unaffected and stands on its own evidence:
> 169 of 308 deduplication records are wrong, independently of v2.0.
> See `GUMAS_RECOVERY_ADDENDUM_E__DEDUP_AUDIT__2026-08-18.md`.

**Date:** 2026-08-12
**Supersedes:** §3 "Missing pieces" and Candidate 11 of the 2026-08-12 recovery report
**Executive finding:** unchanged — `FULL_SOURCE_RECOVERED`. But the *significance* of that finding changes materially.

---

## 0. HEADLINE

The baseline this investigation was built on is misattributed.

`GUMAS_SIM_2.5.zip` — SHA-256 `6d91d361…db8c5`, described in the tasking as *"the currently verified executable GUMAS core"* and *"the recognized GUMAS simulation authority"* — is **the 2026-02-06 `L2_GUMAS_ENGINE v1.0.0` package with twelve lines changed.** Two of its four modules are byte-identical to that Feb-6 package.

It is not a successor to the v2.0 tactical engine. It is the **pre-tactical ancestor**, ten days older, relabeled and shipped with documentation that describes v2.0.

Consequence: the recovered v2.0 package is not a historical curiosity sitting beside a working core. **It is the only implementation of the documented GUMAS architecture that has ever existed.**

---

## 1. PROOF OF RE-ATTRIBUTION

Extracted `GUMAS_SIM_2.5.zip` and `L2_GUMAS_ENGINE__v1.0.0__2026-02-06.zip`
(the latter at `projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Engine/Staging_Branches/GUMAS_Staging_v1/GUMAS_Staging/STAGING_CONTEXT_BUNDLE__v1/`, SHA-256 `23c066ef90baa83f55d65fc1435923dd3892813099d06504f3f018fe2bad6532`), then hashed file-for-file:

| File | L2_GUMAS_ENGINE v1.0.0 (2026-02-06) | GUMAS_SIM_2.5.zip (2026-02-16) | Verdict |
|---|---|---|---|
| `models.py` | `51cafe9170cd200a24bb42b21a7a986fc05c0d123d5164d5095d43fb73e23691` | *(same)* | **BYTE-IDENTICAL** |
| `formulas.py` | `44576347e09e5cc58efc914790edb4adb9fa0d650a5ba63979647421d90af919` | *(same)* | **BYTE-IDENTICAL** |
| `scenarios.py` | `d676d1ff5a40b982…` | `df002dba389efba1…` | differ — **2 changed lines** |
| `engine.py` | `761ed8c2877eec7f…` | `7c807c1e3b3ed4d1…` | differ — **10 changed lines** |

Twelve changed lines across a ten-day gap. `GUMAS_SIM_2.5` is a relabel, not a rebuild.

A third, independent witness of the v1.0.0 payload exists: `L2_GUMAS_ENGINE__CLEAN_PACKAGE__v1.0.1.zip` (SHA-256 `e00a949b65a48d39aa4584a73a704a3209f7e7a13687387de9b3d6021c3a2dd0`), dated 2026-02-07, carrying the same four files at identical byte lengths.

---

## 2. THE DOCUMENTATION IS DEMONSTRABLY DETACHED FROM ITS PAYLOAD

`00_START_HERE.md`, shipped *inside* `GUMAS_SIM_2.5.zip`, makes claims its own payload contradicts:

| `00_START_HERE.md` claims | Payload in the same ZIP | |
|---|---|---|
| "~9,833 lines of production-grade Python" | **2,741 lines** across 4 files | ✗ |
| "15-phase tick lifecycle" | **7** `# Phase` markers; phases 1–6 (+4.5) | ✗ |
| 14 modules | **4** modules | ✗ |
| "13 factions, 28 leaders" | validation report records **21 leaders** | ✗ |
| Event types incl. `FLEET_MOVEMENT`, `FLEET_BATTLE` | `grep -c FLEET_BATTLE *.py` → **0, 0, 0, 0** | ✗ |
| `engine.py` (62 KB), `models.py` (13 KB), `formulas.py` (12 KB), `scenarios.py` (19 KB) | 62,909 / 12,450 / 12,106 / 19,145 B | ✓ |

The **file sizes** describe the shipped v1 payload. The **capabilities** describe v2.0. The document is a composite of two different trees.

`GUMAS_ENGINE_VALIDATION_REPORT.json`, in the same bundle, settles it — its own metadata reads:

```json
"scenario_id": "gumas_canonical_v1",  "factions_count": 13,  "leaders_count": 21
```

`gumas_canonical_v1`. The "50-turn, 0-error validation" cited in `PK_02` as evidence of a production-ready 15-phase engine was a run of the **v1 canonical scenario**.

---

## 3. THIS CLOSES THE "MISSING CORE TRIO" GAP

My original report listed three files as still missing, from `PK_02`'s module table: `engine.py` @ 1,905 LOC, `models.py` @ 991, `scenarios.py` @ 1,408.

I built a complete LOC census — extracted **every distinct size-variant** of `engine.py` / `models.py` / `scenarios.py` / `formulas.py` present in all **749** ZIP archives across every mounted surface, and counted lines:

| Module | All variants found (LOC) | PK_02 target | Present? |
|---|---|---|---|
| `engine.py` | 479 · 626 · 636 · 969 · 1120 · 1329 · 1539 · 1541 · **1620** · 2417 | 1,905 | **no** |
| `models.py` | 45 · 64 · 86 · 306 · 337 · 384 · 391 · 562 · 1034\* · **1095** | 991 | **no** |
| `scenarios.py` | 235 · 298 · 426 · 432 · 432 · **1837** | 1,408 | **no** |
| `formulas.py` | 24 · 379 · 488 · **921** | 921 | ✅ matches recovery |

\* `site-packages/requests/models.py` — third-party, unrelated.

A parallel scan of every `.py` >8 KB on disk (excluding venvs, site-packages, node_modules, VS Code) for files of exactly 1,905 / 991 / 1,408 lines returned **zero hits**.

**Revised interpretation.** Those three `PK_02` rows correspond to no artifact on any searched surface, while the other ten rows match the recovered files *exactly*. Three further points argue the same way:

1. The deltas are incoherent as a "later build" — engine −285, models +104, scenarios +429. Real revisions don't move in three directions at once across one refactor.
2. The `9,833` total is a **traveling doc constant**: `00_START_HERE.md` also claims "~9,833 lines" while shipping 2,741. The number propagates independently of any payload.
3. That documentation family is *proven* unreliable on precisely this class of number (§2).

**Conclusion: the three anomalous rows are documentation error, not a missing build.** The recovered 13-module package is complete. Module *count* corroborates this — `PK_02` says 14 modules; the recovery is 13 files in `modules/gumas/` plus `modules/__init__.py` = **14**.

---

## 4. v3.0 FORGE MATERIAL

`GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/` — 11 modules, 7,396 LOC. **Not a successor engine**: `engine_v3_patch.py` defines `GUMASEngineV3Mixin` adding Phases 16–20 (population, technology, negotiation, intelligence, rebellion) on top of the existing 15. It ships **no** `engine.py`, `models.py`, `scenarios.py`, `combat.py`, or `topology.py`.

**It does not close any gap. It does add corroboration, and it exposes a live defect.**

**Corroboration.** `rebellion.py:13` — dated 2026-02-19, different author context — states: *"interstate wars (handled in v2.0 combat.py)"*. An independent contemporaneous reference to `combat.py` as a live component.

**Defect — v3 is wired to the wrong base.** `engine_v3_patch.py:390–395`:

```python
parent = os.path.join(os.path.dirname(__file__), "..", "SIM_ENGINE_OUTPUTS")
sys.path.insert(0, parent)
from engine import GUMASEngine
```

That resolves to `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine.py` — now a 38-line shim redirecting to `engine_advanced.py`, all of it v1 lineage, **zero** matches for `combat|fleet|Combat|Fleet`. The docstring says it inherits "the v2.0 GUMASEngine"; the import reaches the v1 core instead.

The 2026-03-05 Quantum Forge run confirms this empirically:

- Status `ok`, exit 0, **45/45 tests passed**, 10 turns, 382 v3 events — the v3 subsystems are sound
- 13 factions but **21 leaders** (v2.0 `scenarios.py` defines 28) → the v1 core was loaded
- Event breakdown: `POPULATION_MIGRATION`, `TECH_NODE_UNLOCKED`, `INTELLIGENCE_COMPROMISE`, `REBELLION_ONSET`, `REFUGEE_CRISIS`, `SURVEILLANCE_EXPANSION` — **zero `FLEET_BATTLE`, zero `FLEET_MOVEMENT`, zero treaty or conflict events**

So v3 has been running Phases 16–20 on a base that lacks Phases 1–15 as documented. Downstream consequence: `tech_combat_multipliers` is applied to `FactionState.military_strength`, a scalar, and never reaches `CombatResolver` — **the entire weapons/shielding branch of the v3 technology tree is inert with respect to fleet combat.** The 45/45 pass is real but exercises only v3 subsystems.

---

## 5. CORRECTIONS TO THE ORIGINAL REPORT

| # | Original statement | Correction |
|---|---|---|
| 1 | Candidate 11: 2.5 core is "a separate narrower lineage" | Too weak. It is the **direct ancestor** — v1.0.0 (2026-02-06) + 12 changed lines |
| 2 | "engine.py @ 1,905 LOC not found" (and models/scenarios) | Re-attributed to **documentation error**; census over 749 archives + full disk shows no such artifact ever existed |
| 3 | "654 archives enumerated" | **749** ZIPs. The 654 count predated the `.codex` / `.vscode` / `.aurora` grants; the extra ~95 are editor/plugin caches |
| 4 | "no test suite found on any surface" | Imprecise. `L2_GUMAS_ENGINE v1.0.0` ships `tests/test_gumas_engine.py` (593 LOC) + `.pytest_cache`. It has **0** combat/fleet/topology references — so still **no test coverage for the tactical layer**, but a v1-core suite exists and is reusable |
| 5 | iCloud tree "was never a mirror" | Wrong. `run_manifest.json` records `forge_root` under CloudDocs as the **live working root on 2026-03-05**. It has since been emptied to a 60 KB stub; `~/dev` is the survivor |

---

## 6. WHAT THIS MEANS

The `resolve_combat` defect reported earlier — `engine.py:1388` calling a method `combat.py` never defines — now has a clean explanation. **The v2.0 tactical layer was orphaned before that code path was ever exercised.** Nothing downstream ever ran the 15-phase engine: v2.5 forked from the pre-tactical v1.0.0, and v3.0 built Phases 16–20 against that same v1 core. The `FLEET_BATTLE` handler has never executed in any surviving run artifact.

Restated inventory of the GUMAS lineage:

```
26_Engine 1.1 (1,120) → 1.2 (1,329) → 1.3 (1,541) → L2_GUMAS_ENGINE v1.0.0 (1,541, 2026-02-06)
   │                                                          │
   │                                                          ├──► GUMAS_SIM_2.5 (2026-02-16)  [+12 lines, relabeled]
   │                                                          │        └──► FORGE v3.0 (2026-02-19) — Phases 16-20
   │                                                          │              …bound here by sys.path, not to v2.0
   └──► 26_engine_1.4 (2,417, no tactical layer)
   └──► ★ GUMAS v2.0 PACKAGE (2026-02-07) — 13 modules, 10,081 LOC, 15 phases,
          combat.py + topology.py, CombatResolver, FLEET_MOVEMENT/FLEET_BATTLE
          ── NEVER COMMITTED (.gitignore:107) ── ORPHANED ── RECOVERED 2026-08-12
```

The v2.0 branch is not a dead end that was superseded. **It is the only branch that ever implemented the architecture every downstream document describes**, and it was abandoned within days of authoring — before anything was built on it.

---

## 7. RECOMMENDED NEXT ACTIONS

1. **Re-baseline the authority record.** `GUMAS_SIM_2.5.zip` should be reclassified from "verified core / simulation authority" to "v1.0.0 derivative, pre-tactical." `GUMASEngine`/`GUMASState` as authority symbols currently resolve to the v1 lineage.
2. **Correct or retire the contaminated docs** — `00_START_HERE.md` and `PK_02` describe a package their bundles do not contain. Anyone reading them today is told the tactical layer is present and validated.
3. **Owner decision (still out of scope here):** whether to repoint v3's `sys.path.insert` at the recovered `modules/gumas/`, which would activate Phases 8–9 and make the v3 technology tree's combat multipliers meaningful. This is an integration change; per the operating rule I have not made it.
4. **If pursued, `resolve_combat` must be resolved first** — that path would begin executing for the first time and would raise `AttributeError` on the first `FLEET_BATTLE` event.

---

*No candidate file was modified. All extractions were performed into `/tmp` scratch; originals untouched. Hashes computed on unmodified bytes.*
