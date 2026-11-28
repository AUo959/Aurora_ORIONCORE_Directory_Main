# AURORA / GUMAS — TACTICAL SOURCE RECOVERY REPORT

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

**Investigation date:** 2026-08-12
**Device:** traviss-macbook-air-local (darwin/arm64)
**Scope:** Recovery and provenance identification of the historical GUMAS v2.x fleet/combat tactical layer
**Operating constraint honored:** No replacement tactical code was written. No candidate was reformatted, renamed, merged, or repaired. No recovered code was executed (validation was AST-parse only, which does not execute module bodies).

---

## 1. EXECUTIVE FINDING

### `FULL_SOURCE_RECOVERED`

The complete historical **GUMAS L2 Multi-Agent Galactic Simulation Package v2.0** — 13 Python modules, 10,081 LOC, including `combat.py` and `topology.py` — survives intact on disk and is independently corroborated by two separate ZIP archive witnesses with matching CRC32 checksums.

Every single high-priority target symbol was located in authentic executable source:

| Target symbol | Found | Location |
|---|---|---|
| `CombatResolver` | ✅ | `combat.py:57` (class def) |
| `FleetState` | ✅ | `models.py` (dataclass) |
| `CombatState` | ✅ | `models.py` (dataclass) |
| `FLEET_MOVEMENT` | ✅ | `models.py` → `EventType.FLEET_MOVEMENT = "fleet_movement"` |
| `FLEET_BATTLE` | ✅ | `models.py` → `EventType.FLEET_BATTLE = "fleet_battle"` |
| `calc_combat_outcome` | ✅ | `formulas.py`, called at `combat.py:113` |
| topology / terrain system | ✅ | `topology.py` (`TopologyManager`, 905 LOC) + `combat.py:39 get_terrain_modifiers()` |
| Expanded tactical lifecycle | ✅ | `engine.py` 15-phase tick; Phase 8 `_fleet_movement_tick`, Phase 9 `_combat_resolution_tick` |

**Critical negative for provenance:** the tactical tree was **never committed to Git**. `/projects/*` is excluded by `.gitignore:107` in the Aurora root repository, and `git ls-files 'projects/GUMAS_SIM_2.0*'` returns 0. This explains why the material was invisible to any repository-based search and why it did not travel with the 2.5 lineage.

---

## 2. CANDIDATE INVENTORY

### CANDIDATE 1 — Category **A. VERIFIED ORIGINAL SOURCE** (tactical subsystem modules)

- **Path:** `~/dev/Aurora_ORIONCORE_Directory_Main/projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Engine/Staging_Branches/GUMAS_Staging_v1/GUMAS_Staging/STAGING_CONTEXT_BUNDLE__v1/26_engine_2.0/modules/gumas/`
- **Repository / branch / commit:** none — untracked, `.gitignore`-excluded
- **Modification date:** 2026-02-07 (file mtimes preserved; ZIP central directory records 22:26–22:52 UTC)
- **Executable:** yes — all files `ast.parse()` clean
- **Integrates with known GUMAS core:** yes — `from modules.gumas.models import ... GUMASState`, `from modules.gumas.formulas import calc_combat_outcome, calc_combat_losses`
- **Provenance confidence:** **HIGH**

| File | LOC | Bytes | SHA-256 |
|---|---|---|---|
| `combat.py` | 374 | 12,350 | `ff486487b9dbac8abbc87824ead5ae0aadfdce7ab366c0a0cc164bb36053bfb6` |
| `topology.py` | 905 | 25,884 | `5375e91c95d49885ac4573f17b009c32b38fda8b755020f12f501beddc865d0b` |
| `models.py` | 1,095 | 36,597 | `75a464ac6d1986a70b9baeed249f00241797d61b31340368b93cc9fc00d7bbed` |
| `formulas.py` | 921 | 26,037 | `d5435511abec6d734d28828669ecb6d3c37cb1c8cc52886758bd982b11bb9a9e` |
| `economics.py` | 536 | 19,435 | `0c0faf9af1e2bc4d82623b60fb83fe29608efa267ecfc955b67a67b320f973cb` |
| `media.py` | 474 | 16,539 | `7ccdc15fb11f513c71e3732d2420fb35c498f2ab8000b623d3a131a68fbe6ac5` |
| `precursors.py` | 455 | 17,219 | `7a5f4ffbd5b7d6f7488137cfa1511ff26ec95b9d6be75aa475ad4de1e00fd134` |
| `doctrine.py` | 532 | 17,515 | `04d250595b6c7d0ab8373eb17998e69f76f55d08701c12cdf38d64148e031fdc` |
| `sentinels.py` | 715 | 24,094 | `23899a9da0121709e37e69ed19bc7083d6127c1b5e8073449ccd8ddf71f737c2` |
| `forecaster.py` | 583 | 20,911 | `2bea7ad4366668422bac3fa1707be1744331588b86a85c0b8402f554b9d4b813` |

Sibling: `modules/__init__.py`, 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty-file hash).

**Symbols present in `combat.py`:** `get_terrain_modifiers()`, `class CombatResolver` → `__init__(rng)`, `resolve_battle()`, `apply_fleet_losses()`, `calc_retreat_probability()`, `generate_battle_events()`, `_aggregate_fleet_strength()`, `_calc_tactical_skill()`, `_calc_ai_superiority()`, `_calc_avg_supply()`, `_calc_avg_morale()`; `__all__ = ["CombatResolver", ...]`.

**Symbols present in `topology.py`:** `class TopologyManager` → `get_neighbors`, `get_path` (BFS), `get_distance`, `get_travel_time`, `get_chokepoints`, `get_faction_territory`, `get_border_nodes`, `get_contested_lanes`, `can_reach`, `get_strategic_value`, `update_node_control`, `update_lane_contest`, `calc_supply_route_security`; plus module-level `build_canonical_topology() -> GalaxyTopology`.

**`models.py` holds 40 classes**, including `FleetState`, `CombatState`, `BattlefieldCondition`, `GalaxyTopology`, `TopologyNode`, `HyperlaneEdge`, `EventType` (33 members), `GUMASState` (line 982).

---

### CANDIDATE 2 — Category **A. VERIFIED ORIGINAL SOURCE** (engine / scenarios / package init)

- **Path:** `~/dev/Aurora_ORIONCORE_Directory_Main/projects/GUMAS_SIM_2.0/06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/02_FORMAT_DUPLICATES/GUMAS_Staging/STAGING_CONTEXT_BUNDLE__v1/26_engine_2.0/modules/gumas/`
- **Why separate:** the Feb-15 "professional reorganization" of `GUMAS_SIM_2.0` split one package across two destinations — subsystem modules to `02_DEVELOPMENT/`, engine/scenarios/`__init__` to `06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/`. **This split is the direct mechanical cause of the perceived loss.**
- **Modification date:** 2026-02-07
- **Provenance confidence:** **HIGH**

| File | LOC | Bytes | SHA-256 |
|---|---|---|---|
| `engine.py` | 1,620 | 64,942 | `5a0517646285fcfc1dd54c229361c69110d13a468e3ac6aa2561ac0f14258598` |
| `scenarios.py` | 1,837 | 59,277 | `305053324231d9d87650319bbbdbf3899bec7aae0aedfeb6e716b194e0d78648` |
| `__init__.py` | 34 | 1,412 | `81a3a120873df3e7507b6c76210e42746cf00697d3f985b379f7136695a60b38` |

`__init__.py` is the package manifest and is itself decisive provenance evidence:

```
GUMAS L2 Multi-Agent Galactic Simulation Package v2.0
Anchor: GUMAS-PACKAGE-V2   Seed: EOS_SEED_ORION   Ethics: Picard_Delta_3   DLP: L2_ENGINE_CORE
Subsystems: engine.py, models.py, formulas.py, scenarios.py, topology.py, combat.py,
economics.py, media.py, precursors.py, doctrine.py, sentinels.py, forecaster.py
```

`engine.py` declares `class GUMASEngine` (line 78), instantiates `CombatResolver(self._rng)` (line 111) and `TopologyManager(state.topology)` (line 178), and dispatches `EventType.FLEET_MOVEMENT → _handle_fleet_movement` / `EventType.FLEET_BATTLE → _handle_fleet_battle` (lines 137–138).

**15-phase tick lifecycle** (`engine.py:203–218`), tactical phases in bold:

1 event queue · 2 leader hooks · 3 conflicts · 4 treaties · 5 peacetime recovery · 6 diplomacy · 7 coalitions · **8 `_fleet_movement_tick`** · **9 `_combat_resolution_tick`** · 10 economics · 11 media · 12 precursors · 13 sentinels · 14 doctrine · 15a culture · 15b emergent events

---

### CANDIDATE 3 — Category **A** (archive witness, intact single-tree copy)

- **Path:** `~/dev/Aurora_ORIONCORE_Directory_Main/archives/sim_archives/GUMAS_SIM_2.0.zip`
- **Archive SHA-256:** `1f9dae31d916e8d3815ca465177007f5359544bf9ade6e23a5bd8a123ff7ed23` (13,980,784 bytes, 2026-02-15 14:53)
- **Significance:** preserves all 13 modules **in one undivided directory** at `GUMAS_SIM_2.0/GUMAS_Staging/STAGING_CONTEXT_BUNDLE__v1/26_engine_2.0/modules/gumas/` — the pre-reorganization layout. This is the best single artifact for restoring the package as originally authored.
- **CRC32 (all 13):** `combat 1d3d59a8` · `topology bf7cadb8` · `models 18f8298b` · `formulas 8df2cfbc` · `engine f86ce79d` · `scenarios 2cea5c62` · `economics f3e3307e` · `media a5e10ef6` · `precursors 425eed2c` · `doctrine a8d7aeac` · `sentinels 4fd12010` · `forecaster fd061199` · `__init__ d236796e`
- **Provenance confidence:** **HIGH**

### CANDIDATE 4 — Category **A** (archive witness, post-reorg layout)

- **Path:** `~/dev/Aurora_ORIONCORE_Directory_Main/archives/sim_archives/GUMAS_SIM_2.0 2.zip`
- **Archive SHA-256:** `606314440661ed9ddd17d0dc1b794595e9c2bdaccd12c4bbe61899a8a4d0166f` (14,279,553 bytes, 2026-02-16 00:24)
- **Significance:** contains the same 13 files at the **split** paths, with **byte-identical CRC32s to Candidate 3**. Two independent archives agreeing on every checksum, plus matching on-disk SHA-256s, establishes an unbroken chain from 2026-02-07 authoring → 2026-02-15 snapshot → 2026-02-15 reorganization → 2026-02-16 snapshot → present disk state.
- **Provenance confidence:** **HIGH**

### CANDIDATE 5 — Category **C. PARTIAL SOURCE** (compiled bytecode, archive-resident only)

- Inside both Candidate 3 and Candidate 4:
  - `.../modules/gumas/__pycache__/combat.cpython-310.pyc` — 9,442 bytes, CRC32 `b8e3d494`, 2026-02-07 22:43
  - `.../modules/gumas/__pycache__/topology.cpython-310.pyc` — 13,627 bytes, CRC32 `d2d52879`, 2026-02-07 22:41
- **Significance:** proves the tactical modules were **actually imported and executed under CPython 3.10** on 2026-02-07, minutes after authoring. Corroborating evidence only — full source already recovered, so no decompilation is required. **Preserved in place; not extracted, not executed.**
- **Provenance confidence:** **HIGH** (as execution evidence)

### CANDIDATES 6–10 — Category **D. DOCUMENTATION-ONLY EVIDENCE**

| Document | SHA-256 | Lines | Python fences | Note |
|---|---|---|---|---|
| `GUMAS_SIM_2.5/PROJECT_KNOWLEDGE/PK_02__GUMAS_ENGINE_ARCHITECTURE_v2.0.md` | `e6cc58bdf3ba3d144669b3306cc84631335675469b114b4df00f636b85010cb2` | 152 | 1 | Module map with per-file LOC — the authoritative target spec (§3) |
| `reports/analysis/non_can_reports/GUMAS_DEEP_PARSE_REPORT_v1.md` | `dfe9b33c8ab87e3b956299042e3ca594eac89e2f8b038a0a91f5061f29ea4898` | 804 | 1 | Call graph + state transitions; also present as Git blob `db861f87ede49083f0e82e7340597fe3f1a968db` |
| `reports/analysis/non_can_reports/GUMAS_FORGE_MODE_REPORT_v1.md` | `de08aacf615c7be95afaeb09509f3d56b2a4979af63b361d24fa9583078ebb16` | 1,516 | 25 | Refactoring blueprint; Git blob `6347fe5c0080b92183662d5e3bc8ab367579f1ba` |
| `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/COMPREHENSIVE_ENGINE_AUDIT.md` | `bdab99586b4e11de6e9b70833a263a22e6791acf73f8fc5a38fe058c1b36d427` | 530 | 5 | |
| `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/GUMAS_ENGINE_ARCHITECTURE_SUMMARY.md` | `9f562647c091948b38b245f7b07d9b31690756b9f14d227dc3725d552126265b` | 364 | 1 | |

**None qualifies as recovered executable source.** The 25 fenced Python blocks in the FORGE MODE report are *proposed* refactorings (`self._resolver = CombatResolver()`), not the implementation. Verified by direct test: **zero** of these documents contain `class CombatResolver` or `def get_terrain_modifiers`.

### CANDIDATE 11 — Category **E. LATER REIMPLEMENTATION** (do not mistake for recovered source)

- **`GUMAS_SIM_2.5.zip`** — `~/dev/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/GUMAS_SIM_2.5.zip`
- **SHA-256:** `6d91d36104b2da89d66e37f6b9b97691470762d4793763784988fb8db84db8c5` — ✅ **exact match to the stated baseline hash. Archive integrity confirmed.**
- Contents: 11 entries, 187,691 bytes — `engine.py` 62,909 · `models.py` 12,450 · `formulas.py` 12,106 · `scenarios.py` 19,145 + 6 documents, all dated 2026-02-16.
- **Decisive test:** `grep -c 'combat|fleet|Combat|Fleet'` across the on-disk 2.5 core (`SIM_ENGINE_OUTPUTS/{engine,models,formulas,scenarios,engine_base,crisis_escalation,hourly_retrospective}.py`) returns **0** on every file (`engine_advanced.py`: 2 incidental). The 2.5 core is a **narrower, separate lineage that never contained a tactical layer** — it is not a degraded copy of v2.0.
- Size comparison confirms the v2.0 package is the larger implementation the architecture material describes: v2.0 `models.py` 36,597 B vs 2.5 `models.py` 12,450 B; v2.0 `formulas.py` 26,037 B vs 2.5 `formulas.py` 12,106 B.

### CANDIDATE 12 — Category **F. UNRELATED** (L1 Orion fleet infrastructure — explicitly excluded)

Repository `aurora-cloudbank-symbolic` and its ~8 archive copies contain `src/entities/fleet/`, `simulation/fleet/ORS-0*.json`, `modules/flight_control/fleet_bridge_client.js`, `src/integrations/fleet_bridge.py`, `modules/quantum_forge/constellation_topology_mapper.py`. Also `CanonRec` `canon/L2/fleet/*`, `canon/L2/marshals_sentinels/Ship-to-Ship_Combat_Dynamics.csv`. **These are L1 embodiment / canon-registry artifacts with no relationship to the L2 GUMAS tactical engine. Excluded.** A separate `modules/gumas/` exists inside cloudbank worktrees but contains only `naming.py` and `api/routes.py` — an unrelated namespace.

### Lineage context (not recovery targets)

- `26_Engine_1.2/engine.py` — 1,329 LOC, SHA-256 prefix `e1531aa243b9c41a` — pre-tactical
- `26_engine_1.4/engine.py` — 2,417 LOC, 99,134 B, SHA-256 prefix `d0be3ae2429fec98` — **0 hits** for `CombatResolver|FLEET_BATTLE|FleetState`; the tactical layer did not exist before v2.0

---

## 3. RECOVERED ARCHITECTURE COMPARISON

`PK_02` (validated 2026-02-16) documents "**14 modules, ~9,833 LOC**". Recovered totals: 13 modules + empty `modules/__init__.py` = 14 files, **10,081 LOC**.

| Module | PK_02 documented LOC | Recovered LOC | Verdict |
|---|---|---|---|
| **`combat.py`** | **374** | **374** | ✅ **exact** |
| **`topology.py`** | **905** | **905** | ✅ **exact** |
| `formulas.py` | 921 | 921 | ✅ exact |
| `economics.py` | 536 | 536 | ✅ exact |
| `media.py` | 474 | 474 | ✅ exact |
| `precursors.py` | 455 | 455 | ✅ exact |
| `doctrine.py` | 532 | 532 | ✅ exact |
| `sentinels.py` | 715 | 715 | ✅ exact |
| `forecaster.py` | 583 | 583 | ✅ exact |
| `__init__.py` | 34 | 34 | ✅ exact |
| `models.py` | 991 | 1,095 | ⚠️ +104 |
| `engine.py` | 1,905 | 1,620 | ⚠️ −285 |
| `scenarios.py` | 1,408 | 1,837 | ⚠️ +429 |

**Ten of thirteen match the documented LOC exactly**, including both primary recovery targets. This is conclusive identification: the recovered files *are* the documented modules, not a lookalike.

The three deltas are confined to the **core trio** and are consistent with a documented revision boundary: the recovered core trio carries 2026-02-07 mtimes, while PK_02 was validated 2026-02-16 ("50-turn simulation: 0 errors | 100 events | 286 state changes"). The recovered core is therefore the **authoring-date revision**, not the later validated revision. **The tactical layer itself is unaffected** — all eight tactical/subsystem modules are byte-stable across the entire window.

### Integration defect found in the recovered code (reported, not repaired)

`engine.py:1388` (inside `_handle_fleet_battle`) calls:

```
outcome = self._combat_resolver.resolve_combat(fid_a, fleets_at_location[fid_a], fid_b, fleets_at_location[fid_b], location)
```

but `combat.py` defines **only** `resolve_battle()` — there is no `resolve_combat` method anywhere in the package. Phase 9 (`_combat_resolution_tick`, `engine.py:763`) correctly calls `resolve_battle(...)` and works; the **`FLEET_BATTLE` event-handler path would raise `AttributeError`**.

Two readings, and the evidence favors the second:

1. A later `combat.py` revision added a `resolve_combat` wrapper and is missing. *Against:* PK_02 pins `combat.py` at 374 LOC — exactly the recovered file.
2. The defect is original. `GUMAS_DEEP_PARSE_REPORT_v1.md` (2026-02-12) lists **both** `CombatResolver.resolve_battle(...)` and `CombatResolver.resolve_combat(...)` in its call graph — consistent with a tool that traced call sites in `engine.py` without verifying the definitions existed. **This is the more probable reading: a latent, never-exercised bug in the historical implementation.**

Per the operating rule, **no repair was made.** This is flagged for the owner-level decision.

---

## 4. MISSING PIECES

| Item | Status |
|---|---|
| `combat.py` | ✅ recovered |
| `topology.py` | ✅ recovered |
| `CombatResolver` / `FleetState` / `CombatState` | ✅ recovered |
| `FLEET_MOVEMENT` / `FLEET_BATTLE` | ✅ recovered |
| `calc_combat_outcome` | ✅ recovered |
| Terrain/topology system | ✅ recovered |
| Expanded tactical lifecycle | ✅ recovered |
| **`engine.py` @ 1,905 LOC** (PK_02 2026-02-16 validated revision) | ❌ **not found** — only the 1,620-LOC 2026-02-07 revision survives |
| **`models.py` @ 991 LOC** (PK_02 revision) | ❌ **not found** — only 1,095 LOC survives |
| **`scenarios.py` @ 1,408 LOC** (PK_02 revision) | ❌ **not found** — only 1,837 LOC survives |
| `CombatResolver.resolve_combat()` | ❌ **never located in any artifact** — see §3 defect |
| Test suite for the tactical layer | ❌ no `test_combat` / `test_topology` found on any surface |
| Git history for the tactical layer | ❌ **does not exist** — path was `.gitignore`-excluded, never committed |

---

## 5. SURFACES SEARCHED (negative-result standard, §13)

| # | Surface | Method | Result |
|---|---|---|---|
| 1 | Active source trees | `find` + `grep -rl` across all granted roots | ✅ **HIT** — Candidates 1 & 2 |
| 2 | All Git refs | 6 repos; 293 refs in Aurora root incl. `refs/codex/snapshots/*`, remotes, tags | No tactical source |
| 3 | Reflogs / unreachable objects | `git fsck --unreachable` (4,415 in Aurora root, 28 CanonRec, 0 DuelSim); `cat-file --batch-all-objects` full-corpus scan | 2 blobs, both **Category D** docs |
| 4 | Stashes / worktrees | `stash list` (all empty); `worktree list` (21 `.codex/worktrees/*`, 12 `/private/tmp` prunable) | No `combat.py` / `topology.py` |
| 5 | Historical local GUMAS dirs | `26_Engine_1.2`, `26_engine_1.4`, `26_engine_2.0`, both `STAGING_CONTEXT_BUNDLE__v1` copies | ✅ HIT in `26_engine_2.0` |
| 6 | iCloud / CloudDocs | `~/Library/Mobile Documents/com~apple~CloudDocs` full tree; `Aurora_ORIONCORE_Directory_Main` there holds only `reports/`, `archives/session_archives/Au_Archive_527`, `projects/Auora2.5_DEV` | No tactical source |
| 7 | Archives / backups | **654 archives enumerated and opened** (`.zip/.tar/.tar.gz/.tgz/.7z/.rar`) — 586 dev, 63 CloudDocs, 5 Downloads | ✅ HIT in exactly 2 (Candidates 3 & 4) |
| 8 | Editor / IDE history | `~/.vscode` (argv, cli, extensions), `~/.codex` incl. `worktrees/` (493 MB), `plugins/`, `cache/` | No tactical source |
| 9 | CI / build artifacts | `__pycache__` sweep across all mounts | Only the 2 archive-resident `.pyc` (Candidate 5) |
| 10 | Documentation-embedded code | Every `.md` containing target symbols tested for `class CombatResolver` / `def get_terrain_modifiers` | 0 — all Category D |
| 11 | Old Aurora/GUMAS bundles | `archives/{sim,session,structured,bundles}_archives`, `archives/unzipped`, `Downloads`, `Desktop` | ✅ HIT in `sim_archives` only |
| 12 | AI-session exports | `~/.codex/sessions` (854 MB) + `archived_sessions` (142 MB), full-text scan | 7 rollouts mention `CombatResolver`; **0** contain `class CombatResolver`, `def resolve_battle`, or `get_terrain_modifiers` — discussion only |

**Not searched — access unavailable:** `~/Documents` (folder grant refused by the device as non-grantable), `~/.Trash` (same), `~/.cache`, `~/.local`. Remote GitHub surfaces for `AUo959/aurora-cloudbank-symbolic` and `AUo959/CanonRec` were examined **only via their local clones**, which include full `origin/*` remote-tracking refs and 293 local refs; no network-side PR-branch enumeration was performed (the device shell has no network egress). Given the `.gitignore` exclusion, remote enumeration is very unlikely to add anything — but it remains the one un-swept surface if you want completeness.

---

## 6. PRESERVATION ACTION — COMPLETED

A byte-for-byte recovery package was assembled with `cp -p` (mtimes preserved) and hash-verified against the originals:

```
~/dev/Aurora_ORIONCORE_Directory_Main/recovery/GUMAS_V2_TACTICAL_RECOVERY__2026-08-12/
├── MANIFEST_SHA256.txt
├── MANIFEST_LOC.txt
└── modules/
    ├── __init__.py
    └── gumas/   (13 files, 10,081 LOC — package reunified in original layout)
```

All 14 SHA-256 values in `MANIFEST_SHA256.txt` match the source files exactly. `chmod -R a-w` did not stick through the device mount — **run this locally to finish the read-only lock:**

```bash
chmod -R a-w ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/GUMAS_V2_TACTICAL_RECOVERY__2026-08-12
```

### Also copy to cold storage (untouched, hashes recorded above)

| Artifact | Why |
|---|---|
| `archives/sim_archives/GUMAS_SIM_2.0.zip` | Only artifact holding all 13 modules in the **original undivided layout**, plus both `.pyc` |
| `archives/sim_archives/GUMAS_SIM_2.0 2.zip` | Independent CRC-matching witness; establishes the reorganization event |
| `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/GUMAS_SIM_2.5.zip` | Verified baseline (hash confirmed) — keep for lineage comparison |
| `GUMAS_SIM_2.5/PROJECT_KNOWLEDGE/PK_02__GUMAS_ENGINE_ARCHITECTURE_v2.0.md` | The LOC table that made identification conclusive |
| `reports/analysis/non_can_reports/GUMAS_{DEEP_PARSE,FORGE_MODE}_REPORT_v1.md` | Call graph + refactor blueprint; also live as Git blobs |

**Do not** `git add` the recovery directory without first amending `.gitignore:107` (`/projects/*`) — the exclusion that caused this loss is still active and will silently swallow any restoration placed under `projects/`.

---

## 7. RECOMMENDED NEXT ACTIONS

1. **Lock the package** — run the `chmod -R a-w` above; mirror both `sim_archives` ZIPs off-device.
2. **Amend `.gitignore`** — the tactical tree remains untracked and one `rm -rf` from real loss. Recommend committing the recovery package under a non-excluded path (e.g. `recovery/`), not under `projects/`.
3. **Owner decision — out of scope for this pass:** whether to (a) adopt the recovered v2.0 package as canonical L2 tactical authority, (b) hunt the 2026-02-16 validated core trio, or (c) resolve the `resolve_combat` defect. Per §15, no reconstruction was performed.
4. **Optional completeness sweep:** remote branch/PR enumeration on `AUo959/aurora-cloudbank-symbolic` and `AUo959/CanonRec` from a network-enabled shell, and a grant for `~/Documents` / `~/.Trash` if you want those two surfaces formally cleared.

---

*Report generated 2026-08-12. No candidate file was modified, reformatted, renamed, merged, or regenerated. All hashes computed on unmodified bytes prior to any copy operation.*
