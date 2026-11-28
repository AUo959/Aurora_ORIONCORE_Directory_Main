# LANDING RUNBOOK — GUMAS restoration + 2026-08-18 forensics
### prepared 2026-08-18 · everything below is reversible until step 5

Two things land: the **130-file restoration branch** (Phases 1–10, built
2026-08-11 → 08-15) and the **six forensic documents** from this session.
They land together, as one pull request.

A seventh artifact — the v3 binding-provenance guard — applies to the **local**
Aurora tree, not the repository. Neither `engine_v3_patch.py` nor
`aurora-quantum-forge-ops` is carried in `aurora-cloudbank-symbolic`; only the
decision record about them is. See step 4b.

I have read-only access to `AUo959/aurora-cloudbank-symbolic`, so the work is
prepared and verified but not executed. Every command below has been dry-run in a
scratch clone.

---

## Preflight — nothing is at risk while you decide

| Artifact | Where it already is |
|---|---|
| Branch, full history | `recovery/GUMAS_RESTORATION_BRANCH_ARCHIVE__2026-08-18/…FULL.bundle` (`1884fbf8…`), locked read-only, restore-tested |
| Same, in cold storage | `iCloud Drive/Aurora_ORIONCORE_Directory_Main/_COLD_STORAGE__2026-08-18/branch_archive/` |
| Forensic documents | this archive, plus `recovery/` and cold storage as Addenda E/F/G |
| v2.0 tactical source | `recovery/GUMAS_V2_TACTICAL_RECOVERY__2026-08-12/` (14/14 verified, locked) + both archive witnesses |

If you stop reading here, nothing is lost.

---

## Step 1 — apply the forensic docs commit to the branch

```bash
cd /path/to/aurora-cloudbank-symbolic
git fetch origin
git checkout -B agent/gumas-flash-rebellion-battle-baseline \
  origin/agent/gumas-flash-rebellion-battle-baseline
git am /path/to/0001-docs-gumas-land-forensic-lineage-dedup-re-audit-and-.patch
```

Expect: `Applying: docs(gumas): land forensic lineage, dedup re-audit, remote
reconciliation, v3 binding decision`, then 6 files changed, 1,029 insertions. The whitespace warnings are
the repo's own trailing-double-space Markdown line breaks — expected.

Verified: applies cleanly onto `40b5866d` from a fresh clone, exit 0.

Alternative, if you prefer a bundle to a patch:

```bash
git fetch /path/to/forensic-docs-commit.bundle HEAD:refs/heads/forensic-docs
git merge --ff-only forensic-docs
```

**Undo:** `git reset --hard origin/agent/gumas-flash-rebellion-battle-baseline`

## Step 2 — push the branch

```bash
git push origin agent/gumas-flash-rebellion-battle-baseline
```

**Undo:** `git push --force-with-lease origin 40b5866d:agent/gumas-flash-rebellion-battle-baseline`

## Step 3 — open the pull request

```bash
gh pr create --base main \
  --head agent/gumas-flash-rebellion-battle-baseline \
  --title "GUMAS deterministic tactical restoration — Phases 1-10 + 2026-08-18 forensics" \
  --body-file PR_BODY.md
```

`PR_BODY.md` ships alongside this runbook.

**Undo:** `gh pr close <n>`

## Step 4 — let CI prove itself

The branch adds **10 workflows**, all `on: pull_request` with `paths:` filters
scoped to `simulation/runtime/gumas_*` and their specs. Opening the PR is the
first time they run on a real runner — they do not trigger on push to `main`,
which is why a direct merge would land them untested.

```bash
gh pr checks <n> --watch
```

For reference, in an ephemeral container against the merged tree:
**103 tests passed in 8.02s.** Two modules fail to collect on
`ModuleNotFoundError: fastapi` — `test_gumas_api.py` and `test_gumas_ethics.py`,
both **pre-existing on `main`** (`test_gumas_api.py` last touched by PR #943) and
unaffected by this branch. If CI shows only those two, that is the known state.


## Step 4b — apply the v3 binding guard (local tree, independent of the PR)

`GUMASEngineV3` binds its base engine by dynamic import and records nothing. It
currently binds `GUMASAdvancedEngine` (`3917d253…`), whose state has **no fleet
container at all**; on `ImportError` it silently falls back to a fabricated
three-faction state that no caller distinguishes. The guard makes every ops
report state which engine produced it.

```bash
cd ~/dev/Aurora_ORIONCORE_Directory_Main
patch -p1 < GUMAS__PATCH__V3_BINDING_PROVENANCE__2026-08-18.patch
```

Adds `describe_binding()` to `build_qforge_ops_report.py`, a
`binding_provenance` block in every report, and two risk codes. Purely additive
— no simulation behaviour changes.

Verified against both live paths:

| Condition | Guard output |
|---|---|
| Current binding | `v3_base_engine_non_tactical` (medium) — `GUMASAdvancedEngine`, `3917d253…`, `state_has_fleets: false` |
| Import fails | `v3_base_engine_absent` (high) — `SimpleNamespace` state, no base engine |

Rationale, options, and the nine v2.0 integration defects:
`simulation/specs/GUMAS__DECISION__V3_ENGINE_BINDING__v1.0__2026-08-18.md`.

**Undo:** `patch -R -p1 < GUMAS__PATCH__V3_BINDING_PROVENANCE__2026-08-18.patch`

## Step 5 — merge

```bash
gh pr merge <n> --merge          # merge commit; preserves the 121-commit history
```

Use `--merge`, not `--squash`. The task records, receipts, and phase seals are
the audit trail for a ten-phase programme; squashing discards the sequence that
makes them evidence.

Dry-run result: **exit 0, zero conflicts, 136 files, +24,485 lines, all additions
— 0 modified, 0 deleted.** Zero modified files means zero overlap with the 7
commits `main` gained since the merge base `9c34d8e9`.

**Undo:** `git revert -m 1 <merge-sha>` — clean, because the merge is purely additive.

## Step 6 — tag the tip

Do this regardless of the path taken. It makes the commit reachable by name and
survives branch deletion.

```bash
git tag -a gumas-restoration-phase10 40b5866d \
  -m "GUMAS tactical restoration, Phases 1-10, 2026-08-15"
git push origin gumas-restoration-phase10
```

## Step 7 — the local Aurora tree

Independent of the repository. Two of these are still outstanding.

```bash
# a. scratch files I could not remove (the device mount refuses rm)
rm -rf ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/_to_delete
rm -rf ~/dev/Aurora_ORIONCORE_Directory_Main/recovery/GUMAS_RESTORATION_BRANCH_ARCHIVE__2026-08-18/_to_delete

# b. a real offline copy — iCloud is a sync target, not a versioned backup
cp -R ~/Library/Mobile\ Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/_COLD_STORAGE__2026-08-18 \
      /Volumes/<external>/
```

Already done and verified: read-only locks on all preservation packages and both
archive witnesses; cold storage at 31 files / 57 MB, manifest verified.

---

## Still open — decisions, not tasks

1. **The v3 binding.** Corrected: `validate_v3.py` never validated the binding —
   it is standalone by design (`validate_v3.py:13`), a unit suite for the five
   subsystem formulas. My earlier framing was wrong. The real exposure is
   `build_qforge_ops_report.py`, which records no base-engine identity, so runs
   against v2.0, a v1.3 descendant, or no engine at all are indistinguishable
   after the fact. Step 4b closes that. Two further corrections in the record:
   v3 is **entirely faction-scalar** and reads no fleet state, so re-pointing it
   at v2.0 would *not* make it tactical; and archival v2.0 **was** imported in
   2026-02 (13 validated `.pyc`), though no completed-run artifact exists. The
   backlog is **15 call sites across 10 of 15 phases** with a probable single
   cause. Decide: adopt the guard now (recommended), test the single-cause
   hypothesis before scheduling 15 fixes, and mark prior qforge reports
   *unattributed*.
2. **`REORGANIZATION_SUMMARY.txt` still says "Option 3: Delete all redundant
   files (recommended)."** 169 of 308 of those records are wrong. The in-place
   warning `DO_NOT_DELETE__FULL_AUDIT_NOTICE__2026-08-18.md` is in
   `_REDUNDANT_FILES_ARCHIVED/`, but the summary itself is unedited — I did not
   modify it, because it is evidence for the RCA.
3. **`~/Documents`, `~/.Trash`, Time Machine snapshots** remain unsearched.
   Connect those folders in the desktop app and the sweep can finish.

---

## What I did not do, and why

| Action | Why not |
|---|---|
| Push the branch, open the PR, merge | read-only access to the remote; pushing on your behalf needs your credentials and your explicit go-ahead |
| Edit `REORGANIZATION_SUMMARY.txt` | it is the primary source for the root-cause finding |
| Repair the two v2.0 combat defects | already correctly fixed downstream in `gumas_v2_restored`, in a separately versioned restoration, leaving the archival artifact intact |
| Delete anything | the device mount refuses `rm`; candidates are staged in `_to_delete/` |
