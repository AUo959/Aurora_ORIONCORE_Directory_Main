# Archive Reorganization: Quick Reference Guide for Future Projects

**Based on:** Aurora_New_11_9 (57 files) + GUMAS_SIM_2.0 (606 files) Methodologies
**For:** Anyone reorganizing archives using the proven 7-category system

---

## 60-SECOND OVERVIEW

**The Proven Method:**
1. Analyze files (5-10 min)
2. Plan structure - use 7 categories (5 min)
3. Backup & create folders (5 min)
4. Move files in 6-8 batches (15-20 min)
5. Create documentation (10 min)
6. Validate with 6 passes (15-20 min)

**Total: 55-75 minutes for typical archives (50-200 files)**

---

## THE 7-CATEGORY STRUCTURE

```
01_OPERATIONS       - Current data & procedures
02_DOCUMENTATION    - Guides, references, procedures
03_SPECIFICATIONS   - Technical standards, specs
04_DEVELOPMENT      - Code, patches, implementation
05_INTEGRATION      - Advanced modules, custom systems
06_ARCHIVES         - Legacy, old versions, packages
07_INDICES          - Navigation docs & indices
```

**Why 7?** Research shows 5-10 categories optimal. 7 is sweet spot: specific enough but not overwhelming.

---

## PRE-EXECUTION CHECKLIST

Before moving ANY files:

```
STEP 1: VERIFY EVERYTHING
□ Count all files: ls -1 | wc -l
□ Spot check 5 random files exist
□ Check for system files (.DS_Store, __pycache__)
□ Test opening a few large files
□ Look for zero-size or corrupted files

STEP 2: PLAN BACKUP
□ Decide: ZIP or TAR.GZ?
□ Test backup command
□ Plan verification step (size check)

STEP 3: CLASSIFY AMBIGUOUS FILES
□ For each unclear file:
   - What type is it? (document, code, archive?)
   - What purpose? (reference, old version, config?)
   - Where does it belong?
□ Don't guess - verify or ask

STEP 4: GET APPROVAL
□ Show planned structure to stakeholder
□ Explain what files go where
□ Get sign-off to proceed
```

---

## EXECUTION PHASES

### Phase 0: PRE-EXECUTION (10 min) [NEW - CRITICAL]
- [ ] Run all checks from checklist above
- [ ] Create test folder structure
- [ ] Test backup with one small batch
- [ ] Confirm with stakeholder

### Phase 1: BACKUP & PREPARE (5 min)
```bash
# Create backup (use both if possible)
zip -r archive_BACKUP.zip . -x "*.zip" "*.git*"
tar -czf archive_BACKUP.tar.gz . --exclude='*.zip'

# Verify backup size (should be >1MB for most projects)
ls -lh archive_BACKUP.*

# Create folder structure
mkdir -p 01_OPERATIONS/{subdir1,subdir2,...}
mkdir -p 02_DOCUMENTATION/{subdir1,subdir2,...}
# ... (repeat for all 7 categories)
```

### Phase 2: BATCH MOVES (15-20 min)
```
Batch 1: Operations files (6-10 files)
  - Move all together
  - Verify completion

Batch 2: Documentation files (8-15 files)
  - Move all together
  - Verify completion

[Continue for remaining batches...]
```

**Key: Move related files together, verify each batch before next**

### Phase 3: SPECIAL HANDLING (5 min)
- [ ] Move subdirectories as complete units
- [ ] Handle duplicates (keep/archive)
- [ ] Classify any remaining ambiguous files
- [ ] Move planning documentation

### Phase 4: DOCUMENTATION (10 min)
Create in 07_INDICES/:
- [ ] GETTING_STARTED.md
- [ ] STRUCTURE_MAP.md
- [ ] ARCHIVE_INVENTORY.md
- [ ] _INDEX_COMPREHENSIVE.json
- [ ] Navigation guides

### Phase 5: VALIDATION (15-20 min)
```
Pass 1: File counts by category
Pass 2: Critical files spot-check
Pass 3: Directory structure
Pass 4: File integrity
Pass 5: Special cases (subdirs, duplicates)
Pass 6: Zero data loss verification
```

### Phase 6: CLEANUP (5 min)
- [ ] Remove temp files
- [ ] Archive planning documentation
- [ ] Generate final report
- [ ] Verify backup one last time

---

## BATCH MOVE TEMPLATE

```bash
#!/bin/bash
echo "Moving [CATEGORY] files..."

mv "file1" "01_OPERATIONS/subdir1/" && echo "✓ file1"
mv "file2" "01_OPERATIONS/subdir1/" && echo "✓ file2"
# ... repeat for all files in batch

echo "Batch complete: N files moved"
```

**Why batches?** If something fails, only that batch is affected. Easy to diagnose and fix.

---

## VALIDATION CHECKLIST (6-PASS FRAMEWORK)

```
PASS 1: FILE COUNTS
□ Count files in each category
□ Compare to expected counts
□ Verify totals match

PASS 2: CRITICAL FILES
□ Spot-check 10-15 key files
□ Verify in correct locations
□ Check file sizes unchanged

PASS 3: STRUCTURE
□ All 7 categories exist
□ All subcategories present
□ Naming convention consistent

PASS 4: INTEGRITY
□ No zero-size files
□ No corrupt files
□ All readable/accessible

PASS 5: SPECIAL CASES
□ Subdirectories preserved
□ Duplicates documented
□ Planning docs handled

PASS 6: DATA LOSS
□ All original files present
□ Nothing deleted
□ No orphaned files
```

**Time: ~30 minutes for typical archive**

---

## COMMON PITFALLS TO AVOID

| Pitfall | Solution |
|---------|----------|
| Assume file purposes | Verify or ask before moving |
| Create docs during execution | Create docs after execution |
| Skip backup verification | Test backup size immediately |
| Use only ZIP backup | Use TAR.GZ as fallback |
| Flatten subdirectories | Move subdirs as complete units |
| Skip pre-execution validation | Do Phase 0 first |
| Mix planning & execution | Keep separate phases |
| Skip spot-checking | Verify 10-15 critical files |

---

## TIMING ESTIMATES

| Archive Size | Time | Batches | Team Size |
|---|---|---|---|
| 30-50 files | 25-30 min | 4-5 | 1 person |
| 50-100 files | 35-45 min | 5-6 | 1 person |
| 100-300 files | 50-65 min | 7-8 | 1-2 people |
| 300-600 files | 70-90 min | 10-12 | 2-3 people |
| 600+ files | 90-120 min | 12+ | 3-4 people |

**Note:** Add 10-15% for large files or complex structures

---

## TEAM-BASED EXECUTION (Optional)

For archives >200 files, consider team approach:

```
Person A: Categories 01, 02
Person B: Categories 03, 04
Person C: Categories 05, 06
One person: Category 07 (indices) + overall verification

Timeline: ~50-60% of single-person time
Requires: Detailed written plan, clear communication
```

---

## BACKUP VERIFICATION COMMAND

```bash
# After creating backup, verify it:
size=$(stat -f%z backup.zip 2>/dev/null || stat -c%s backup.zip)
if [ "$size" -gt 1000000 ]; then
    echo "✓ Backup OK: $(($size / 1048576)) MB"

    # Optional: Test extraction
    unzip -t backup.zip > /dev/null && echo "✓ Backup extractable"
else
    echo "✗ Backup FAILED - too small ($size bytes)"
    echo "Trying TAR.GZ fallback..."
    tar -czf backup.tar.gz . && echo "✓ TAR.GZ backup created"
fi
```

---

## AUTO-VALIDATION PYTHON SCRIPT

```python
import os
from collections import defaultdict

def validate_reorganization(base_path, expected_counts):
    """Validate reorganization is complete and correct"""

    actual_counts = defaultdict(int)
    for cat_dir in os.listdir(base_path):
        if not os.path.isdir(cat_dir):
            continue
        for root, dirs, files in os.walk(cat_dir):
            actual_counts[cat_dir] += len(files)

    print("VALIDATION RESULTS:")
    all_match = True
    for cat, expected in expected_counts.items():
        actual = actual_counts.get(cat, 0)
        status = "✓" if actual == expected else "✗"
        print(f"  {status} {cat}: {actual}/{expected}")
        if actual != expected:
            all_match = False

    return all_match

# Usage:
expected = {
    "01_OPERATIONS": 8,
    "02_DOCUMENTATION": 12,
    # ... etc
}

if validate_reorganization(".", expected):
    print("\n✓ Reorganization valid!")
else:
    print("\n✗ Issues found - review above")
```

---

## DOCUMENTATION TEMPLATES

### GETTING_STARTED.md
```markdown
# [Archive Name] - Getting Started

## Quick Navigation

**Looking for X?** → [Category]/[Subcategory]/

## Archive Structure

- 01_OPERATIONS: [description]
- 02_DOCUMENTATION: [description]
...

## Common Tasks

1. To find [X type files] → go to [Category]
2. To understand the system → read [Key doc]
3. To access code → go to [Category]
```

### STRUCTURE_MAP.md
```markdown
# Archive Structure Map

## Directory Tree
[ASCII tree of all categories/subcategories]

## Category Descriptions
01_OPERATIONS: ...
02_DOCUMENTATION: ...
...

## Statistics
- Total files: X
- By type: [breakdown]
- Largest category: [name] (Y files)
```

---

## COMMAND REFERENCE

```bash
# File counting
find . -type f | wc -l                    # Total files
find . -maxdepth 1 -type f | wc -l       # Files at root

# Backup
tar -czf backup.tar.gz . --exclude='.git*'
zip -r backup.zip . -x "*.zip" ".*"

# Verification
find . -type f -size 0                    # Zero-size files
find . -type d | wc -l                    # Directory count
md5sum * > checksums.txt                  # File hashes

# Batch operations
for dir in dir1 dir2 dir3; do mkdir -p "category/$dir"; done

# Testing before execution
mkdir test_structure  # Create test structure
cd test_structure
# ... test moves here ...
cd ..
rm -rf test_structure  # Clean up
```

---

## DECISION TREE FOR FILE CLASSIFICATION

```
Is it code?
  YES → 04_DEVELOPMENT/
  NO → Is it a specification or standard?
         YES → 03_SPECIFICATIONS/
         NO → Is it documentation or reference?
                YES → 02_DOCUMENTATION/
                NO → Is it operational data?
                       YES → 01_OPERATIONS/
                       NO → Is it a module or advanced feature?
                              YES → 05_INTEGRATION/
                              NO → Is it old/archived/legacy?
                                     YES → 06_ARCHIVES/
                                     NO → → 07_INDICES/
```

---

## SUCCESS INDICATORS

After reorganization, you should have:

```
✓ All files accounted for (same count as start)
✓ Clear, consistent naming (no spaces, underscores, capitals)
✓ Logical grouping (related files together)
✓ Professional structure (7 clear categories)
✓ Complete documentation (3+ guides)
✓ Backup verified (can restore if needed)
✓ Zero corruption (all files readable)
✓ Team understanding (everyone knows structure)
```

---

## COMMON QUESTIONS

**Q: Can I skip the backup?**
A: No. Always backup. Use TAR.GZ if ZIP fails.

**Q: How many batches?**
A: 6-8 optimal. Depends on file count and complexity.

**Q: Do I need documentation?**
A: Yes. GETTING_STARTED.md minimum. Structure and Inventory recommended.

**Q: What if I make a mistake?**
A: That's why you have a backup. Restore and try again.

**Q: Can I parallelize?**
A: Yes, for archives >200 files. Each person handles 2 categories.

**Q: How do I handle duplicates?**
A: Document decision (keep/archive/delete) explicitly. Make same choice for all.

---

## FINAL CHECKLIST

Before declaring success:

```
□ All 7 categories created
□ All files moved and verified
□ No zero-size files
□ No corrupt files
□ Documentation created
□ Backup tested
□ Critical files spot-checked
□ Subdirectories preserved
□ Team trained on new structure
□ Stakeholder sign-off obtained
```

---

## RELATED DOCUMENTS

- `LESSONS_LEARNED_PROCESS_IMPROVEMENTS.md` - Full analysis of what worked/didn't
- `FINAL_COMPLETE_REORGANIZATION_PLAN.md` - Detailed Aurora project plan
- `REORGANIZATION_EXECUTION_SUMMARY.md` - Aurora execution results

---

**Next Project:** Use this guide as your starting point. Customize for your specific archive and stakeholder needs.

**Questions?** Refer to the full Lessons Learned document or Aurora project execution summary for detailed guidance.

---

*Quick Reference v1.0 - February 15, 2026*
*Based on 2 successful reorganizations: GUMAS_SIM_2.0 (606 files) and Aurora_New_11_9 (57 files)*
