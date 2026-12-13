# Worktree continuity auditor — implementation receipt

Queue: `worktree-uncommitted-sweep` (ready, either; medium). Base: c126cd5d30518cc340b3adab1c7e7cbc5b4eba2d. Scope: standalone read-only root tool, synthetic tests, this receipt. No integration hook or queue transition.

## Use

On the canonical workspace, run:

    python3 tools/worktree_continuity_audit.py

Or pass `--root <workspace>` to identify an explicitly scoped checkout. The tool reads the existing registry and enumerates Git worktrees for each local repository, including root. Remote-only, missing, identity-mismatched and prunable locations are not assumed clean. Output is a JSON observation to stdout; no automatic persistence or publication. It contains local absolute worktree paths and commit identities, not file names or contents; review/redact before exporting outside the local coordination boundary.

The output distinguishes observed dirty/clean state from unobserved state, reports zero unique commits relative to a pinned local comparison SHA (origin tracking ref preferred, otherwise local base), and highlights temporary dirty worktrees and dirty branches without unique commits. It does not establish live remote freshness, exclusive ownership, or absence of concurrent edits. A zero unique count is ancestry relative to that local baseline, not proof a branch has never had commits.

## Validation

- Python 3.12.16 / Git 2.56.1, disposable repositories only.
- `python3 -m unittest discover -s tests -p test_worktree_continuity_audit.py -v`: 5 passed.
- `python3 -m py_compile tools/worktree_continuity_audit.py tests/test_worktree_continuity_audit.py`: passed.
- Covered NUL-delimited paths, linked worktrees, tracked/untracked dirt, staged-only dirt, clean zero-unique branches, commits after baseline, missing/remote-only repos, missing baselines, prunable worktrees, registry path escape, inherited foreign Git environment, and unchanged index bytes/mtime in fixture. Git optional locks and lazy fetch disabled; no writes, fetch, claims or hooks performed.

## Coordination and remaining work

Committed queue examined; active slot null, but local ignored claims and canonical worktrees not accessible. Checked all eight open root PR filename lists and searched worktree-named branches and existing audit code; no overlapping proposed new paths found. Existing queue/registry/hook/Makefile paths left untouched. Draft branch contains only new files. Confidence high in tested fixture behavior; real workspace coverage and integration remain unverified.

Next: canonical-workspace claim check; run against actual registry and inspect unknowns; independently review the tool and wire a make target or Stop hook through existing coordination process (separate patch). Local output is advisory only; do not publish raw paths automatically or equate an observation with a lease. Queue remains open until integrated acceptance passes.
