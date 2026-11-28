# CONSOLIDATION MAP — GUMAS recovery session
### 2026-08-18 · where every artifact lands and why

The destination was **read off the repository, not chosen.** `.gitignore` in
`Aurora_ORIONCORE_Directory_Main` is a root allowlist (`/*` then explicit
`!` entries), and it decided most of this.

## The finding that set the layout

```
.gitignore:1    /*                    <- recovery/ is invisible to git
.gitignore:101  /archives/*           <- both archive witnesses are untracked
.gitignore:112  /projects/*           <- the entire GUMAS_SIM_2.0 corpus is untracked
```

**Every byte of the recovered v2.0 package has been outside version control for
its whole life** — and `projects/` is exactly where the 2026-02-15 dedup pass
condemned it. The tree could not have told anyone the files were gone, because
it never knew they were there. That is the same "untracked ≠ absent" failure the
recovery method exists to catch, sitting in the repository's own configuration.

**Scope note.** v2.0 is an abandoned in-progress rewrite that never completed a
tick — see `RECOVERY_RECORD__2026-08-18.md`. It is archived for provenance, not
as a restored capability, and no causal link is claimed between the deduplication
pass and the `GUMAS_SIM_2.5` release. The preservation defect that justifies this
lane is the deduplication audit, which stands on its own evidence.

## Precedent found, not invented

`archives/recovered_prototypes/biological_pneumatic_engine/` already establishes
the house pattern: recovered source committed alongside a `RECOVERY_RECORD` and
a `BEHAVIOR_INVENTORY`, with an owner lane decision recorded in the header, and
the deleted original identified by hash rather than committed. `.gitignore:103`
names it explicitly — *"recovered-prototype archive lane: committed provenance
(salvage docket P7+)"*.

The GUMAS package follows it exactly.

## Layout

| Destination | Contents | Status |
|---|---|---|
| `archives/recovered_prototypes/gumas_v2_tactical/` | 13 modules byte-exact + `modules/__init__.py`, `RECOVERY_RECORD`, `BEHAVIOR_INVENTORY`, `MANIFEST_SHA256` | 17 files, 16/16 verified, git-visible |
| `docs/ORION__AUDIT__GUMAS_ENGINE_LINEAGE__v1.0__2026-08-18.md` | 11 engines pinned by SHA-256 | tracked |
| `docs/ORION__AUDIT__GUMAS_DEDUP_MANIFEST_REAUDIT__v1.0__2026-08-18.md` | 169 of 308 records wrong | tracked |
| `docs/ORION__AUDIT__GUMAS_REMOTE_SURFACE__v1.0__2026-08-18.md` | remote search surface closed | tracked |
| `docs/ORION__ADR_LITE__GUMAS_V3_ENGINE_BINDING__v1.0__2026-08-18.md` | the binding decision, evidence-labelled | tracked |
| `reports/analysis/gumas_dedup_reaudit__2026-08-18.csv` | all 308 records, both hashes, disposition | tracked |
| `reports/analysis/gumas_engine_lineage__2026-08-18.json` | machine-readable digests | tracked |
| `skills/aurora-quantum-forge-ops/scripts/build_qforge_ops_report.py` | binding-provenance guard, **applied** | tracked, own commit |

Naming follows the repo's existing `ORION__AUDIT__*` / `ORION__ADR_LITE__*`
convention, matching `docs/ORION__ADR_LITE__AURORA_PORTFOLIO_CANON_AND_ARCHIVE_DECISIONS__v1.0__2026-04-02.md`.

## What deliberately stays out of git

| Artifact | Why | Where it lives |
|---|---|---|
| Two archive witnesses (28 MB) | binaries do not belong in git; the P7 precedent records deleted originals by hash | disk + cold storage, hashes in `RECOVERY_RECORD` |
| Preservation ZIPs, branch bundle, landing kit | transient tooling and duplicates of tracked content | `recovery/` (gitignored) + cold storage |
| `projects/GUMAS_SIM_2.0/**` | excluded by `.gitignore:112`; the frozen snapshot supersedes it as the record | disk + witnesses |

Cold storage now holds **61 files / 59 MB**, manifest 58/58 verified, including a
mirror of the entire consolidation set.

## Branch strategy

The consolidation goes on **`recovery/gumas-v2-tactical-consolidation`, branched
off `origin/main`** — deliberately *not* onto
`integration/connectivity-pass-2026-08-19`, which belongs to the other agent and
already carries three commits of unrelated work. Mixing them would make both
harder to review and would couple two independent decisions.

Three commits, each independently revertible:

1. `archive(gumas): freeze the recovered v2.0 tactical package`
2. `docs(gumas): audit records for lineage, dedup re-audit, remote surface, v3 binding`
3. `feat(qforge): record which base engine produced each ops report`

Run `recovery/CONSOLIDATE__2026-08-18.sh`. It refuses to start if
`.git/index.lock` is present.

## Two repositories, cleanly separated

| Repo | What lands | Vehicle |
|---|---|---|
| `Aurora_ORIONCORE_Directory_Main` | frozen source, audit records, ADR, guard | `CONSOLIDATE__2026-08-18.sh` → PR to `main` |
| `aurora-cloudbank-symbolic` | the 130-file restoration branch + 6 forensic docs | `GUMAS_LANDING_KIT` → PR to `main` |

Nothing crosses. The Aurora repo holds the archival record; the cloudbank repo
holds the runnable restoration derived from it. Each references the other by
digest.

## Blocker

`.git/index.lock` was present at 02:29 and the connectivity-pass agent had
written `tools/`, `catalog/`, `docs/`, `Makefile`, and `.aurora/` minutes
earlier. **Confirm that agent is stopped, then clear the lock**, then run the
script. I did not remove it — a lock is another process's state.

Its three commits are already on `integration/connectivity-pass-2026-08-19` and
are not disturbed by anything here.
