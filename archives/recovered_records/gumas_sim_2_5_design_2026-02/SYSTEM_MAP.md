# GUMAS_SIM_2.5 System Map

_Last updated: 2026-03-01 (local survey)_

## What This Repository Is

`GUMAS_SIM_2.5` is a mixed simulation + canon/governance workspace. It contains:
- A validated **v2.0 GUMAS engine** and subsystem outputs.
- A **v3.0 FORGE extension** adding new phases and modules.
- **Agent capsule** prototypes and governance artifacts.
- A parallel **DuelSim** track for combat/arena simulation products.
- **Canon reconciliation tooling** (`aurora-canon-reconciler`) and test outputs.
- Many archived handoff bundles (`.zip`) for packaging/versioned drops.

## Quick Start By Intent

If your goal is to understand the core engine:
- Start at `SIM_ENGINE_OUTPUTS/README.md`
- Then read `SIM_ENGINE_OUTPUTS/engine.py`, `models.py`, `formulas.py`, `scenarios.py`

If your goal is to understand v3 expansion work:
- Start at `FORGE__GUMAS_v3.0__2026-02-19/FORGE_MANIFEST.md`
- Then inspect `population.py`, `technology.py`, `negotiation.py`, `intelligence.py`, `rebellion.py`, `engine_v3_patch.py`, `validate_v3.py`

If your goal is canonization/reconciliation:
- Start at `CanonRec/aurora-canon-reconciler/SKILL.md`
- Then use `scripts/validate_entity.py`, `scripts/reconciliation_advisor.py`, `scripts/emit_evidence_receipt.py`

If your goal is capsule architecture:
- Start at `AGENT_CAPSULE_PROTO__v0.1.0__2026-02-16__STRUCTURED 2/00_README_INDEX.md`
- Then inspect `capsule/identity.json`, `capsule/traits.json`, `capsule/runtime.py`, `capsule/manifest.json`

If your goal is DuelSim product context:
- Start at `DuelSim/DualSim_Arena_FullStack_v0.2/README.md`
- Then inspect `DuelSim/DuelSim_v2.0/README.md` and `DuelSim/DuelSim_v2.0/scripts/`

## Top-Level Hubs

| Path | Purpose |
|---|---|
| `PROJECT_KNOWLEDGE/` | Curated knowledge snapshots (`PK_01`..`PK_05`) summarizing architecture/specs. |
| `SIM_ENGINE_OUTPUTS/` | Canonical v2.0 engine modules + architecture and validation docs. |
| `FORGE__GUMAS_v3.0__2026-02-19/` | v3.0 synthesis: phases 16–20, CharForge, validation suite. |
| `AGENT_CAPSULE_PROTO__v0.1.0__2026-02-16__STRUCTURED 2/` | Seven-file capsule prototype + governance/audit artifacts. |
| `DuelSim/` | Historical duel simulation track (v1, v2, full-stack arena variant). |
| `CanonRec/` | Canon reconciliation skill packages, versioned zips, and local test runs. |

## Current Canon/Governance Constants

Across major docs/modules, these appear as stable invariants:
- `EOS_SEED_ORION` (anchor seed / reproducibility)
- `Picard_Delta_3` (ethics protocol / high-impact mutation gate)

These constants recur in engine docs, FORGE manifest, scenario catalogs, capsule metadata, and reconciliation content.

## File-Type Profile (Observed)

Approximate counts from this snapshot:
- `68` markdown files (`.md`)
- `42` JSON files (`.json`)
- `33` Python files (`.py`)
- `54` zip archives (`.zip`)
- Additional generated/compiled artifacts (`.pyc`, `.html`, `.pdf`, `.docx`)

Implication: the workspace is primarily documentation-heavy with multiple executable code islands and a strong packaging trail.

## CanonRec State (Current Session)

Recent work added/updated:
- Installed skill: `~/.codex/skills/aurora-canon-reconciler/`
- Patched validator behavior:
  - auto-detect now recognizes `schema_definition`
  - L3 names now surface `anchor_id` / `schema_name`
- Test outputs:
  - `CanonRec/canonrec_test/out/reconciliation_report_echoes_test.md`
  - `CanonRec/canonrec_test/out/evidence_receipt.json`
  - `CanonRec/canonrec_test/out/validation_run_installed_after_patch.json`

## Recommended Reading Order (30-Min Orientation)

1. `PROJECT_KNOWLEDGE/PK_02__GUMAS_ENGINE_ARCHITECTURE_v2.0.md`
2. `SIM_ENGINE_OUTPUTS/README.md`
3. `PROJECT_KNOWLEDGE/PK_01__GUMAS_ENGINE_FORGE_v3.0.md`
4. `FORGE__GUMAS_v3.0__2026-02-19/FORGE_MANIFEST.md`
5. `CanonRec/aurora-canon-reconciler/SKILL.md`
6. `AGENT_CAPSULE_PROTO__v0.1.0__2026-02-16__STRUCTURED 2/00_README_INDEX.md`

## Notes

- There are many versioned zips and repeated drops. Treat in-folder source directories as primary working copies unless a zip is explicitly requested.
- Several documents include narrative/meta layers alongside technical specs; reconcile naming and canonical identifiers before promotion.

## Contributing / Where to Edit

### Primary edit targets (preferred)

- Core simulation engine changes:
  - `SIM_ENGINE_OUTPUTS/` (v2.0 baseline runtime/docs)
  - `FORGE__GUMAS_v3.0__2026-02-19/` (v3.0 extension modules and validation)
- Canon reconciliation workflow changes:
  - `CanonRec/aurora-canon-reconciler/` (skill source bundle in this workspace)
  - `~/.codex/skills/aurora-canon-reconciler/` (installed runtime copy used by `$aurora-canon-reconciler`)
- Knowledge/index updates:
  - `PROJECT_KNOWLEDGE/` (curated summaries and references)
  - `SYSTEM_MAP.md` (this file) for onboarding/navigation updates

### Avoid editing directly unless explicitly requested

- Archived release artifacts:
  - Root-level `*.zip` bundles
  - Versioned package drops in `CanonRec/*.zip`
- Generated/derived artifacts:
  - `__pycache__/`
  - Prior output snapshots under `CanonRec/canonrec_test/out/`
  - Auto-generated exports unless you are regenerating them intentionally

### Working conventions

- Prefer modifying source directories, then regenerate packaged artifacts if needed.
- When changing skill logic, sync source and installed copies so behavior matches invocation.
- For canonization tasks, keep new entities in `STAGING` by default and require explicit promotion approval.
