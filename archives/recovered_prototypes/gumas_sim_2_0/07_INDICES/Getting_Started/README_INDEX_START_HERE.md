# GUMAS_SIM_2.0 Archive Index

**Quick Start Guide**

---

## What You Have

The GUMAS_SIM_2.0 archive contains **606 files** across **50+ directories** totaling **20 MB**. 

**Deduplication Analysis Complete:** 
- **298 canonical files** (unique latest versions)
- **308 duplicates** identified
- **2.68 MB** available to recover

---

## New Index Files (Start Here!)

Six new files have been created to help you navigate the archive:

| File | Type | Purpose | Start Here? |
|------|------|---------|-------------|
| **_INDEX_GUIDE.md** | Markdown | Overview and usage instructions | ✓ YES |
| **_DIRECTORY_REFERENCE.md** | Markdown | Detailed descriptions of each directory | ✓ YES |
| **_INDEX_COMPREHENSIVE.json** | JSON | Complete machine-readable index (all 606 files) | For automation |
| **_DEDUPLICATION_REPORT.json** | JSON | List of 308 duplicates + cleanup guidance | For cleanup |
| **_DIRECTORY_MAP.json** | JSON | Directory metadata and file counts | For queries |
| **_INDEX_CANONICAL_FILES.csv** | CSV | Spreadsheet of 298 latest files | For spreadsheets |

---

## Key Findings

### Archive Composition
- **Markdown docs:** 318 files (documentation, specs, guides)
- **Archives (.zip):** 74 files (bundled packages)
- **JSON files:** 41 files (configs, data structures)
- **Python code:** 18 files (engine, utilities)
- **Simulation data:** 19 CSV files (mission logs)
- **Other:** HTML, PDFs, text files, etc.

### Main Content Areas
1. **ORION Operational Library** (v2.0) - Latest system documentation
2. **Project Files** - Primary development (100 files, 11.6 MB)
3. **Engine Room** - Latest language engine integration (v1.3.0, 2026-02-09)
4. **GUMAS Staging** - Active development environment
5. **Historical Materials** - Original GUMAS, legacy docs

### Duplication Breakdown
- **Older versions:** 120 files (can safely delete)
- **Format duplicates:** 188 files (.md + .txt copies of same content)
- **Archives:** May contain additional redundant content

---

## What to Do With This

### For Understanding the Archive
1. Read **_INDEX_GUIDE.md** for overview
2. Browse **_DIRECTORY_REFERENCE.md** for directory purposes
3. Open **_INDEX_CANONICAL_FILES.csv** in a spreadsheet for quick browsing

### For Cleanup/Organization
1. Review **_DEDUPLICATION_REPORT.json**
2. Delete older versions (first 120 entries marked "older_version")
3. Consolidate formats (188 .txt files → delete if .md exists)
4. Expected recovery: 2.68 MB

### For Automation/Analysis
1. Use **_INDEX_COMPREHENSIVE.json** for programmatic access
2. Use **_DIRECTORY_MAP.json** for directory queries
3. Parse **_DEDUPLICATION_REPORT.json** for cleanup scripts

---

## File Locations

All index files are in the archive root:
```
/GUMAS_SIM_2.0/
├── _INDEX_GUIDE.md
├── _DIRECTORY_REFERENCE.md
├── _INDEX_COMPREHENSIVE.json
├── _DEDUPLICATION_REPORT.json
├── _DIRECTORY_MAP.json
├── _INDEX_CANONICAL_FILES.csv
└── README_INDEX_START_HERE.md (this file)
```

---

## Quick Command Reference

### View all files of a specific type
```bash
jq '.canonical_files[] | select(.type == "markdown") | .filename' _INDEX_COMPREHENSIVE.json
```

### Find all files in a directory
```bash
jq '.directories["ORION_Perplexity_Space_Operational_Library_v2_0"]' _INDEX_COMPREHENSIVE.json
```

### Get deduplication stats
```bash
jq '.summary' _DEDUPLICATION_REPORT.json
```

### See duplicates by reason
```bash
jq '.duplicates[] | select(.reason == "older_version")' _DEDUPLICATION_REPORT.json
```

---

## Next Steps

**Recommended Priority Order:**

1. ✓ **Review** - Read _INDEX_GUIDE.md and _DIRECTORY_REFERENCE.md (5 min)
2. ✓ **Understand** - Browse _INDEX_CANONICAL_FILES.csv to see what you have (10 min)
3. ⊲ **Plan** - Decide what to do with duplicates (dedup vs. keep)
4. ⊲ **Action** - Execute cleanup using _DEDUPLICATION_REPORT.json
5. ⊲ **Maintain** - Implement version control or naming conventions to prevent future duplication

---

## Key Insights

**Most Important Files:**
- ORION_Perplexity_Space_Operational_Library_v2_0/ → System documentation (latest)
- Project_Files_GUMAS2_0/ → Main development (largest)
- Engine Room/ → Current engine code (newest, 2026-02-09)

**Active vs. Legacy:**
- Latest files use dates (2026-02-09) and v2.0+
- Legacy in GUMAS_OG/ and older directories

**For Cleanup:**
- 120 older version files → Safe to delete
- 188 format duplicates → Keep markdown, delete text
- ~2.68 MB potential recovery

---

**Generated:** 2026-02-15  
**Archive Size:** 20 MB | **Canonical Files:** 298 | **Duplicates:** 308
