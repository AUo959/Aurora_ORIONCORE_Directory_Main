# GUMAS SIM — ADDENDUM G
## REMOTE SURFACE CLOSED · RECONCILIATION WITH THE REPOSITORY LINEAGE RECORD

**Date:** 2026-08-18
**Scope:** `AUo959/aurora-cloudbank-symbolic` and `AUo959/CanonRec` — all branches, all tags, all PR heads, full object stores including unreachable objects
**Purpose:** close the last named gap in Addendum C, and reconcile this session's local forensics against `simulation/recovery/GUMAS__LINEAGE__V1_V2_V25_V3_REATTRIBUTION__v1.0__2026-08-12.md`
**Read-only discipline:** clones are bare and local to scratch. Nothing pushed, no branch created, no repository content modified.

---

## 1. EXECUTIVE FINDING

**`REMOTE_SURFACE_CLEARED — NO_UNSEEN_TACTICAL_SOURCE`**, and the repository's lineage record is **confirmed and upgraded from reported to hash-verified**, with two node-identity corrections.

Two things were established.

**The remote holds no historical tactical implementation that recovery missed.** Across both repositories — 1,065 PR heads, 41 branches, 5 tags, 17,524 blobs including every unreachable object — there are **zero** blobs defining `CombatResolver`, `FleetState`, `CombatState`, `resolve_battle`, `resolve_combat`, or `calc_combat_outcome`. The only tactical Python present is the new `gumas_v2_restored` derivative built after 2026-08-12. Addendum C's §13 obligation is now discharged on the network surface as well as the local one.

**The recovery was already carried forward.** `simulation/runtime/gumas_v2_restored/vendor/recovery_b64/part-000…008.b64` decodes to a 75,052-byte ZIP with SHA-256 `039c0f48341aa9847b8400e45a29e41fef734a2b2e80b78bfe3de1abc165ec07` — **byte-identical to this session's 2026-08-12 preservation package.** All 13 module digests match. A ten-phase deterministic tactical restoration programme was then built on it between 2026-08-11 and 2026-08-15.

**This addendum exists because I was wrong about a capability.** Addendum C listed "network-only GitHub branch/PR enumeration" as an unreachable surface, and the repository's lineage record repeated that as a remaining gap. The GitHub *API* is gated in this session; anonymous `git clone` and `git fetch refs/pull/*` are not. I tested the wrong thing and reported a limit that did not exist. The consequence was five days of work in the repository that this session had no visibility into.

---

## 2. WHAT THE REMOTE ACTUALLY CONTAINS

Branch `agent/gumas-flash-rebellion-battle-baseline` (tip `40b5866d`, 2026-08-15, **not merged to `main`**) carries a complete restoration programme:

| Group | Count | Span |
|---|---:|---|
| `ops/task_records/AURORA__TASK_RECORD__GUMAS_DETERMINISTIC_BATTLE_RUNTIME__v1.0 … v2.1` | 12 | 08-12 → 08-15 |
| `simulation/specs/GUMAS__SPEC__DETERMINISTIC_*` | 11 | 08-11 → 08-15 |
| `simulation/receipts/GUMAS__RECEIPT__*_PHASE1 … PHASE10` | 11 | 08-12 → 08-15 |
| `simulation/recovery/` — LINEAGE, RCA, RECOVERY verification | 3 | 08-12 |
| `simulation/restoration/GUMAS__RESTORATION__V2_COMBAT_CONTRACT__v1.0` | 1 | 08-12 |
| `simulation/runtime/gumas_v2_restored/` — engine, smoke test, manifests, vendored payload | 13 | 08-12 → 08-13 |
| `tests/test_gumas_v2_restored_combat.py` | 1 | — |

A sibling branch `agent/gumas-phase2-corrected` (08-12) carries an overlapping 18-file subset. `investigate/l1-fleet-runtime-gap` (08-08) and `feat/1526-corpus-archaeology-phase1` (08-18) are adjacent in subject but contain no tactical definitions.

### Both reported defects were acted on correctly

`GUMAS__RESTORATION__V2_COMBAT_CONTRACT__v1.0` names them verbatim:

> *"1. automatic Phase 9 supplied `combat=None` even though the resolver dereferences `combat.condition`, `combat.turns_active`, and `combat.location`; 2. explicit `FLEET_BATTLE` called an undefined `resolve_combat(...)` method"*

`restored_engine.py:178` constructs a real `CombatState`; `:208` calls `resolve_battle(combat=combat, …)`. The fix lives in a separately versioned restoration with its own source digest, and the archival artifact was left untouched. That is the correct disposition of a reported-not-repaired defect, and it is worth recording that the discipline held end to end.

---

## 3. RECONCILIATION AGAINST THE REPOSITORY LINEAGE RECORD

`GUMAS__LINEAGE__V1_V2_V25_V3_REATTRIBUTION__v1.0` deliberately separates two evidence classes: material independently re-hashed in that workstream, and material "reported" by this session's local sweep and therefore held as strong-but-not-independently-verified. Every "reported" claim is resolved below.

| Claim in the repository record | Status | Evidence now available |
|---|---|---|
| `GUMAS_SIM_2.5` is a v1.0.0 derivative, not a v2.0 successor | **CONFIRMED, sharpened** | 0.997 line similarity to `26_Engine_1.3`; function-set Jaccard 1.00 |
| `models.py` byte-identical to v1.0.0 | **CONFIRMED** | both 12,450 B, same SHA-256 |
| `formulas.py` byte-identical to v1.0.0 | **CONFIRMED** | both 12,106 B, same SHA-256 |
| "`engine.py` and `scenarios.py` differ by twelve lines total" | **CONFIRMED — 10 changed lines, 4 edits** | full diff in §4.3 |
| Payload lacks `combat.py`, `topology.py`, `FleetState`, `CombatState`, `FLEET_MOVEMENT`, `FLEET_BATTLE` | **CONFIRMED** | 18-symbol scan across all 11 lineage engines: every hit is in v2.0 alone |
| v3.0 adds Phases 16–20 but resolves its parent through the v1-derived branch | **CONFIRMED, upgraded to structural proof** | phase fingerprint, §4.4 |
| No alternate tactical revision; missing "core trio" hypothesis retired | **CONFIRMED on two further surfaces** | 588 archives by content + 17,524 remote blobs: zero definitions |
| Three incompatible historical combat API contracts | **CONFIRMED** | `combat.py:69`, `engine.py:1388`, plus the 2026-02-13 deep-dive signature |
| Mid-integration abandonment, not a completed engine later lost | **CONSISTENT** | v2.0 has no descendants and never ran either combat path |
| Remaining gap: "network-only GitHub branch/PR enumeration" | **CLOSED** | this addendum |
| Remaining gaps: `~/Documents`, `~/.Trash`, Time Machine/APFS | **STILL OPEN** | see §6 |

**No claim in the repository record was contradicted.** Two node identities were wrong, and they matter for authority-pinning.

---

## 4. CORRECTIONS AND UPGRADES

### 4.1 `26_Engine 1.x` and `L2_GUMAS_ENGINE v1.0.0` are the same file

The repository lineage diagram shows them as parent and child:

```text
26_Engine 1.x
   |
   +--> L2_GUMAS_ENGINE v1.0.0 (2026-02-06, pre-tactical four-module core)
```

They are one artifact. `L2_GUMAS_ENGINE__v1.0.0__2026-02-06.zip :: modules/gumas/engine.py` and `26_Engine_1.3.zip :: engine.py` are **byte-identical**, SHA-256 `761ed8c2877eec7f6a28181942265cd7f683c5766207d84102f4bbfaf7192b7b`, 63,012 B, 2026-02-06 04:33. The same blob appears in four places:

- `…/Project_Files_GUMAS2_0/26_Engine_1.3.zip :: engine.py`
- `…/STAGING_CONTEXT_BUNDLE__v1/L2_GUMAS_ENGINE__v1.0.0__2026-02-06.zip :: modules/gumas/engine.py`
- `…/Integrated_Docs_Bundle__v1.1__2026-02-07/L2_GUMAS_ENGINE__CLEAN_PACKAGE__v1.0.1.zip :: modules/gumas/engine.py`
- `…/New_Engine_Archive.zip :: mnt/user-data/outputs/gumas_engine/modules/gumas/engine.py`

Corrected diagram:

```text
26_Engine v1.0 (02-05 23:37) -> v1.1 (23:50) -> v1.2 (02-06 00:03) -> v1.3 (02-06 04:33)
                                                                        = L2_GUMAS_ENGINE v1.0.0
                                                                        = L2_GUMAS_ENGINE CLEAN_PACKAGE v1.0.1
        ┌───────────────────────────────────┼───────────────────────────────┐
        v 0.768                             v 0.997                         v (rewrite)
   26_engine_1.4 (02-06 14:02)      GUMAS_SIM_2.5 (02-16)          26_engine_2.0 (02-07 22:26-22:52)
   monolith, 6 phases, no combat            │                       15 phases, FLEET COMBAT
   NO DESCENDANTS                           ├──> engine_base (03-15)        NO DESCENDANTS
                                            ├──> engine_advanced (03-15)
                                            └──< FORGE v3.0 mixin (02-19) — written for v2.0, bound here
```

### 4.2 `Version: 1.0.0` is not an identifier — five distinct engines carry it

The repository record warns against pinning authority on ambiguous symbols such as `GUMASEngine` or `GUMASState`. The warning must extend to the version banner. Every engine from v1.0 through v1.4, plus `GUMAS_SIM_2.5` and `engine_base.py`, declares:

```
Anchor: GUMAS-ENGINE-CORE-V1
Version: 1.0.0
```

Seven files, seven distinct SHA-256s, one banner. Only `26_engine_2.0` declares `2.0.0` / `GUMAS-ENGINE-CORE-V2`. **"L2_GUMAS_ENGINE v1.0.0" therefore does not identify an implementation** — it names a banner shared across a four-month span and a 37,128 → 99,134 byte range. Authority must be pinned by source digest, exactly as the repository record already argues for the v2.0 tree.

Digests for the full v1.x series are in `recovery/GUMAS_ENGINE_LINEAGE__2026-08-18/` (Addendum F) and in cold storage.

### 4.3 The exact `GUMAS_SIM_2.5` delta — four edits, three of them packaging

`GUMAS_SIM_2.5.zip` SHA-256 `6d91d36104b2da89d66e37f6b9b97691470762d4793763784988fb8db84db8c5` — the "verified baseline" named in the original tasking — against `L2_GUMAS_ENGINE__v1.0.0__2026-02-06.zip` SHA-256 `23c066ef90baa83f55d65fc1435923dd3892813099d06504f3f018fe2bad6532`:

| File | v1.0.0 | 2.5 | Verdict |
|---|---:|---:|---|
| `models.py` | 12,450 | 12,450 | **identical** |
| `formulas.py` | 12,106 | 12,106 | **identical** |
| `engine.py` | 63,012 | 62,909 | −103 B |
| `scenarios.py` | 19,159 | 19,145 | −14 B |
| `__init__.py`, `test_gumas_engine.py`, 6 `.pyc` | present | — | dropped |
| 5 documentation files | — | present | added |

The complete source delta:

```diff
# engine.py
-from modules.gumas.formulas import (          +from formulas import (
-from modules.gumas.models import (            +from models import (
-from modules.gumas.scenarios import …         +from scenarios import …
-  trust = self._state.factions.get(party, FactionState(
-      faction_id="", name="", faction_type=FactionType.FEDERATION
-  )).trust_scores.get(mediator, 0.5)
+  trust = self._state.factions.get(party).trust_scores.get(mediator, 0.5) if self._state.factions.get(party) else 0.5

# scenarios.py
-from modules.gumas.models import (            +from models import (
```

Three of the four edits flatten import paths. One changes a defensive lookup. **Nothing was added.** `GUMAS_SIM_2.5` is `26_Engine_1.3` repackaged for flat-directory import, plus five documents describing capabilities the payload does not contain.

The dropped `.pyc` files are themselves evidence: `L2_GUMAS_ENGINE v1.0.0` ships `engine.cpython-311.pyc`, `test_gumas_engine.cpython-311-pytest-8.2.2.pyc`, and a pytest `nodeids` cache. That engine was executed and tested. v2.0 never was.

### 4.4 The v3 binding, proved structurally

The repository record states the v3 parent-import problem as reported. It can now be proved from artifacts alone. Each engine declares its tick sequence explicitly:

| Engine | Phases declared |
|---|---|
| v1.0 – v1.4, `GUMAS_SIM_2.5`, `engine_base` | **1 – 6** (plus a 4.5) |
| `26_engine_2.0` | **1 – 15** |
| `engine_v3_patch` | adds **16 – 20** |

`engine_v3_patch.py`'s own docstring says it adds five phases "after the existing 15" — true only of v2.0. Its import at line 389 resolves through `../SIM_ENGINE_OUTPUTS`, where a 950-byte shim (2026-03-05) aliases `GUMASEngine = GUMASAdvancedEngine`, a v1.3 descendant with six phases. Phases 16–20 therefore run directly after Phase 6, skipping `_fleet_movement_tick` (8), `_combat_resolution_tick` (9), and phases 7, 10–15.

This is a claim anyone can re-derive from the vendored payload plus the engine archives, without access to this device.

---

## 5. THE §13 ANSWER FOR THE REMOTE SURFACE

| Surface | Scanned | Result |
|---|---|---|
| `aurora-cloudbank-symbolic` — branches / tags / PR heads | 34 / 5 / 1,058 | — |
| `CanonRec` — branches / tags / PR heads | 7 / 0 / 7 | — |
| Blobs examined, both repos, incl. unreachable | 17,524 | — |
| Blobs **mentioning** tactical symbols | 39 (all in cloudbank) | 34 documentation, 5 Python |
| The 5 Python blobs | all reachable | `restored_engine.py` ×2, `restoration_smoke.py` ×2, `__init__.py` — all post-2026-08-12 derivatives |
| Blobs **defining** `CombatResolver` / `FleetState` / `CombatState` / `resolve_battle` / `resolve_combat` / `calc_combat_outcome` | **0** | — |
| Unreachable blobs bearing tactical symbols | 15 | all Markdown/JSON drafts of the recovery documents; **0 Python** |

The 15 unreachable blobs are amended or superseded revisions of the recovery documents themselves — the expected residue of an editing session, not lost source.

**Conclusion:** every tactical definition in existence, across every surface now searched, resides in the thirteen files of `26_engine_2.0`. Recovered 2026-08-12; preserved; vendored into the repository; unchanged.

---

## 6. GAPS THAT REMAIN

| Gap | Status | Why |
|---|---|---|
| `~/Documents`, `~/.Trash` | **open** | not connected folders; the device bridge cannot see them. Add them in the desktop app and I can sweep them. |
| Time Machine / APFS local snapshots | **open** | `tmutil` is not present in the device sandbox — verified, not assumed |
| External volumes | **open** | `/Volumes` is not exposed to the sandbox |
| GitHub Issues, PR *discussion*, Actions logs | **open** | the REST API is gated in this session; `git` transport reaches refs and objects only. PR *heads* were fetched and swept; PR comments were not. |
| 2 PDF↔MD dedup pairs (Addendum E) | **open** | no `pdftotext` on the device shell |

Each of these is now a tested limit rather than an assumed one.

---

## 7. WHAT IS NEW SINCE THE REPOSITORY RECORD WAS WRITTEN

The repository lineage record predates three findings.

1. **The deduplication defect is systemic, not confined to the tactical trio.** 169 of 308 manifest records are wrong — the named canonical does not contain the condemned file's content. 68 archive members exist nowhere else in the Aurora tree and have been extracted. `REORGANIZATION_SUMMARY.txt` still recommends deleting all of it. — Addendum E, `CORRECTED_DEDUP_MANIFEST__2026-08-18.csv`
2. **The engine lineage is resolved to eleven hash-identified artifacts**, with the six original engine archives preserved. — Addendum F, `recovery/GUMAS_ENGINE_LINEAGE__2026-08-18/`
3. **Everything is in cold storage.** `iCloud Drive/Aurora_ORIONCORE_Directory_Main/_COLD_STORAGE__2026-08-18/` — 22 files, both witnesses, all preservation packages, all reports, manifest 21/21 verified. Local originals locked read-only and verified by write probe.

---

## 8. A METHOD DEFECT THIS EXPOSED

`scripts/sweep_git.py` in the `forensic-source-recovery` skill locates repositories by walking for a `.git` **directory**. Against bare clones it reported *"repositories found: 0 · TOTAL blob hits: 0"* — a clean, confident, entirely false negative, indistinguishable from a searched-and-empty result.

This is the same failure class as the two capability errors above and as the original basename-matching bug: **a structural assumption that fails silently.** The fix is to detect a repository by `git rev-parse --git-dir` rather than by directory name, and to make the sweeper accept explicit repository paths.

Two capability claims in this session's earlier addenda were also wrong and are corrected here for the record:

| Claim | Reality | How it was found |
|---|---|---|
| "the device mount refuses `chmod`" (Addenda A–E) | `chmod -R a-w` is enforced; only the *reported* mode bits are synthetic | write probe, after the owner asked whether I was sure |
| "no network egress for GitHub branches/PRs" (Addendum C) | anonymous clone and `refs/pull/*` fetch both work | tested `git`, having previously only tested the API |

In all three cases the error was trusting a reported attribute over an observed behaviour. That is precisely the failure the recovery method exists to prevent, and it recurred three times inside the work that documents it.

---

## 9. RECOMMENDED ACTIONS

**Repository record**

1. Update `GUMAS__LINEAGE__V1_V2_V25_V3_REATTRIBUTION` to v1.1: merge the `26_Engine 1.x` and `L2_GUMAS_ENGINE v1.0.0` nodes into one artifact pinned by `761ed8c2877eec7f…`; move the ten reconciled claims from the "reported" evidence class to hash-verified; record the banner-ambiguity finding alongside the existing `GUMASEngine`/`GUMASState` warning; strike the closed GitHub gap.
2. Vendor the six engine-archive digests (Addendum F §7) so the v1.x lineage can be re-derived without this device.

**Preservation**

3. `agent/gumas-flash-rebellion-battle-baseline` is **not merged to `main`** and carries the entire ten-phase restoration. A branch is not an archive. Merge it, tag it, or mirror it.

**Owner decisions — not taken here**

4. Whether to re-point `engine_v3_patch` / `validate_v3.py` / `aurora-quantum-forge-ops` at restored v2.0, re-scope the v3 spec to six phases, or void prior v3 validation results. The repository record already flags this as requiring owner approval; §4.4 supplies the structural proof it was waiting on.
5. Whether to act on Addendum E — 169 wrongly condemned records, and a `REORGANIZATION_SUMMARY.txt` still recommending deletion.

Nothing was pushed to either repository. No branch, tag, or file was created remotely. Both clones are bare, local to scratch, and discarded with this session.

---

*No archival artifact modified. No recovered code executed. All comparisons on unmodified bytes; syntax verified by AST parse only.*
