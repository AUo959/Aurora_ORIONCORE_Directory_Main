# ORION Project Space — FRONT DOOR (Navigation Index)
Timestamp: 2026-02-14

Purpose: Fast navigation for the active shippable build. This file is navigational only.

## Current Shippable Bundle (SSOT (Single Source of Truth))
- ZIP (Compressed Archive): ORION_CORE__WorkshopAndForgeModule__v1.2.3__2026-02-14__STRUCTURED_ARCHIVE.zip
- Primary entrypoint inside ZIP: 00_README_INDEX.md
- Integrity: use bundle.manifest.json inside the ZIP for SHA-256 (Secure Hash Algorithm 256-bit)

## Hard invariants (do not bypass)
- If `ORION.ENF.REQUIRED_GATES.0001` + `ORION.ENF.HOOKMAP.0001` are present, they MUST be enforced before output (missing/mismatch = HARD FAIL)
- Executable commands end with `//.`

## Enforcement (pluggable external files — no unzip/rezip)
Place these two JSON (JavaScript Object Notation) files **next to this NAV** (project root):
- `ORION.ENF.REQUIRED_GATES.0001__v0.1.2__2026-02-14.json`
- `ORION.ENF.HOOKMAP.0001__v0.1.2__2026-02-14.json`

Runtime rule (Front Door / loader):
1) If both files are present, load them **before** running Workshop/Forge.
2) Validate the SSOT (Single Source of Truth) ZIP by computing SHA-256 (Secure Hash Algorithm 256-bit) **directly from ZIP members** listed in `REQUIRED_GATES` (stream the member bytes; **do not unzip**).
3) If any required gate member is missing or hash mismatched → **HARD FAIL** (no output promotion, no shipping).
4) Install mandatory hooks from `HOOKMAP` (run-class resolution, CTL (Cadence & Tone Linter) post-draft gate, Evidence Gate (EG) post-draft gate, pre-ship packaging gate).

## Quick Routing Table (open these first)
- “How do I run the Workshop?” → library/docs/ORION_CORE__WORKSHOP_GUIDE__v1.0.0__2026-02-12.md
- “Workshop protocol (rules + cadence)” → library/L3_governance/protocols/ORION.L3.CORE.WORKSHOP.0001__v1.0.0__2026-02-12.md
- “Forge protocol (ingest/patch/release contract)” → library/L3_governance/protocols/ORION.L3.CORE.FORGE.0001__v1.0.2__2026-02-14.md
- “Persistent deterministic build defaults” → library/L3_governance/protocols/ORION.L3.CORE.PERSISTENT_CONTEXT.0001__v1.0.1__2026-02-14.md
- “Run gates (phase declaration + release linter + run-class resolver)” →
  - library/L3_governance/protocols/ORION.L3.WORKSHOPGATES.0001__v1.0.1__2026-02-13.md
- “Cadence & Tone Linter (CTL (Cadence & Tone Linter))” →
  - library/L3_governance/modules/ORION.L3.NARRSTYLE.CTL.0001__v0.2.2__2026-02-14.md
  - library/L3_governance/rules/ORION.L3.NARRSTYLE.CTL.0001__v0.2.2__2026-02-14.rules.json
- “Enforcement policy (internal mirror; optional)” →
  - library/L3_governance/enforcement/ORION.ENF.POLICY.0001__v0.1.0__2026-02-14.json
- “Deterministic run receipts (templates)” →
  - library/L3_governance/templates/RUN_LOCK__TEMPLATE__v1.0.0__2026-02-12.json
  - library/L3_governance/templates/BUILD_RECEIPT__TEMPLATE__v1.0.0__2026-02-12.json
- “Packaging + audit spine tooling (safe skeleton)” → library/tools/orion_core_forge/README.md

## Notes
- This bundle also contains an internal Front Door reference doc:
  - library/L3_governance/reference/ORION.GOV.PROJECT.FRONTDOOR.0001__v1.2.2__2026-02-14.md

## Search Hooks (use these keywords)
ORION CORE WORKSHOP; ORION CORE FORGE; PERSISTENT_CONTEXT; WORKSHOPGATES; RUN_CLASS; RELEASE_LINTER;
CTL; NARRSTYLE.CTL; RUN_LOCK; BUILD_RECEIPT; bundle.manifest.json; STAGING_MANIFEST; CONFLICT_MATRIX; DRIFT_LOG; PROMOTION_QUEUE

## One-line canon rule
Newest shippable ZIP wins; SSOT changes require an ADR-lite (Architecture Decision Record—lightweight) note.

Built for consistency, clarity, and care.
