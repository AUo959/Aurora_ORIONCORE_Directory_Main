# GUMAS SIM 2.0 — ADDENDUM E
## FULL CONTENT-HASH RE-AUDIT OF THE 2026-02-15 DEDUPLICATION PASS

**Date:** 2026-08-18
**Scope:** all 308 records in `07_INDICES/Indices/REORGANIZATION_MANIFEST.json` and `_DEDUPLICATION_REPORT.json`
**Method:** every "duplicate → canonical" assertion re-tested against the actual bytes on disk
**Read-only discipline:** no manifest, archived file, or canonical file was modified. Nothing was deleted. No recovered code executed.

---

## 1. EXECUTIVE FINDING

**`DEDUPLICATION_MANIFEST_SYSTEMICALLY_UNSOUND` — 169 of 308 records (54.9%) are wrong.**

Addendum D established that the 2026-02-15 dedup pass matched on **basename only** and condemned three files of the GUMAS v2.0 tactical package. This audit tested the remaining 305 records the same way. The defect is not confined to those three files: **more than half of every "safe to delete" recommendation in that manifest destroys content that the named canonical does not contain.**

| Disposition | Records | Archived bytes |
|---|---:|---:|
| **DO_NOT_DELETE** — content **not** preserved by the claimed canonical | **169** | **2,014,786** |
| SAFE — archived file is byte-identical to canonical (SHA-256 match) | 127 | — |
| SAFE — archived text is fully contained in the canonical | 7 | — |
| UNVERIFIED — archived file no longer locatable on disk | 5 | — |
| **Total** | **308** | 2,809,019 (manifest's own figure) |

The manifest's headline claim — *"space_savings_potential_bytes: 2,809,019"* — is therefore **71.7% content deletion, not deduplication**.

`07_INDICES/Getting_Started/REORGANIZATION_SUMMARY.txt` still reads **"Safe to delete ✓"** and **"Option 3: Delete all redundant files (recommended)."** Acting on that recommendation today would destroy 169 files whose content exists nowhere else under `projects/GUMAS_SIM_2.0/`.

---

## 2. METHOD

The manifest stores **pre-reorganization** paths, so a naive path lookup fails on every record (the first pass returned 308/308 "canonical not found"). Resolution was therefore done by **longest path-suffix match** against a basename index of the 623 files currently under `projects/GUMAS_SIM_2.0/`, then confirmed by hash.

Four independent tests were applied to every record:

| Test | What it proves |
|---|---|
| SHA-256 equality (archived vs. canonical) | genuine duplicate, or not |
| Size delta | direction and magnitude of the discrepancy |
| **Normalized-text containment** — HTML tag-stripped, JSON key-sorted, Markdown punctuation and whitespace normalized | whether the archived *content* survives inside the canonical even when the bytes differ |
| **ZIP entry set comparison** by `(filename, CRC-32)` | which archive members exist in the condemned bundle but not in the canonical |

Containment matters because a `.md` and its `.html` render legitimately differ in bytes while carrying the same content. Testing content rather than bytes is what makes the 169 defensible instead of merely suspicious — and it is what cleared 7 records that a byte comparison alone would have flagged.

Survivability was then traced across the **entire Aurora tree** (590 ZIPs opened, loose files matched by CRC-32 + size), not just the project directory, so that "irreversible" means irreversible.

---

## 3. FAILURE MODES IN THE ORIGINAL TOOL

### 3.1 Same-name, different-file (31 records)

Declared `duplicate_format` where both files carry the **same extension** and differ in bytes. These are not format variants of anything; they are unrelated files that happened to share a filename.

| Condemned file | Size | Claimed canonical | Size | Δ |
|---|---:|---|---:|---:|
| `26_engine_1.4/engine.py` | 99,134 | `26_Engine_1.2/engine.py` | 54,786 | +44,348 |
| `26_engine_2.0/modules/gumas/scenarios.py` | 59,277 | `26_Engine_1.2/scenarios.py` | 18,821 | +40,456 |
| `26_engine_2.0/modules/gumas/engine.py` | 64,942 | `26_Engine_1.2/engine.py` | 54,786 | +10,156 |
| `ZIPWIZ__GUMAS_OPTIMAL_EXPORT_PACK__v1.5.0` | 126,974 | `…v1.3.1` | 64,720 | +62,254 |
| `Marshals_Sentinels.zip` (Project_Files) | 31,085 | `Marshals_Sentinels.zip` (Entity_Profiles) | 11,049 | +20,036 |

### 3.2 Cross-format claims that were never content-verified (59 records)

`.html`, `.pdf`, `.txt`, and `.json` files declared duplicates of `.md` files. Normalized-text comparison result:

| Outcome | Records |
|---|---:|
| **Divergent** — archived text not present in the canonical | 47 |
| Archived text genuinely contained in canonical (claim valid) | 6 |
| **Canonical is a strict SUBSET of the archived file** | 4 |
| PDF, not compared (binary; flagged as unverified) | 2 |

**Only 6 of 59 cross-format claims hold.**

### 3.3 Inverted supersession — the smaller file was kept (5 records)

The dedup pass kept the file with *less* content:

| Kept as "canonical" | Size | Condemned as redundant | Size |
|---|---:|---|---:|
| `modules/__init__.py` | **0** | `modules/gumas/__init__.py` | **1,412** |
| `…GUMAS_L2_ReferencePacket…v0.3.2.md` | 37,069 | `…v0.3.2.html` | 47,954 |
| `…GUMAS_OriginThread_Synthesis…v0.5.1.md` | 36,206 | `…v0.5.1.html` | 37,309 |
| `ORION_L3_WORKSHOPGATES_0001__v1.0.1.md` | 9,135 | `…v1.0.1.html` | 11,063 |
| `LOG__DRIFT_LOG__v1.1.txt` | 1,352 | `LOG__DRIFT_LOG__v1.1.md` | 1,823 |

The first row is the clearest statement of the defect available: **an empty file was declared the canonical replacement for a 1,412-byte package initializer.** That initializer is the one that exports the ten GUMAS v2.0 subsystem modules.

### 3.4 Bundle-vs-bundle claims that discard members (10 ZIP records)

Comparing archive members by `(filename, CRC-32)`:

| Condemned bundle | Members absent from the "canonical" |
|---|---:|
| `ORION_Perplexity_Space_Operational_Library__v2.0` | 43 |
| `ZIPWIZ__GUMAS_OPTIMAL_EXPORT_PACK__v1.5.0__r1` | 30 |
| `ORION_CORE__WorkshopAndForgeModule__v1.0.0` | 14 |
| `ORION_CORE__WorkshopAndForgeModule__v1.2.0` | 11 |
| `ORION_CORE__WorkshopAndForgeModule__v1.2.1` / `v1.2.2` | 10 each |
| `ORION_BUNDLE__StationWorldbuildingPatterns__v0.1` | 6 |
| `ORION_PROPRIETARY_FORMAT_SLIMPACK__v0.3.0` | 6 |
| `Marshals_Sentinels.zip` | 4 |
| `ORION__WORKSHOP_PASS__L2_MISC__v1.0.0` | 2 |

`Marshals_Sentinels.zip` is worth singling out because it bears on the original tactical search: the condemned copy is a **strict superset** of the canonical, and the four extra members include `marshals_sentinel_ledger.md` (28,868 B) and a further nested `Marshals_Sentinels.zip`. The ledger does survive elsewhere (`03_SIMULATION/Entity_Profiles/` and `GUMAS_SIM_2.5/CanonRec/canon/L2/`), so this one is recoverable — but nothing in the dedup manifest established that.

---

## 4. WHAT IS ACTUALLY AT RISK

Deletion risk was assessed against the **whole Aurora tree**, including the two historical archive witnesses.

| Category | Count | Bytes |
|---|---:|---:|
| Condemned files with a byte-identical copy elsewhere in Aurora | 130 | — |
| **Condemned files surviving ONLY inside `GUMAS_SIM_2.0.zip` / `GUMAS_SIM_2.0 2.zip`** | **29** | **215,299** |
| **ZIP members existing nowhere else in the Aurora tree** | **68 entries** across 8 bundles | — |

**The honest conclusion is narrower than the record count suggests, and more fragile.**

Deleting `_REDUNDANT_FILES_ARCHIVED/` today would not immediately destroy the 169 loose files, because the two archive witnesses in `archives/sim_archives/` still hold the complete pre-reorganization tree. But:

1. **29 files depend on those two ZIPs alone.** They are one deletion, one disk failure, or one "clean up old archives" pass away from permanent loss. The witnesses are not backups — they are undocumented artifacts that happen to exist.
2. **68 ZIP members have no surviving copy anywhere**, including inside the witnesses — they exist only as compressed entries inside the condemned bundles themselves. These are irreversible now.
3. The tactical package files (`engine.py`, `scenarios.py`, `__init__.py`) were in category 1 — which is precisely why recovery was possible on 2026-08-12. That was luck, not design.

Files in the witness-only set include `L2_SYSTEM__GUMAS_L2_ReferencePacket_MachineReadable__v0.3.2` (47,954 B), `L2_SYSTEM__GUMAS_OriginThread_Synthesis__v0.5.1` (37,309 B), `L1_PERSONNEL__OrionStation_HumanRosterWithBios__v1.1` (31,693 B), and the complete `STAGING_MANIFEST__GUMAS_StagingBay` v0.2/v0.3 series.

---

## 5. A SECOND ENGINE LINEAGE, NEWLY SURFACED

The audit turned up an engine variant not covered by the 2026-08-12 recovery:

```
06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/02_FORMAT_DUPLICATES/GUMAS_Staging/
  STAGING_CONTEXT_BUNDLE__v1/26_engine_1.4/engine.py
SHA-256  d0be3ae2429fec988edb111efcae016396fdaa943e19cfcecff07b3b892c8176
99,134 B · 2,417 LOC · mtime 2026-02-06 · only copy under projects/GUMAS_SIM_2.0/
```

It is the **largest single-file engine in the tree** — larger than the 2.0 modular `engine.py` (64,942 B) and nearly double the 1.2 "canonical" it was condemned against.

**It is not the tactical layer.** Verified by content, not by name:

| Symbol | Occurrences |
|---|---:|
| `CombatResolver`, `FleetState`, `CombatState`, `FLEET_BATTLE`, `FLEET_MOVEMENT`, `resolve_battle`, `resolve_combat`, `calc_combat_outcome` | **0 each** |

One class (`GUMASEngine`), banner `Version: 1.0.0`, anchor `GUMAS-ENGINE-CORE-V1`. **Classification: E (later/parallel non-tactical lineage), provenance HIGH.** It matters as the missing intermediate between the 1.2 core and the 2.0 modular split, and it is condemned by a record that is wrong — not because it holds the combat system.

---

## 6. COVERAGE

| Surface | Scanned | Method | Result |
|---|---|---|---|
| Manifest records | 308 / 308 | JSON parse, both sections | 169 unsound |
| Project files hashed | 623 / 623 | SHA-256, full read | resolution index |
| Canonical path resolution | 303 / 308 | longest path-suffix + basename index | 5 unresolvable |
| Cross-format content tests | 59 / 59 | HTML strip, JSON canonicalization, containment | 6 valid |
| ZIP member comparison | 10 / 10 bundle records | `(filename, CRC-32)` set difference | 129 missing entries |
| Aurora-wide survivability | 590 ZIPs + loose files by CRC-32 | full tree walk | 29 witness-only, 68 unrecoverable |
| Tactical-symbol scan of condemned files | 169 / 169 | 21-term case-insensitive content scan, ZIP interiors included | 16 with hits |

**Gaps:**

| Gap | Reason | How to close |
|---|---|---|
| 5 records unresolvable | archived file absent from disk (2 Workshop/Forge ZIPs, 1 language-pack ZIP, 1 `.pyc`, 1 clean-package ZIP) | check `.Trash` and Time Machine — see §7 |
| 2 PDF↔MD pairs not content-compared | no `pdftotext` on the device shell | run locally, or stage the PDFs |
| Tree outside `~/dev` | `~/Documents`, `~/.Trash` not granted | "Add folder" in the desktop app |

---

## 7. RECOMMENDED ACTIONS

**Do now — preservation**

1. **Do not act on `REORGANIZATION_SUMMARY.txt`.** Its "Option 3: Delete all redundant files (recommended)" is unsafe for 169 of 308 records.
2. **Copy `archives/sim_archives/GUMAS_SIM_2.0.zip` and `GUMAS_SIM_2.0 2.zip` to cold storage.** 29 files and the recoverability of most of the rest currently depend on them. This is the single highest-value action in this addendum.
3. ~~Extract the 68 unrecoverable ZIP members.~~ **Done during this audit** — see §7 deliverables. The 8 source bundles were opened read-only and re-verified unchanged afterwards.
4. Apply the read-only lock (still outstanding from the 2026-08-12 report — the device mount refuses `chmod`):
   ```
   chmod -R a-w ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/GUMAS_V2_TACTICAL_RECOVERY__2026-08-12*
   ```

**Owner decisions — not taken here**

5. Preserve `26_engine_1.4/engine.py` as a distinct lineage artifact, or accept it as superseded.
6. Retire the dedup tool, or re-run it with content hashing. Any tool that matches on basename will reproduce this exact failure.
7. Re-audit `01_OLDER_VERSIONS/` (120 records) against **semantic** supersession. This audit proves byte-level non-identity for 116 of them; whether an older version is worth keeping is a curation judgment, not a forensic one.

**Deliverables**

- `recovery/CORRECTED_DEDUP_MANIFEST__2026-08-18.csv` — all 308 records, both SHA-256s, size delta, content test, disposition, risk note
- `recovery/lost_entries.json` — 68 ZIP members with no surviving copy
- `recovery/witness_only.json` — 29 files dependent solely on the archive witnesses
- `recovery/full_rows.json` — complete audit record set
- `recovery/UNRECOVERABLE_ZIP_MEMBERS__2026-08-18/` — **the 68 otherwise-unrecoverable ZIP members, extracted byte-exact**, with `MANIFEST_SHA256.txt`
- `projects/GUMAS_SIM_2.0/06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/DO_NOT_DELETE__FULL_AUDIT_NOTICE__2026-08-18.md` — in-place warning, broadening the 2026-08-12 notice

---

## 8. NOTE ON EVIDENCE HANDLING

Four working files were written into `recovery/` during this audit (`_audit_gumas20_hashes.txt`, `_audit_gumas20_sizes.txt`, `_audit_full_rows.json`, plus the deliverables above). They were staged there because the device bridge cannot transfer files from outside a connected folder. **The device mount refuses `rm` and `mv`**, so they could not be removed remotely. They sit in `recovery/`, not inside the preservation package, so the 2026-08-12 package hashes are unaffected. To clear the two scratch files:

```
rm ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/_audit_gumas20_*.txt \
   ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/_audit_full_rows.json
```

One file **was** written under `projects/GUMAS_SIM_2.0/`: the in-place warning
`06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/DO_NOT_DELETE__FULL_AUDIT_NOTICE__2026-08-18.md` (2,259 B),
placed deliberately so that anyone acting on `REORGANIZATION_SUMMARY.txt` sees the finding.

Integrity re-verified after all work:

- **303 / 303** resolvable archived files re-hashed — **0 changed**
- **14 / 14** files in the 2026-08-12 preservation package verified against `MANIFEST_SHA256.txt` — all OK
- no `__pycache__` or `.pyc` written anywhere in the tree (checked by mtime)

No archived file, canonical file, or manifest was modified, deleted, or executed.

---

*No candidate file was modified. All comparisons performed on unmodified bytes. No recovered code executed.*
