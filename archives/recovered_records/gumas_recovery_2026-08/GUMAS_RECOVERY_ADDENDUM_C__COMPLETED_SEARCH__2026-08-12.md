# RECOVERY REPORT — ADDENDUM C
## Corrected and completed search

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
**Supersedes:** §5 "Surfaces searched" of the 2026-08-12 recovery report, and the archive counts in Addendum A
**Reason for this addendum:** the original sweep was methodologically defective. This documents the defects, the corrected method, and the completed results.

---

## 1. DEFECTS IN THE ORIGINAL SEARCH

| # | Defect | Consequence |
|---|---|---|
| 1 | Filename globs were prefix-anchored: `-iname 'combat*'` not `'*combat*'` | Anything not *beginning* with the term was invisible — `naval_combat.py`, `l2_combat.md`, `web-game-combat/` |
| 2 | Archive sweep matched **filename listings only** (`unzip -Z1 \| grep`) | 749 archives were never opened and content-searched |
| 3 | Only 3 symbols swept (`CombatResolver`, `calc_combat_outcome`, `FLEET_BATTLE`) | The ~15 variants specified in §3 of the tasking — `resolve_combat`, `combat_resolver`, `terrain_modifier`, `line_of_sight`, `occlusion`, `topology_manager` — were never searched |
| 4 | Searches ran as `timeout 35 … \| head -200` with no exit-status check | Truncation would have been silent |
| 5 | No binary-document text extraction | 130 `.docx`, 700 `.pdf`, 19 `.pptx/.xlsx`, 41 `.ipynb` unread — including `Aurora_GUMAS_Salvage_Specification_v1.0.docx`, which appeared in my own output |
| 6 | No nested-archive recursion | 1,479 archives-inside-archives unopened |
| 7 | Full git-object scans on 3 of 6 repos only | `aurora-cloudbank-symbolic` (986 refs), `qgia-knowledge-spine`, `qgia-knowledge-library` had ref-name scans only |
| 8 | Archive count reported as 654 | Predated the `.codex`/`.vscode`/`.aurora` grants; true count is 749 |

**Root cause:** I searched for the artifact I expected rather than building a complete index first and querying it. The corrected method builds one master index (`find -type f`, exit 0, **188,824 files**) and derives every subsequent question from it.

---

## 2. COMPLETED SURFACE COVERAGE

| Surface | Scope | Method | Result |
|---|---|---|---|
| Master file index | **188,824 files** | single `find`, exit 0 verified | baseline for all queries |
| Filename sweep | substring `*combat* *topology* *fleet* *battle* *tactical*` | 305 raw matches | **DuelSim surfaced** (new) |
| Filesystem content | 13-variant regex, case-insensitive, `dev` tree | `grep -rliE` | 64 files — all known, doc, or recovery copies |
| Filesystem content | same, CloudDocs / Desktop / Downloads / `.aurora` | `grep -rliE` | 13 files, **all Electron/VS Code binaries** (`occlusion` in graphics code) |
| Archives — interiors | **749 / 749** opened, `.py .md .txt .json .ipynb` streamed and grepped | `unzip -p` | 12 hit; all resolve to known witnesses, the recovery package, or documentation |
| Nested archives | **1,479 / 1,479** (2,361 entries less `__MACOSX` forks) | extract-then-grep | 4 hits, all the same `Aurora_Archive_2.0.zip` (docs) |
| `.docx / .pptx / .xlsx` | **149 / 149** | XML strip + grep | 1 hit — `META_ANALYSIS_GUMAS_SIM_2.5` (Category D) |
| `.pdf` | **700 / 700** | `pdftotext` | 1 hit — `AURORA PROJECT STATE REPORT 2026 03 02` (Category D) |
| `.ipynb` | 41 | direct grep | 0 |
| `.7z / .rar` | — | index query | **none exist** |
| `.bak/.old/.orig/.patch/.diff/.rej` | 10 total, 4 non-noise | inspected | none tactical |
| `.pyc` orphans | 15,757 total; Aurora-context bytecode without adjacent source | pairwise check | **0 orphans** |
| Git — all 6 repos | Aurora main (5,862 obj + 4,415 unreachable) · CanonRec · DuelSim · **cloudbank (986 refs, 1,927 unreachable, 16,016 blobs)** · qgia-spine (66) · qgia-library (141) | `cat-file --batch-all-objects` full content scan | 2 blobs, both Category D documents |
| Codex sessions | ~1 GB `sessions` + `archived_sessions` | full-text | 7 rollouts mention `CombatResolver`; **0** contain `class CombatResolver` |
| ChatGPT exports | `conversations.json`, `chat.html`, `deep_filtered_galactic_union_*` | full-text | Category D — a narrative `combat_outcomes` dict only |

**Not searched — access denied by device:** `~/Documents`, `~/.Trash`. Both are refused as non-grantable; they require the folder picker in the desktop app.

---

## 3. ARTIFACTS THE CORRECTED SEARCH FOUND

### 3.1 DuelSim — ~15,000 LOC combat subsystem — **Category F**

`GUMAS_SIM_2.5/DuelSim/` — an entire engagement-resolution codebase never surfaced by the original sweep.

| Module | LOC |
|---|---|
| `DuelSim_v2.0/duel_sim_v2_0.py` | 3,138 |
| `DuelSim_v2.0/viz_v1_0.py` | 2,412 |
| `archive/legacy_dirs/DualSim_Arena_FullStack_v0.2/core/duel_sim.py` | 1,746 |
| `archive/legacy_dirs/DualSim v1.0.3/duel_sim_v1_0_3.py` | 1,746 |
| `archive/legacy_code/duel_sim1.0.2.py` | 1,703 |
| `archive/legacy_code/duel_sim.py` | 1,579 |
| `DuelSim_v2.0/historical_presets_v2_0.py` | 1,313 |
| + 13 more (`app_server.py`, release gates, validators, presets) | |

Plus `archive/data_exports/output_snapshot__2026-03-04/web-game-combat/` (state JSON + screenshots).

**Classification F — unrelated, with evidence:** it is a *historical fencing duel* simulator (`WeaponType`, `StyleType`, `FencerProfile`, `DuelSimulator`, katana/rapier/messer, Liechtenauer/Destreza/Bolognese). Zero `GUMAS`, `EOS_SEED_ORION`, `Picard_Delta_3`, or L2 anchors. It is a sibling project under `GUMAS_SIM_2.5`, not the L2 tactical engine. The `script_1.py` / `script_2.py` plotly chart generators supplied by the owner originate here (`archive/legacy_dirs/exported-assets_Perplexity_DualSim/`).

### 3.2 `Aurora_Archive_2.0.zip` — corrected architecture set — **Category D, NEW**

Path: `projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/Aurora_Archive_2.0.zip`
SHA-256 `badcc55d824a0004735fa4de2db4afa2a66ac3bfcee81d110d30f77cee56cdf6` · 41,645 bytes · 2026-02-13

Five documents, none previously seen:
`AURORA_CORRECTED_ARCHITECTURE.md` · `AURORA_MASTER_SYNTHESIS_CORRECTED.md` · **`GUMAS_2_0_DEEP_DIVE_CORRECTED.md`** (1,184 lines, SHA-256 `c27ba29c…`) · `AURORA_QUANTUM_FORGE_DEEP_DIVE_CORRECTED.md` · `L2_CORRECTION_SUMMARY.md`

**Materially important — a third API signature.** The corrected deep dive documents:

```
├── resolve_battle(attackers, defenders, location) → BattleResult
```

Against the two already known:

| Source | Signature |
|---|---|
| `GUMAS_2_0_DEEP_DIVE_CORRECTED.md` (2026-02-13) | `resolve_battle(attackers, defenders, location) -> BattleResult` |
| `combat.py` as shipped | `resolve_battle(combat, attacker_fleets, defender_fleets, topology_manager) -> Dict` |
| `engine.py:1388` caller | `resolve_combat(fid_a, fleets_a, fid_b, fleets_b, location)` |

Documentation, module, and caller disagree three ways. This is the strongest evidence yet that the tactical layer was abandoned mid-integration rather than completed and later lost.

The same document independently records `engine.py (1,100 lines of code)` and **`Test Coverage: <30%`**. `L2_CORRECTION_SUMMARY.md` corrects a narrative-layer error (L2 as operational infrastructure vs. testing environment), not code.

### 3.3 `GUMAS v2` docx trilogy — embedded executable source — **Category C, NEW**

`projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/`, all 2026-02-06:

| File | SHA-256 | Bytes |
|---|---|---|
| `GUMAS v2 Core Modules.docx` | `dbed98c6f82d867b498bec619c1618dd0a73ffd49db3b6a7e2497184d8db9549` | 72,596 |
| `GUMAS v2 Part 2.docx` | `a7ad132387170789d536231a51d5952301b7bb49c150e99c7687d14ada8695d4` | 69,338 |
| `GUMAS v2 Part 3.docx` | `d949a21482028df5183ac22a51910e36f9c7a7fa3097b9fae7199a2361928776` | 234,902 |

Header: *"GUMAS v2 – Core Python Modules (Part 1 of 3) — Complete Executable Source Code — Save each code block as a separate .py file."*

Eight modules of genuine document-embedded source: `models_v2.py`, `formulas_v2.py`, `treaty_engine.py`, `coalition_engine.py`, `forecaster.py`, `engine_v2.py`, `scenarios_v2.py`, `demo.py`.

This qualifies under §8 of the tasking as recoverable source evidence — **but it is not the tactical layer, and it is a different lineage.** Its `FactionType` is `SUPERPOWER / REGIONAL_POWER / MINOR_POWER / TRADE_HUB / INSURGENT`; the recovered v2.0 uses `FEDERATION / AUTHORITARIAN / CULTURAL_SPIRITUAL / …`. Its `BiasType` includes `PRIDE_BASED`, `TRADE_PRIORITY`, absent from the recovered set. Classes defined across all three parts: `BiasType, CoalitionEngine, CoalitionState, CoalitionType, ConflictPhase, ConflictState, EventType, FactionState, FactionType, GUMASEngineV, GUMASForecaster, GUMASState, LeaderState, SimulationEvent, SystemLocation, TickResult, TreatyEngine, TreatyPhase, TreatyState` — **no combat, topology, or fleet classes**. Pre-tactical, one day before the tactical modules were authored.

### 3.4 Other new surfaces — all Category D/F

- **`.codex/.chatgpt-projects/g-p-685e005b…/sources/GUMAS_SIM_2.5.zip`** — an entire ChatGPT-project attachment surface never searched. Contents are a byte-identical duplicate of the baseline (`6d91d361…`); its 11 symbol hits are all in `.md` docs, confirming the Addendum A documentation-contamination finding from an independent copy.
- **`META_ANALYSIS_GUMAS_SIM_2.5__v1.0__2026-02-19.docx`** — dated the same day as the v3 Forge; line 823 independently maps the subsystem set: *"GUMAS Engine → models.py, formulas.py (always), topology.py / combat.py / economics.py / media.py / precursors.py / doctrine.py / sentinels.py (v2.0 subsystems)"*.
- **`AURORA PROJECT STATE REPORT 2026 03 02.pdf`** — lists a *different* v2.0 event taxonomy (`COALITION_FORMED`, `SUPPLY_DISRUPTION`, `CYBERWAR_ATTACK`, `CULTURAL_SCHISM`, `REFUGEE_CRISIS`) than the 16 in the recovered `models.py`. Further documentation drift.
- **`aurora_forecast` / `FORCAST.zip`** — a separate forecasting lineage with its own `engine.py`, `models.py` (562 LOC), `formulas.py` (488 LOC), `scenarios.py`, `ensemble.py`, `calibration.py`, `state_estimator.py`. Doc-level symbol matches only.
- **ChatGPT conversation exports** (~15 MB each) — `conversations.json`, `chat.html`, `deep_filtered_galactic_union_simulation_conversations.json`. Only match is a narrative `combat_outcomes` dict inside a pandas snippet.
- **`Aurora_GUMAS_Salvage_Specification_v1.0.docx`** (`a201b053…`, 2026-07-27) — governance baseline, scope *"legacy artifacts through v2.3.0 / April 2025"*. Separates canonical data from symbolic presentation. No engine source.

---

## 4. VERDICT AFTER COMPLETION

**Executive finding unchanged: `FULL_SOURCE_RECOVERED`.**

Across 188,824 indexed files, 749 archives opened by content, 1,479 nested archives, 149 Office documents, 700 PDFs, 41 notebooks, 15,757 bytecode files, six Git repositories including 1,927 unreachable objects, ~1 GB of AI session logs, and the ChatGPT export corpus — **exactly one implementation of the GUMAS L2 tactical layer exists**: the 13-module package recovered on 2026-08-12, present on disk in two split locations and in two CRC-matching archive witnesses.

No second implementation. No alternate revision of `combat.py` or `topology.py`. No `resolve_combat` definition anywhere on any surface.

What the corrected search *did* change:

1. **DuelSim** must be inventoried as a distinct ~15,000 LOC combat subsystem, classified F with evidence rather than omitted.
2. **A third `resolve_battle` signature** is now documented, strengthening the mid-integration-abandonment conclusion from Addendum B.
3. **A complete pre-tactical v2 source bundle exists in document-embedded form** (the docx trilogy) — a real Category C artifact for the v1.0.0-era lineage.
4. **Coverage claims in the original report were overstated.** They should be read as superseded by §2 above.

---

## 5. REMAINING GAPS

| Gap | Status |
|---|---|
| `~/Documents` | Device refuses the grant. Requires **Add folder** in the desktop app |
| `~/.Trash` | Same |
| GitHub remote branches / PRs for `AUo959/*` | Local clones fully scanned incl. `origin/*` refs and unreachable objects; no network egress from the device shell. Low value given `projects/*` was never tracked |
| Time Machine / APFS local snapshots | `/Volumes/.timemachine` is not a grantable path from this sandbox. Requires `tmutil listlocalsnapshots /` run locally |

---

*No candidate file was modified. All extraction was performed into `/tmp` scratch; originals untouched. All hashes computed on unmodified bytes.*
