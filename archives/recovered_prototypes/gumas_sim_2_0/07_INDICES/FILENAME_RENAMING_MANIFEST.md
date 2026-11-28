# Filename Renaming Manifest
## Phase 2: Hygiene & Deterministic Naming

**Version:** 1.0
**Created:** 2026-02-16
**Status:** Ready for Review and Approval

---

## Summary

This manifest identifies **3 files** with non-deterministic (prompt-derived) filenames that violate the archive naming convention. These files require renaming to match the standard pattern:

```
DOMAIN__Subject__vX.Y__YYYY-MM-DD.ext
```

**Total files identified:** 3
**Impact:** Low (content files, no dependencies)
**Effort:** Minimal (rename + update cross-references)
**Risk:** Very low (file content unchanged, only names updated)

---

## Files Requiring Renaming

### 1. Project Library Inquiry

**Current Location:**
```
02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/please look through the project library and provid.md
```

**Current Name (Non-Compliant):**
```
please look through the project library and provid.md
```

**Inferred Content:** Project library summary/overview document

**Proposed Name (Compliant):**
```
GOVERNANCE__ProjectLibraryOverview__v1.0__2026-02-15.md
```

**Reasoning:**
- DOMAIN: `GOVERNANCE` (project overview fits governance/planning category)
- Subject: `ProjectLibraryOverview` (describes content)
- Version: `v1.0` (default, no explicit version in original)
- Date: `2026-02-15` (archive date; use file mtime if different)

**Action:** ☐ Approve rename | ☐ Suggest alternative | ☐ Keep as-is

---

### 2. Engine Integration Report

**Current Location:**
```
02_DEVELOPMENT/Engine/Integration_Latest_v1.3/Engine Room/Ok, great. Please write a detailed report then on.md
```

**Current Name (Non-Compliant):**
```
Ok, great. Please write a detailed report then on.md
```

**Inferred Content:** Engine integration report (truncated chat prompt)

**Proposed Name (Compliant):**
```
ENGINE__IntegrationReport__v1.3__2026-02-15.md
```

**Reasoning:**
- DOMAIN: `ENGINE` (integration report for engine)
- Subject: `IntegrationReport` (describes content)
- Version: `v1.3` (from parent directory name `Integration_Latest_v1.3`)
- Date: `2026-02-15` (archive date)

**Action:** ☐ Approve rename | ☐ Suggest alternative | ☐ Keep as-is

---

### 3. Orion Station Physical Space Model

**Current Location:**
```
03_SIMULATION/Location_Data/Sim_Locations/please model the physical space of Orion Station i.md
```

**Current Name (Non-Compliant):**
```
please model the physical space of Orion Station i.md
```

**Inferred Content:** Orion Station location/physical space definition

**Proposed Name (Compliant):**
```
DATA__OrionStationPhysicalSpace__v1.0__2026-02-15.md
```

**Reasoning:**
- DOMAIN: `DATA` (simulation location data)
- Subject: `OrionStationPhysicalSpace` (describes content)
- Version: `v1.0` (default)
- Date: `2026-02-15` (archive date)

**Action:** ☐ Approve rename | ☐ Suggest alternative | ☐ Keep as-is

---

## Implementation Plan

**If Approved:**
1. Verify file contents to confirm proposed names are accurate
2. Rename files using bash `mv` command
3. Update any internal cross-references (if present)
4. Update `07_INDICES/ARCHIVE_INVENTORY.md` with new names
5. Create `RENAMING_LOG.md` recording before/after mapping

**If Rejected:**
- Files remain as-is; archive is still documented and functional
- Drift risk noted for future cleanup pass

---

## Next Steps

**Please indicate for each file:**
- ✅ Approve proposed rename
- ⚠️ Suggest alternative name
- ❌ Keep current name (explain reasoning)

Once approved, I will execute the renaming and update all indices.

---

**Built for consistency, clarity, and long-term maintainability.**

---

Footer: Renaming Manifest v1.0 | Archive: GUMAS_SIM_2.0 | Date: 2026-02-16
