# Lost-intent C10: branch-only work, verdicts (2026-12-23)

Plan: `reports/analysis/lost_intent_full_inventory__2026-12-12.md`, Phase 1 step 1.
The C10 branches in CloudBank were rechecked against CloudBank `main` at `81fae008`.

## Method

1. Run `git cherry origin/main <branch>`. Every branch showed unique patches, which is expected after squash merges, so this step alone decides nothing.
2. Compare file contents: for each file the branch added or modified, check whether `main` has the identical blob, a different version, or no such path.
3. Check the PR history: is the branch head the head of a merged PR (`pulls?head=`, `refs/pull/N/head`)? Does the branch have commits after that head?
4. For closed-unmerged PRs, check whether the issue the branch served was closed completed by another commit on `main`.

## Verdicts

| Branch | Evidence | Verdict |
| --- | --- | --- |
| `aurora/1161-coordination-spine-contract` | PR #1162 closed unmerged. Same docs landed in #1196 (`a598be77`); #1161 is closed completed | Superseded |
| `aurora/1161-metrics-and-bridge-skeleton` | PR #1163 closed. `BRIDGE_FIELDS.md` and `COORDINATION_METRICS.md` exist on main (later versions) | Superseded |
| `aurora/1161-readonly-metrics-collector` | PR #1164 closed. Collector landed in #1168 (`3c47e726`) | Superseded |
| `aurora/1161-metrics-tests` | PR #1165 closed. Collector and tests are on main (#1168) | Superseded |
| `codex/cloudbank-issue-1247-halo-residual-canon` | Branch head = head of merged PR #1258 | Superseded (merged) |
| `codex/cloudbank-issue-1247-halo-system-activation` | Branch head = head of merged PR #1259 | Superseded (merged) |
| `codex/cloudbank-issue-1255-src-structure-audit` | Branch head = head of merged PR #1261; all 13 files identical on main | Superseded (merged) |
| `codex/cloudbank-issue-1257-onboarding-module` | Branch head = head of merged PR #1260 | Superseded (merged) |
| `codex/cloudbank-issue-1446-gate-registry-coherence` | Branch head = head of merged PR #1487 | Superseded (merged) |
| `codex/cloudbank-issue-806-work` | PR #864 closed. The fix landed as `cfd05a43` (verify InsightLedger integrity on API startup, fixes #806). `api/aurora_api.py` calls `verify_integrity()` at startup | Superseded |
| `codex/cloudbank-issue-830-requirements-inventory` | PR #843 closed. The fix landed as #858 (`981ad26b`); #830 is closed completed | Superseded |
| `codex/cloudbank-pat-terminal-compat-2026-06-16` | Branch head = head of merged PR #1192 | Superseded (merged) |
| `codex/ga-ethics-hub-integration-2026-07-08` | Branch is an ancestor of merged PR #1193's head (0 commits after it) | Superseded (merged) |
| `codex/l2-scenario-seed-simulation-initializer` | Adapter merged in #1182. The 6 later commits (console, infra refresh, security scripts, test fixes, 2026-07-08) were carried by merged PR #1190 (2026-07-13, the same three topics), and their touched files exist on main | Superseded (merged) |
| `codex/mesh-security-lint-hardening-2026-07-22` | Branch is an ancestor of merged PR #1306's head | Superseded (merged) |
| `codex/public-readiness-debt-2026-07-29` | Branch head = head of merged PR #1386 | Superseded (merged) |
| `codex/pages-launchpad-utility` (+ salvage copy) | No PR (2026-04-08). GitHub Pages launchpad and workflow repairs. The public site has since been rebuilt for Vercel (#1818, #1831), and main's workflows are green | Rejected: superseded by the current site |
| `salvage/.../revive/narrative-validation-engine` | 22 of 25 files identical on main (`src/aurora/engines/narrative/*`, tests). The other 3 are later versions on main | Superseded (landed) |
| `salvage/.../cloudbank-reconstruct-aurora-state-2026-03-26`, `...-reconstruct-bootstrap-...`, `...-salvage-runtime-2026-03-25` | Unrelated histories (no merge base), about 1,000 files each. About 500 paths are absent from main: generated `docs/operational` reports (219), a committed `venv_opal2`, and root-level scripts. 134 of those basenames exist elsewhere on main (relocated). Sampled code that exists nowhere on main (e.g. `health_monitor.py`, `gitwiz.py`, `multi_modal_interaction_system.py`) was deleted on purpose by #379 (`b36ecc86`) and #432 (`6376290a`) | Provenance only: keep the branches, do not merge |

## Result

None of the C10 branches (24 refs, counting the `salvage/cloudbank-2026-06-10/` copies of the 806, 830 and pages-launchpad branches, which share their verdicts) holds lost intent that is missing from `main`. No archive entries or queue items are needed. The branches stay on GitHub as provenance; deleting them is a separate, optional cleanup.
