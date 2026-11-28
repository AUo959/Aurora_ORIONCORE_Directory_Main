# GUMAS_SIM_2.0 Archive - Detailed Directory Reference

## Main Content Directories

### **Project_Files_GUMAS2_0** (100 files, 11.6 MB)
**Purpose:** Primary project repository  
**Contains:** Full project structure including source code, documentation, builds, and supporting materials  
**Key File Types:** Python, markdown, JSON, archives  
**Status:** Active development  
**Notes:** Largest directory - contains production-ready materials and builds

---

### **ORION_Perplexity_Space_Operational_Library_v2_0** (16 files)
**Purpose:** Current operational framework and system documentation  
**Contains:**
- System Bible (L1 Systems documentation)
- Operational runbooks and protocols
- L1/L2/L3 command structures
- Emergency protocols and drift containment
- Entity registry and classification systems
- Aurora Constellation profiles
- Ethics layers (Picard Delta-3)
- Custom instructions and station overviews

**Version:** v2.0 (latest)  
**Status:** Production-ready

---

### **GUMAS_OG** (18 files, 661 KB)
**Purpose:** Original GUMAS source materials and initial designs  
**Contains:**
- Original world bible and physical galaxy packet
- Naming protocols and conventions
- Ship registry
- Galactic maps
- Conversation exports and synthesis documents
- Initial architectural specifications

**Status:** Legacy/Reference  
**Notes:** Superseded by ORION materials but valuable for design history

---

### **GUMAS_Staging** (Multiple subdirectories)
**Purpose:** Active development and staging environment  
**Contains:**
- Context bundles (v1, v2)
- 26_engine_2.0 module (Python implementation)
- gumas modules and utilities
- Cache files and build artifacts

**Status:** Active/In Progress  
**Notes:** Source of current active development

---

### **ORION_Perplexity_Space_FullFileSet_v1_0** (19 files, 14.8 KB)
**Purpose:** Complete reference package for ORION system  
**Contains:** Comprehensive file distribution for deployment/sharing  
**Status:** Reference/Distribution  
**Format:** Compact size suggests condensed/slim versions available

---

### **Engine Room** (6 files, 333 KB)
**Purpose:** Latest language engine integration and API documentation  
**Contains:**
- API references (v1.1+)
- Source bundles and guides
- Language engine integration pack (v1.3.0, dated 2026-02-09)
- Optimal export packages (ZIPWIZ v1.3.1)
- Engine convergence regulator documentation

**Status:** Current/Latest  
**Versions:** v1.3.0+ (most recent files)  
**Last Updated:** 2026-02-09

---

### **ORION_Workshop_Forge** (7 files, 78.2 KB)
**Purpose:** Creative development and authoring workspace  
**Contains:** Working materials for document authoring and framework development  
**Status:** Active workspace  
**Notes:** Used for iterating on new documentation

---

### **SimLogsBuild** (13 files, 26 KB)
**Purpose:** Simulation execution logs and outcomes  
**Contains:**
- CSV log files with mission outcomes
- Military pressure support data
- Operation results
- Archive of simulation runs

**Format:** CSV/tabular data  
**Status:** Historical/Reference  
**Use Case:** Analysis of simulation results

---

### **GUMAS_dedup** (Multiple files)
**Purpose:** Deduplicated consolidated materials  
**Contains:**
- Dedup reports
- Reference packet versions
- Canonical documentation
- Synthesis dossiers

**Status:** Reference/Consolidated  
**Notes:** Already-processed cleaned versions

---

### **Marshals_Sentinels** (10 files, 43.7 KB)
**Purpose:** Character and entity profiles  
**Contains:** Biographical information and role definitions  
**Status:** Reference  

---

### **ORION_Integrated_Docs_Bundle** (13 files, 106.8 KB)
**Purpose:** Bundled documentation packages  
**Contains:** Integrated version of ORION materials  
**Status:** Reference/Distribution

---

## Index of Index Files

Three new machine-readable indices have been created in the root directory:

### **_INDEX_COMPREHENSIVE.json**
Complete structured index with:
- All canonical files (298 files)
- All duplicates identified (308 files)
- Directory structure mapping
- File metadata (version, date, size, type)

**Best for:** Programmatic access, bulk operations, detailed analysis

### **_DEDUPLICATION_REPORT.json**
Cleanup guidance with:
- All 308 duplicate files listed
- Canonical version for each duplicate
- Space savings calculations (2.68 MB total)
- Reasons for duplication (older version vs format duplicate)

**Best for:** Identifying files to delete, cleanup operations

### **_INDEX_CANONICAL_FILES.csv**
Spreadsheet-friendly listing of all 298 latest files:
- Filename, path, type, version, date, size
- One row per canonical file
- Sortable by any column

**Best for:** Manual review, spreadsheet analysis, quick lookups

---

## Space Optimization Summary

### Current State
- **Total Files:** 606
- **Canonical (Unique):** 298
- **Duplicates:** 308
- **Redundancy:** 50.8%

### Opportunities

#### Safe to Delete (120 files)
- Older versions of the same document
- **Example:** v0.5 when v1.0 exists
- **Space to recover:** ~800 KB
- **Risk:** None (newer versions are available)

#### Format Consolidation (188 files)
- Multiple format copies of same content (.md + .txt, etc.)
- **Example:** CATEGORY_INDEX__v1.0.md + CATEGORY_INDEX__v1.0.txt
- **Space to recover:** ~1.88 MB
- **Recommendation:** Keep markdown, delete text versions
- **Risk:** Low (same content, markdown is preferred format)

#### Archive Inspection
- 74 .zip files may contain extracted duplicates
- **Potential savings:** Unknown until audited
- **Risk:** Medium (need to verify no unique content inside)

---

## Quick File Finder

To locate files by purpose, use the structure:

**System Documentation:** ORION_Perplexity_Space_Operational_Library_v2_0/
**Engine Code:** GUMAS_Staging/ or 26_Engine_1.2/
**Simulation Data:** SimLogsBuild/
**Active Work:** Engine Room/, ORION_Workshop_Forge/
**Historical/Reference:** GUMAS_OG/, GUMAS_dedup/
**Deployment Packages:** Archives and .zip files throughout

---

## Version Tracking

Most files use semantic versioning (v1.0, v1.1, v2.0):
- **v1.x:** Initial release series
- **v2.0+:** Major revisions with breaking changes
- **Date suffixes:** Files modified after major version (e.g., 2026-02-09)

Latest versions are in:
- `Engine Room/` (v1.3.0, 2026-02-09)
- `ORION_*_v2_0` directories (v2.0)
- Files with most recent dates

