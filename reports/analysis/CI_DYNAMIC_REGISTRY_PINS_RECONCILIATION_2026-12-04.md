# CI dynamic registry pins: queue reconciliation

**Checked:** 2026-12-04  
**Queue:** `ci-dynamic-registry-pins-branch`  
**Scope:** Root CI configuration and queue state only.

## Disposition

The behavior requested by the old branch is already on main. Complete the
queue item as superseded; do not merge the old patch or delete its ref.
This does not change any registry pin or complete GUMAS integration.

- Historical [b3bb45c](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/commit/b3bb45c25e27a547d8992cfd936df4d37bb2afcf) changed only `.github/workflows/ci.yml`: use the registry as the source for both nested SHA pins and both branch names.
- At checked root [f75e2e22](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/f75e2e22ff733f61ceb1ed7ea8ecfdc76e414279/.github/workflows/ci.yml), the `registry_pins` step already does this. Both checkout refs and both local branch selections consume its outputs. Both nested checkouts retain full history.
- The historical commit is not an ancestor of this main revision; this is functional supersession, not a claim that the old commit merged.

## Verification

1. Executed the checked-in `registry_pins` workflow step in disposable
   directories using the tracked registry and again with two different
   branch names and SHA values. All four emitted values matched the input
   in both cases.
2. Parsed the workflow and verified that the two checkout refs and two
   branch selections consume those values, and that both checkouts
   specify `fetch-depth: 0`.
3. Ran the focused clone-depth and session-claim tests: 10 passed.

The full CI matrix was not run by this verification. The separate
`gh-cloudbank-1711-provenance` task stays open: moving the CloudBank pin
and verifying root-to-Unified coverage are not part of this reconciliation.
