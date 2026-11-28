# RECOVERY REPORT — ADDENDUM D
## Root cause: filename-based deduplication misclassified the v2.0 engine as a duplicate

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
**Status:** Root cause established with primary-source evidence
**Severity:** Active preservation risk — the affected files sit in a directory whose own documentation recommends deleting it

---

## 1. FINDING

The GUMAS L2 v2.0 tactical package was not lost. It was **administratively condemned** by a deduplication pass on 2026-02-15 that matched files on **basename alone**, declared the v2.0 engine a duplicate of the unrelated v1.2 engine, and moved it into a directory documented as *"Safe to delete ✓"*.

Three files — the engine, the scenario builder, and the package manifest — exist in **exactly one location each on the entire filesystem**, and that location is inside the delete-recommended pile.

---

## 2. PRIMARY EVIDENCE

### 2.1 The instruction

`projects/GUMAS_SIM_2.0/07_INDICES/Getting_Started/REORGANIZATION_SUMMARY.txt` (2026-02-15, 91 lines):

```
  Redundant Files Archive: _REDUNDANT_FILES_ARCHIVED/
    02_FORMAT_DUPLICATES/
      - 188 files (1.33 MB)
      - Safe to delete ✓

RECOVERY OPTIONS:
  Option 2: Delete format duplicates (safe)
    - 188 files (1.33 MB gained)
    - Identical content in main archive
    - Low risk

  Option 3: Delete all redundant files (recommended)
    - 308 files (2.68 MB gained)
    - Full cleanup of main archive
    - All files recoverable from backup
```

The claim **"Identical content in main archive"** is false for three files. The claim **"All files recoverable from backup"** is true only because two `sim_archives` ZIPs happened to be retained.

### 2.2 The misclassification

`07_INDICES/Indices/_DEDUPLICATION_REPORT.json`:

```json
{
  "duplicate_file": "engine.py",
  "duplicate_path": "GUMAS_Staging/STAGING_CONTEXT_BUNDLE__v1/26_engine_2.0/modules/gumas/engine.py",
  "duplicate_size_bytes": 64942,
  "canonical_file": "engine.py",
  "canonical_path": "26_Engine_1.2/engine.py",
  "canonical_size_bytes": 54786,
  "reason": "duplicate_format"
}
```

`07_INDICES/Indices/REORGANIZATION_MANIFEST.json` — 308 records, three of which concern the v2.0 package:

| File moved | Size / LOC | Declared canonical | Canonical size / LOC | Delta |
|---|---|---|---|---|
| `engine.py` | 64,942 B / **1,620** | `26_Engine_1.2/engine.py` | 54,786 B / 1,329 | **+10,156 B, +291 LOC** |
| `scenarios.py` | 59,277 B / **1,837** | `26_Engine_1.2/scenarios.py` | 18,821 B / 426 | **+40,456 B, +1,411 LOC (3.1×)** |
| `__init__.py` | 1,412 B / **34** | `.../26_engine_2.0/modules/__init__.py` | **0 B** | matched against an **empty file** |

All three carry `"reason": "duplicate_format"`.

### 2.3 Why the substitutions are wrong

- **`26_Engine_1.2/engine.py`** is the v1.2 pre-tactical engine. Verified earlier in this investigation: `grep -c 'CombatResolver|FLEET_BATTLE|FleetState'` → **0**. It has no combat, no topology, no fleet handling. It cannot substitute for the v2.0 engine under any reading.
- **`26_Engine_1.2/scenarios.py`** at 426 LOC cannot substitute for an 1,837-LOC builder that constructs 13 factions, 24 leaders, 13 fleets, 4 culture movements, galaxy topology, economy, media, precursor sites, operatives and doctrines.
- **`modules/__init__.py`** is a zero-byte package marker. The file it was said to duplicate is the 1,412-byte `GUMAS-PACKAGE-V2` manifest that names all twelve subsystems and carries `__version__`, `__anchor__`, `__seed__`, `__ethics__`.

### 2.4 Uniqueness confirmed

Query against the complete 188,824-file index:

```
grep -iE '/26_engine_2\.0/modules/gumas/(engine|scenarios)\.py$' ALL.txt
→ .../06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/02_FORMAT_DUPLICATES/.../engine.py
→ .../06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/02_FORMAT_DUPLICATES/.../scenarios.py
```

**One path each.** No copy in `02_DEVELOPMENT/`. No copy anywhere else on disk.

---

## 3. THE FULL CAUSAL CHAIN

```
2026-02-06  L2_GUMAS_ENGINE v1.0.0 authored (pre-tactical, 4 modules)
2026-02-07  GUMAS v2.0 tactical package authored — 13 modules, 10,081 LOC
            combat.py · topology.py · CombatResolver · FLEET_MOVEMENT/FLEET_BATTLE
            └─ executed once under CPython 3.10 (combat/topology .pyc, 22:41–22:43)
            └─ never committed: .gitignore:107 excludes /projects/*
2026-02-12  DEEP_PARSE + FORGE_MODE reports written against it
2026-02-13  GUMAS_2_0_DEEP_DIVE_CORRECTED.md — documents a 3rd resolve_battle signature
2026-02-15  ★ DEDUPLICATION PASS — basename matching
            ├─ 10 subsystem modules  → 02_DEVELOPMENT/…/26_engine_2.0/modules/gumas/
            └─ engine.py, scenarios.py, __init__.py
                                     → _REDUNDANT_FILES_ARCHIVED/02_FORMAT_DUPLICATES/
                                        marked "Safe to delete ✓", full cleanup "recommended"
2026-02-16  GUMAS_SIM_2.5 published — v1.0.0 payload + 12 changed lines,
            wrapped in v2.0 documentation (see Addendum A)
2026-02-19  FORGE v3.0 built against ../SIM_ENGINE_OUTPUTS — i.e. the v1 lineage,
            not the v2.0 package it claims to extend (see Addendum B)
2026-08-12  Recovered. Package reunited and hash-verified.
```

The tactical layer never failed, was never superseded, and was never deliberately retired. **A filename collision retired it.**

---

## 4. WHAT WOULD HAVE HAPPENED

Had Option 2 or the *recommended* Option 3 been executed at any point in the last six months:

- `engine.py`, `scenarios.py`, `__init__.py` — permanently deleted from disk
- The 10 surviving subsystem modules in `02_DEVELOPMENT/` — orphaned. No engine, no scenario builder, no package manifest. `combat.py` and `topology.py` would import `.models` and `.formulas` successfully but nothing would instantiate `CombatResolver` or `TopologyManager`
- Recovery would then have depended entirely on two `sim_archives` ZIPs that no documentation identifies as load-bearing, and which are themselves stored inside the same `archives/` tree

The two ZIP witnesses are the only reason this is a recovery report rather than a loss report.

---

## 5. ACTIONS TAKEN

**Notice placed on disk** — new file, nothing existing modified:

```
projects/GUMAS_SIM_2.0/06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/
  DO_NOT_DELETE__MISCLASSIFICATION_NOTICE__2026-08-12.md   (1,894 bytes)
```

It states the misclassification, tabulates the three false canonical mappings, names the affected SHA-256s, points to the recovery package and the two archive witnesses, and directs the reader not to execute Options 2 or 3.

**Read-only lock — still outstanding.** `chmod -R a-w` was attempted twice; the device mount forces mode `600` and does not honour it. Run locally:

```bash
chmod -R a-w ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/GUMAS_V2_TACTICAL_RECOVERY__2026-08-12*
```

---

## 6. RECOMMENDATIONS

1. **Do not execute the cleanup options.** `REORGANIZATION_SUMMARY.txt` and `_REDUNDANT_FILES_ARCHIVED/README.md` still recommend Option 3. Either amend both, or delete the recommendation outright.
2. **Lock the recovery package** (command above), and mirror the two archive witnesses off-device: `GUMAS_SIM_2.0.zip` `1f9dae31…ff7ed23` and `GUMAS_SIM_2.0 2.zip` `60631444…4d0166f`.
3. **Restore the package to a tracked path.** It currently lives only under `recovery/` and inside a condemned archive directory. Committing it requires amending `.gitignore:107` (`/projects/*`) or placing it outside `projects/`.
4. **Distrust the other 305 dedup records.** Three of three v2.0-package records were wrong. The same basename-only logic produced the remaining 305 classifications; `01_OLDER_VERSIONS/` (120 files) has not been audited against this failure mode.
5. **Never re-run basename-only deduplication.** Any future pass must compare content hashes. This is the same error class that caused my own initial search to miss `DuelSim`, the `Aurora_Archive_2.0` corrected-docs set, and the `GUMAS v2` docx trilogy — matching on names instead of bytes.

---

*No existing file was modified. The notice in §5 is a newly created file. All sizes and hashes were read from unmodified bytes.*
