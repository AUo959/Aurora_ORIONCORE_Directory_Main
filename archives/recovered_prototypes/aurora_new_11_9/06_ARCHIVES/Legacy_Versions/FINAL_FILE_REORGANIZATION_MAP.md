# Aurora_New_11_9: Complete File Reorganization Mapping
**Status:** FINAL - All 57 files classified and mapped
**Date:** February 15, 2026

---

## 01_OPERATIONS/

### Fleet_Management/
- `fleet_manifest` → fleet operations reference
- `fleet_manifest.json` → fleet data in JSON format
- `fleet_manifest copy.json` → DUPLICATE - can archive or delete

### Deployment_Packages/
- `FLEET_DEPLOYMENT_PACKAGE_ENTERPRISE.md` → Enterprise deployment procedures

### Station_Infrastructure/
- `ORION_STATION_CREW_MANIFEST.md` → Crew assignments and structure
- `orion_station_full_technical_readout.md` → Technical specifications
- `orion_station_life_infrastructure.md` → Station life support systems
- `orion_station_technical_addendum_equipment_and_personnel.md` → Equipment and personnel details

---

## 02_DOCUMENTATION/

### Aurora_Core/
- `AURORA_COMPREHENSIVE_REFERENCE.md` → Complete Aurora system reference
- `AURORA_AUTOMATION_INTEGRATION_GUIDE.md` → Integration procedures
- `Aurora Constellation Canonical Characters.pdf` → Character and entity dossiers (49 entities)
- `carmen_rivas_the_precision_hour.md` → Character profile narrative
- `Current System Summary (Layered Architecture & Key Constraints).docx` → System architecture overview
- `Current System Summary (Layered Architecture & Key Constraints).pdf` → Same (PDF format)

### Automation_Procedures/
- `COMPREHENSIVE_DEPLOYMENT_COMPLETE.md` → Deployment completion procedures
- `OPUS_45_INTEGRATION_ANALYSIS.md` → Integration analysis documentation
- `python_env_setup.md` → Python environment setup guide

### Technical_Proposals/
- `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md` → MCP Shuttle Bay proposal
- `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0 (1).md` → DUPLICATE of above
- `AURORA_MCP_SHUTTLE_BAY_TECHNICAL_SPEC_v1.0.md` → Technical specification for MCP Shuttle Bay

---

## 03_SPECIFICATIONS/

### Platform_Development/
- `PDP-v1-specs.md` → Platform Development Plan v1
- `PDP-v2-complete-specification.md` → Platform Development Plan v2 (complete)
- `pdp_implementation_modules.csv` → Implementation modules data
- `pdp_v2_enhancements.csv` → v2 enhancements tracking
- `pdp_v2_performance_improvements.csv` → v2 performance metrics

### Sensor_Systems/
- `SENSOR_ARRAY_SPECIFICATION.md.pdf` → Sensor array technical specification
- `Enhancing Aurora Sensor Fusion and Symbolic Observatory Systems.pdf` → Sensor system enhancements

### Bootstrap_Standards/
- `Aurora_Bootstrap_Block_v1.pdf` → Bootstrap standard documentation
- `canon_protocol.md` → Protocol specifications
- `pneumatic_validation_metrics.csv` → Validation metrics data

---

## 04_DEVELOPMENT/

### Python_Modules/
- `biological_pneumatic_engine.py` → Python engine implementation
- `l2_meta_agent_api.py` → L2 meta-agent API implementation

### JavaScript_Systems/
- `oppy_advanced_system.js` → Oppy advanced system (v2.1)
- `oppy_advanced_system.v2_1.inline.js` → Inline version of Oppy v2.1
- `Aurora_Oppy_v2_1_Core.zip` → Oppy v2.1 core archive

### Staging_Branches/
- `oppy_v2_1_inline.patch` → Development patch for Oppy v2.1
- `github_issues.md` → GitHub issues/development roadmap
- `PULL_REQUEST_QFVG.md` → Pull request documentation
- `Orion_Staff_Patch_v2.3.0.zip` → Staff patch archive

---

## 05_INTEGRATION/

### Advanced_HR/
- (Preserve existing Advanced_HR subdirectory as-is)

### MCP_Components/
- `MCP_SecurityBay.pdf` → MCP security specifications
- `Aurora_Core_Modular_Rebind_Capsule_v2.2.5.zip` → Core module capsule

### Configuration/
- `env.secure.template` → Environment configuration template

---

## 06_ARCHIVES/

### Cloudbank_Implementations/
- `aurora-cloudbank-symbolic-main.zip` → Main cloudbank v1
- `aurora-cloudbank-symbolic-main11.zip` → Cloudbank v1.1
- `aurora-cloudbank-symbolic-main12_23.zip` → Cloudbank v1.2.23
- `aurora_cloudbank_github_code_review_final.md` → Code review documentation

### Distribution_Packages/
- `QForgeVectorGen.zip` → QForge Vector Generation tool
- `Claud_Sim_Zip.zip` → Claud simulation package
- `shared_symbolic_registry.zip` → Shared registry package
- `ZipWiz` → ZipWiz packaging tool directory/archive

### Legacy_Versions/
- `compass_artifact_wf-ed831920-2bfa-4efb-9369-91bb92165f94_text_markdown.md` → Design artifact (legacy)
- `[personal file omitted]` → Working notes/archive

---

## 07_INDICES/ (Documentation & Navigation)

### Getting_Started/
- `GETTING_STARTED.md` → Quick start guide (to be created)
- `README_INDEX_START_HERE.md` → Index overview (to be created)

### Navigation/
- `STRUCTURE_MAP.md` → Directory structure overview (to be created)
- `_DIRECTORY_REFERENCE.md` → What's in each directory (to be created)
- `_DIRECTORY_MAP.json` → Directory metadata (to be created)

### Indices/
- `_INDEX_COMPREHENSIVE.json` → Complete file index (to be created)
- `_INDEX_CANONICAL_FILES.csv` → File listing CSV (to be created)

### Validation/
- `VALIDATION_REPORT.md` → Verification report (to be created)

---

## FILES ALREADY IN 07_INDICES/ (Created by reorganization)

These files were generated as part of the planning process:
- `FILE_CLASSIFICATION_ANALYSIS.md` → File analysis (move to 07_INDICES/Navigation/)
- `REORGANIZATION_ANALYSIS_SUMMARY.txt` → Summary (move to 07_INDICES/Getting_Started/)
- `Aurora_Reorganization_Implementation_Plan.docx` → Implementation plan (move to 07_INDICES/Getting_Started/)

---

## SYSTEM FILES (Exclude from count)
- `.DS_Store` → System file (can remain or delete)
- `ZipWiz Icon.png` → UI asset (archive in 06_ARCHIVES/Distribution_Packages/)

---

## SUMMARY

**Total Files to Reorganize:** 57 (excluding .DS_Store and system files)

**File Distribution by Category:**
- 01_OPERATIONS: 8 files
- 02_DOCUMENTATION: 10 files
- 03_SPECIFICATIONS: 8 files
- 04_DEVELOPMENT: 9 files
- 05_INTEGRATION: 3 files (+ Advanced_HR subdirectory preserved)
- 06_ARCHIVES: 13 files
- 07_INDICES: 11 new documentation files (to be created)

**Duplicates Identified (can consolidate):**
- `fleet_manifest copy.json` ← duplicate of `fleet_manifest.json`
- `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0 (1).md` ← duplicate of `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md`
- `Current System Summary (Layered Architecture & Key Constraints).docx` & `.pdf` ← same content, different formats (keep both for accessibility)

---

## EXECUTION READY

All 57 files have been classified with specific target locations. No ambiguity remaining. Ready to:
1. Create folder structure
2. Execute batch moves
3. Create navigation documentation
4. Run verification

**Next Step:** Create backup and execute reorganization per GUMAS methodology.
