# Single Source of Truth (SSOT) Manifest
## GUMAS_SIM_2.0 Archive Authority Map

**Version:** 1.0
**Last Updated:** 2026-02-15
**Status:** Authoritative

---

## 1. Index Authority & Folder Relationship

### Principle
`07_INDICES/` is the **authoritative working copy** for all indices, manifests, and discovery artifacts.

`07_INDICES.zip` is a **derived export snapshot** for external consumers and distribution.

### Usage Rules

| Role | Authority | When to Use | Permissions |
|------|-----------|------------|------------|
| **Internal tools** | `07_INDICES/` folder | Always | Read/Write |
| **Verification systems** | `07_INDICES/` folder | Always | Read/Write |
| **External consumers** | `07_INDICES.zip` snapshot | Distribution only | Read-only |
| **Staging pipeline** | `07_INDICES/` folder → export to ZIP | Pre-promotion | Derived |

### Single Source of Truth Decisions

**Q: Should I read from the folder or the ZIP?**
**A:** Read from `07_INDICES/` folder. It is always current.

**Q: Can I modify files in the ZIP?**
**A:** No. The ZIP is read-only, auto-generated from the folder.

**Q: When is the ZIP updated?**
**A:** Before each promotion pass. Timestamp in ZIP metadata indicates generation date.

**Q: If ZIP and folder differ, which is correct?**
**A:** The folder is correct. The ZIP is out of date and should be regenerated.

---

## 2. Content Authority Map by Domain

### Governance & Operations (L3 governance, L1 invariants)
**Authoritative Location:** `01_OPERATIONS/ORION_Operational_Library_v2_0/LATEST/`
**Secondary References:** `02_DEVELOPMENT/Workshop_Dev/` (work-in-progress)
**Promotion Target:** Aurora / ORION L1 invariants
**Naming Convention:** `GOVERNANCE__[Function]__v[X.Y]__[YYYY-MM-DD].ext`

**Key Files:**
- ORION operational blueprints
- Governance spine documents
- Ethics protocol specifications
- Control invariants

---

### Engine Runtime & Domain Modules (L2 systems)
**Authoritative Location:** `02_DEVELOPMENT/Engine/Core_Engine_v1.2/`
**Secondary References:** `02_DEVELOPMENT/Engine/Staging_Branches/26_engine_2.0/modules/gumas/`
**Promotion Target:** GUMAS L2 system modules
**Naming Convention:** `ENGINE__[Module]__v[X.Y]__[YYYY-MM-DD].ext`

**Key Files:**
- engine.py (core runtime)
- scenarios.py (scenario definitions)
- Staging branch modules
- Integration connectors

**SSOT Note:** Both locations are authoritative for their versions:
- `v1.2/` = current production-eligible version
- `v2.0/` = next-generation candidate (pre-release)

---

### Enforcement Scaffolding & Control Vectors (L3 controls)
**Authoritative Location:** `01_OPERATIONS/ORION_Enforcement_Framework/` (ops framework)
**Actual Payloads:** `02_DEVELOPMENT/Workshop_Dev/ORION_Workshop_Forge/` (implementation)
**Promotion Target:** GUMAS L3 enforcement gates
**Naming Convention:** `ENFORCEMENT__[GateName]__v[X.Y]__[YYYY-MM-DD].json`

**Key Artifacts:**
- Gate maps (enforcement decision trees)
- Required gate lists (rule sets)
- Hook maps (enforcement injection points)
- Sidecar JSON configurations

**SSOT Note:** Framework lives in ops; implementation lives in dev (intentional separation). Cross-links maintained in indices.

**Enforcement Payload Cross-Links:**
| Artifact | Location | Version | Purpose |
|----------|----------|---------|---------|
| Hook Map | `02_DEVELOPMENT/Workshop_Dev/ORION_Workshop_Forge/ORION.ENF.HOOKMAP.0001__v0.1.2__2026-02-14.json` | v0.1.2 | Enforcement injection point mappings |
| Required Gates | `02_DEVELOPMENT/Workshop_Dev/ORION_Workshop_Forge/ORION.ENF.REQUIRED_GATES.0001__v0.1.2__2026-02-14.json` | v0.1.2 | Mandatory enforcement gate definitions |

**Implementation Note:** These files are the current working implementations. Ops framework slot (`01_OPERATIONS/ORION_Enforcement_Framework/`) serves as governance/policy definition point. Actual enforcement artifacts are developed in `02_DEVELOPMENT/Workshop_Dev/ORION_Workshop_Forge/` and referenced here.

---

### Build & Packaging Tooling (L3 tooling)
**Authoritative Location:** `05_BUILD_TOOLS/ZipWiz_Packaging/`
**Promotion Target:** GUMAS build pipeline
**Naming Convention:** `BUILD__[Tool]__v[X.Y]__[YYYY-MM-DD].ext`

**Key Files:**
- Packaging orchestrators
- Compression utilities
- Manifest generators
- Distribution helpers

---

### Ingestable Datasets (L2 data contracts)
**Authoritative Location:** `03_SIMULATION/Entity_Profiles/` and `03_SIMULATION/Mission_Logs/`
**Promotion Target:** GUMAS data lake
**Naming Convention:** `DATA__[DatasetType]__v[X.Y]__[YYYY-MM-DD].ext`

**Key Files:**
- Entity profiles (agent/entity definitions)
- Mission logs (execution traces)
- Simulation location data
- Scenario seed definitions

---

## 3. Naming Conventions (Standard Deterministic Pattern)

### File Naming Format
```
DOMAIN__Subject__vX.Y__YYYY-MM-DD.ext
```

**Components:**
- **DOMAIN** — Governance, Engine, Enforcement, Build, Data, Integration (uppercase)
- **Subject** — Specific artifact name (CamelCase or SNAKE_CASE)
- **vX.Y** — Semantic version (major.minor)
- **YYYY-MM-DD** — Creation or last-modified date (ISO 8601)
- **ext** — File extension (.py, .json, .md, .zip, etc.)

### Examples (Compliant)
- `ENGINE__CoreRuntime__v1.2__2026-02-15.py`
- `ENFORCEMENT__GateMap_AuthZ__v3.1__2026-02-14.json`
- `GOVERNANCE__OperationalBlueprint__v2.0__2026-02-10.md`
- `DATA__EntityProfiles__v1.5__2026-02-01.json`
- `BUILD__ZipWizPackager__v1.0__2026-02-15.py`

### Examples (Non-Compliant → To Be Renamed)
- `Integration_Latest_v1.3.pdf` → `INTEGRATION__LatestBinding__v1.3__2026-02-15.pdf`
- `Sim_Locations_Data.md` → `DATA__SimulationLocations__v1.0__2026-02-15.md`

---

## 4. Report and Validation Placement Policy

### Rule
All generated verification, validation, and diagnostic reports must be stored under `07_INDICES/Validation/`, not at the archive root.

### Rationale
- Keeps root clean and focused on library content
- Consolidates all audit/validation artifacts in one discoverable location
- Distinguishes content (library) from metadata (validation)

### Current Reports (To Be Moved)
- `PROFESSIONAL_REORGANIZATION_COMPLETE.md` → `07_INDICES/Validation/PROFESSIONAL_REORGANIZATION_COMPLETE.md`
- `FINAL_VERIFICATION_REPORT.md` → `07_INDICES/Validation/FINAL_VERIFICATION_REPORT.md`
- `Archive_Process_Documentation.md` → `07_INDICES/Validation/Archive_Process_Documentation.md`

### Future Reports
All future verification reports go directly to `07_INDICES/Validation/` with timestamp:
- Format: `VALIDATION__[Type]__[YYYY-MM-DD_HHMM].md`
- Example: `VALIDATION__IntegrityCheck__2026-02-16_1430.md`

---

## 5. Archive Preservation & Provenance (06_ARCHIVES)

### Principle
`06_ARCHIVES/` is a **read-only provenance vault**. Redundant and older-version files are preserved there for:
- Rollback capability
- Audit trail maintenance
- Historical traceability
- Future deduplication analysis

### Treatment
- **Do Not Delete** files from `06_ARCHIVES/`
- **Optional Future Operation:** SHA-256 hash-based deduplication (requires explicit approval)
- **Access Pattern:** Reference-only; not part of active development

---

## 6. Drift Prevention Checklist

Use this checklist before promoting bundles or releasing new versions:

- [ ] All files follow deterministic naming convention (`DOMAIN__Subject__vX.Y__YYYY-MM-DD.ext`)
- [ ] Authoritative locations match domain authority map (Section 2)
- [ ] All verification reports are in `07_INDICES/Validation/`
- [ ] Cross-links updated if payloads moved between locations
- [ ] Empty stub directories have README markers (if intentional)
- [ ] macOS artifacts (`__MACOSX/`, `.DS_Store`) stripped before packaging
- [ ] Index folder (`07_INDICES/`) is SSOT; ZIP is derived export
- [ ] No prompt-derived or non-deterministic filenames in promotion bundle
- [ ] Archive size and file count documented in `07_INDICES/ARCHIVE_INVENTORY.md`

---

## 7. Questions & Resolution Log

| Question | Answer | Authority | Date |
|----------|--------|-----------|------|
| SSOT for indices? | `07_INDICES/` folder is authoritative; ZIP is derived | This manifest | 2026-02-15 |
| Generated reports placement? | `07_INDICES/Validation/` — keeps root clean | Section 4 | 2026-02-15 |
| Naming conventions? | `DOMAIN__Subject__vX.Y__YYYY-MM-DD.ext` | Section 3 | 2026-02-15 |
| Empty stub directories? | README markers added; awaiting content or confirmation | Phase 1 action | 2026-02-15 |
| Enforcement payload location? | Intentional split: ops framework in `01_OPERATIONS/`, implementation in `02_DEVELOPMENT/`, cross-linked | Section 2 | 2026-02-15 |
| Treatment of `06_ARCHIVES/`? | Read-only provenance; do not touch. Optional SHA-256 dedup on request. | Section 5 | 2026-02-15 |

---

**Built for consistency, clarity, and automated tooling compatibility.**

---

Footer: SSOT Manifest v1.0 | Archive epoch: 2026-02-15 | Seed: EOS_SEED_ORION
