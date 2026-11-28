# GUMAS_SIM_2.0 Professional Archive Structure Map

**Visual Hierarchy of the Reorganized Archive**

---

## 🏗️ Overall Architecture

```
GUMAS_SIM_2.0/
│
├─ 01_OPERATIONS/              [🎯 Current Operational Framework]
│  ├─ ORION_Operational_Library_v2_0/
│  │  └─ LATEST/                ← Current system documentation (v2.0)
│  ├─ ORION_Enforcement_Framework/
│  │  └─ v0.1_Control_Workshop_Gates/
│  └─ ORION_External_Control_Plane/
│     └─ v1.0/
│
├─ 02_DEVELOPMENT/             [💻 Source Code & Active Work]
│  ├─ Engine/
│  │  ├─ Core_Engine_v1.2/     ← Python engine (engine.py, scenarios.py)
│  │  ├─ Integration_Latest_v1.3/ ← Latest API & integration (v1.3.0)
│  │  └─ Staging_Branches/
│  │     ├─ GUMAS_Staging_v1/   ← Development branches (v1.4, v2.0)
│  │     └─ Development_Workspace/
│  ├─ Project_Main/            ← Primary project (100+ files, builds)
│  └─ Workshop_Dev/            ← Active authoring workspace
│
├─ 03_SIMULATION/              [📊 Mission Data & Logs]
│  ├─ Mission_Logs/            ← Operation briefs & outcomes
│  ├─ Entity_Profiles/         ← Ship specs, combat data
│  ├─ Location_Data/           ← Maps, spatial reference
│  └─ Scenario_Definitions/    ← Scenario templates
│
├─ 04_DOCUMENTATION/           [📚 Reference & Legacy Materials]
│  ├─ ORION_Distribution/
│  │  ├─ Full_FileSet_v1_0/
│  │  ├─ Slim_FileSet_v1_0/
│  │  ├─ Integrated_Docs_v1_1/
│  │  ├─ Doc_Kit_v1/
│  │  └─ ChatGPT_Project_Library/
│  ├─ GUMAS_Legacy/
│  │  └─ Original_Materials/   ← Foundation docs (v0.1-v1.0)
│  └─ Deduplicated_Reference/
│     └─ Latest/
│
├─ 05_BUILD_TOOLS/             [🔧 Packaging & Distribution]
│  ├─ ZipWiz_Packaging/        ← Packaging utilities (v2.0-v3.0)
│  └─ Protocols_Documentation/
│
├─ 06_ARCHIVES/                [📦 Redundant Files (Optional Cleanup)]
│  └─ _REDUNDANT_FILES_ARCHIVED/
│     ├─ 01_OLDER_VERSIONS/    (120 files, 1.35 MB)
│     └─ 02_FORMAT_DUPLICATES/ (188 files, 1.33 MB)
│
└─ 07_INDICES/                 [🗂️ Navigation & Documentation]
   ├─ GETTING_STARTED.md       ← You are here!
   ├─ STRUCTURE_MAP.md         ← This file
   ├─ ARCHIVE_INVENTORY.md
   ├─ Getting_Started/
   │  ├─ README_INDEX_START_HERE.md
   │  ├─ ARCHIVE_REORGANIZATION_REPORT.md
   │  └─ REORGANIZATION_SUMMARY.txt
   ├─ Navigation/
   │  ├─ _DIRECTORY_REFERENCE.md
   │  ├─ _INDEX_GUIDE.md
   │  └─ _DIRECTORY_MAP.json
   ├─ Indices/
   │  ├─ _INDEX_COMPREHENSIVE.json
   │  ├─ _INDEX_CANONICAL_FILES.csv
   │  ├─ _DEDUPLICATION_REPORT.json
   │  └─ REORGANIZATION_MANIFEST.json
   └─ Validation/
      └─ VALIDATION_REPORT.md
```

---

## 📋 Category Purposes

### 01_OPERATIONS/ - Operational Framework
**Purpose:** Current, production-ready operational systems and frameworks

| Item | Type | Status | Key Content |
|------|------|--------|------------|
| ORION_Operational_Library_v2_0 | Docs | LATEST | Systems Bible, Runbooks, Command Structures, Entity Registry, Aurora Profiles, Ethics Layer |
| ORION_Enforcement_Framework | Framework | Current | Control gates, workshop protocols, enforcement hooks |
| ORION_External_Control_Plane | Interface | Current | External control mechanisms and APIs |

---

### 02_DEVELOPMENT/ - Source Code & Development
**Purpose:** Engine implementation, staging environment, primary development repository

| Item | Type | Status | Key Content |
|------|------|--------|------------|
| Engine/Core_Engine_v1.2 | Source | Active | engine.py, scenarios.py - Core simulation |
| Engine/Integration_Latest_v1.3 | Integration | Latest | v1.3.0 API references, integration pack |
| Engine/Staging_Branches | Branches | Development | v1.4 and v2.0 engine modules |
| Project_Main | Repository | Active | Primary project files, builds, archives (100+ files) |
| Workshop_Dev | Workspace | Active | Authoring and development materials |

---

### 03_SIMULATION/ - Mission Data & Logs
**Purpose:** Operational data, mission outcomes, simulation results

| Item | Type | Status | Key Content |
|------|------|--------|------------|
| Mission_Logs | CSV Data | Historical | Operation Obsidian Dawn, diplomatic engagements, mission outcomes |
| Entity_Profiles | Database | Reference | Starship specifications, combat dynamics, capabilities |
| Location_Data | Maps | Reference | World maps, location tables, spatial data |
| Scenario_Definitions | Templates | Extensible | Future scenario definitions |

---

### 04_DOCUMENTATION/ - Reference Materials
**Purpose:** Distribution packages, legacy materials, reference collections

| Item | Type | Status | Key Content |
|------|------|--------|------------|
| ORION_Distribution | Packages | Reference | 5 distribution variants (Full, Slim, Integrated, Kit, ChatGPT) |
| GUMAS_Legacy | Original | Foundation | Original world bible, naming protocols, galactic maps (v0.1-v1.0) |
| Deduplicated_Reference | Consolidated | Reference | Canonical, deduplicated versions |

---

### 05_BUILD_TOOLS/ - Packaging & Distribution
**Purpose:** Tools and protocols for packaging and distributing archive

| Item | Type | Status | Key Content |
|------|------|--------|------------|
| ZipWiz_Packaging | Utilities | Tools | Packaging utilities, v2.0-v3.0 |
| Protocols_Documentation | Specs | Reference | Protocols and specifications |

---

### 06_ARCHIVES/ - Redundant Files
**Purpose:** Organized duplicate files for optional cleanup

| Item | Type | Status | Size |
|------|------|--------|------|
| 01_OLDER_VERSIONS | Superseded | Archive | 120 files, 1.35 MB |
| 02_FORMAT_DUPLICATES | Duplicates | Archive | 188 files, 1.33 MB |

---

### 07_INDICES/ - Documentation & Navigation
**Purpose:** Tracking, navigation, and reference documentation

| Subfolder | Contents | Purpose |
|-----------|----------|---------|
| Getting_Started | Guides, reports | Quick start and overview |
| Navigation | Descriptions, maps | How to find things |
| Indices | Complete indices | Machine-readable references |
| Validation | Verification records | Archive accuracy confirmation |

---

## 🔄 File Movement Summary

| Source | Destination | Count | Type |
|--------|-------------|-------|------|
| ORION_Perplexity_Space_* | 01_OPERATIONS & 04_DOCUMENTATION | 8 dirs | Framework & Reference |
| GUMAS_* | 02_DEVELOPMENT & 04_DOCUMENTATION | 3 dirs | Development & Legacy |
| 26_Engine_* & Engine Room | 02_DEVELOPMENT/Engine | 2 dirs | Source Code |
| Project_Files_GUMAS2_0 | 02_DEVELOPMENT/Project_Main | 1 dir | Primary Repo |
| SimLogsBuild & Marshals_* | 03_SIMULATION | 3 dirs | Data |
| New ZipWiz | 05_BUILD_TOOLS | 1 dir | Tools |
| _REDUNDANT_FILES_ARCHIVED | 06_ARCHIVES | 1 dir | Archive |
| *.md, *.json, *.csv files | 07_INDICES | 11 files | Documentation |

---

## 📊 Archive Statistics

| Metric | Value |
|--------|-------|
| Total Canonical Files | 298 |
| Total Redundant Files | 308 |
| Total Documentation Files | 11 |
| **Total Files** | **617** |
| Archive Size (active) | 15.15 MB |
| Archive Size (redundant) | 2.68 MB |
| Documentation Size | ~1 MB |
| **Total Size** | **~18.8 MB** |

---

## 🎯 Navigation Quick Links

### By Purpose
- **Latest System Docs:** 01_OPERATIONS/ORION_Operational_Library_v2_0/LATEST
- **Engine Code:** 02_DEVELOPMENT/Engine/
- **Project Repository:** 02_DEVELOPMENT/Project_Main
- **Mission Data:** 03_SIMULATION/
- **Original Materials:** 04_DOCUMENTATION/GUMAS_Legacy/Original_Materials
- **Cleanup Options:** 06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED

### By Type
- **Operational Framework:** 01_OPERATIONS/
- **Source Code:** 02_DEVELOPMENT/Engine/Core_Engine_v1.2
- **Simulation Logs:** 03_SIMULATION/Mission_Logs
- **Reference Docs:** 04_DOCUMENTATION/ORION_Distribution
- **Tools:** 05_BUILD_TOOLS/ZipWiz_Packaging
- **Archives:** 06_ARCHIVES/

### By Status
- **Production Ready:** 01_OPERATIONS/, 02_DEVELOPMENT/Project_Main
- **Latest/Current:** 02_DEVELOPMENT/Engine/Integration_Latest_v1.3
- **Active Development:** 02_DEVELOPMENT/Workshop_Dev, GUMAS_Staging_v1
- **Reference/Legacy:** 04_DOCUMENTATION/
- **Optional Cleanup:** 06_ARCHIVES/

---

## ✨ Key Improvements

**Before:** 20+ scattered directories at root with inconsistent names  
**After:** 7 organized categories with clear hierarchy

**Before:** 11 documentation files mixed in root  
**After:** All documentation in 07_INDICES/ with organized subfolders

**Before:** Difficult to understand archive structure  
**After:** Clear categorization and professional organization

---

## 🔍 Find Anything

1. **Quick navigation:** Read GETTING_STARTED.md (where you started!)
2. **Detailed structure:** This file (STRUCTURE_MAP.md)
3. **Complete inventory:** ARCHIVE_INVENTORY.md (next page)
4. **Machine-readable indices:** 07_INDICES/Indices/ folder
5. **Navigation help:** 07_INDICES/Navigation/ folder

---

**Archive Organization Status:** ✅ Complete and Verified  
**Date:** 2026-02-15  
**Structure:** 7 main categories, 20+ subcategories, professional hierarchy
