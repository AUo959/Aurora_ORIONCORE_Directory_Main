# Lost Intent — Full Inventory and Implementation Plan — 2026-12-12

Status: control-plane salvage receipt plus plan. Supersedes the ranking in
`lost_intent_inventory__2026-12-12.md` (that file keeps the method and the
Gamma tool model). Operating label: Olivia Nguyen, QA & Continuity Auditor
(non-canon). Machine-readable rows: `lost_intent_full_inventory__2026-12-12.json`.

## What was done on 2026-12-12

| Step | Result |
|---|---|
| Stop the loss | CloudBank #1785 merged (`e23fa74`): the stale bot labels but never closes |
| Full pull | 643 items: every closed issue and every closed-unmerged non-Dependabot PR in CloudBank, ORIONCORE, CanonRec, AuroraOS, cloudbank-quantum-en (weekly-report issues excluded). Bodies, comments, timelines, PR file lists |
| Classification | Each item checked against current `main`: delivering PR, successor or fold chain followed to its end, PR-added files present on `main` |
| Disk check | Travis's `~/dev/cb-review/cb` CloudBank clone: every branch with unique commits still exists on GitHub except two (below). GitHub keeps every closed PR's code at `refs/pull/N/head` |
| Restore | Reopened 24 stale-closed CloudBank issues and 3 PRs (listed in Phase 0) |

## Classification (643 items)

| Disposition | Issues | PRs | Meaning |
|---|---|---|---|
| Delivered (merged PR linked, or PR files on `main`) | 277 | 32 | Done; recorded so it is not chased again |
| Superseded / folded, end of chain delivered | 12 | 23 | Done elsewhere |
| Duplicate | 78 | — | Mostly the April 2026 P0 review batch (one bug filed up to 8 times), plus items moved to the root queue as `gh-*` (tracked, dormant). P0 fixes spot-verified on `main`: subroutine auth, persistence, operator order, hardcoded ethics flags |
| **Lost: stale-closed** | 45 (+12 folded into them) | 9 | Closed by or after the bot. Restored today: 24 issues, 3 PRs. The rest were moved to the queue earlier, verified delivered, or obsolete |
| **Lost: closed unmerged, no successor** | — | 82 | Code on GitHub refs; no equivalent on `main` |
| Lost: not-planned or completed with no delivery evidence | 47 | — | Mostly the P0 duplicates (fixed) and 2025 Copilot-era noise |
| Empty PRs | — | 8 | Nothing to recover |

Confidence: an issue counted as "delivered" because a merged PR cross-references
it can be a false positive (a mention is not delivery). Phase 1 rechecks those.

## Capability clusters (what was actually lost)

| ID | Capability | Evidence (CloudBank unless noted) | State on `main` |
|---|---|---|---|
| C1 | Continuity and preservation substrate | #1369 epic; #1368 object identity + alias registry, #1370 entity/anchor normalization, #1371 sourced interpretive memory, #1372 symbolic UX profile, #1373 typed command contracts, #1374 capsule export/restore/rollback receipts, #1378 replay + selective inheritance, #1379 relay sync; queue `gh-cloudbank-1380` (trust/consent), `gh-cloudbank-1526` phases 2-5 | Only #1375 (#1382) and #1376/#1377 (#1381) landed |
| C2 | Live operation and safety | #1328 hosting + access-control decision (successor of #1071); PR #1624 Playground fail-closed; PR #1622 plug-in constellation docs | Playground still falls back to host `subprocess` (`src/playground/sandbox.py:57`) |
| C3 | Model routing (Aurora LLM T1) | #1610 GPT-6 roles, #1625 Sol multi-agent prototype, PR #1634 read-only spike; ORIONCORE queue `gh-orioncore-90`, `gh-orioncore-95` | Absent |
| C4 | L1 population and runtime | #1449, #1452, #1454, #1455 | Partly by #1461; residual unverified. L1 belongs to Aurora: routed to the Aurora thread |
| C5 | QGIA integration | #1231 (folds #1110-#1118, #1141), #1383 mediated forecasts to CanonRec staging; branches `codex/cloudbank-issue-1231-qgia-axiom-reconcile` (4 unique commits), `...-qgia-docs-surface` (3) | Bridge doc exists; packages, axiom reconcile and forecast submission absent |
| C6 | Simulation layer canonicalization | #1234 (folds #1132-#1136) | Absent |
| C7 | Nexus phases 9-11 | #1066, #1067, #1068: decision briefs written 2026-07-17, never executed | Absent |
| C8 | OPAL2 roadmap | #1304; queue `gh-cloudbank-1459` (Sherlock/Watson product) | Absent |
| C9 | Correctness bug | #567: `detect_drift` still appends to and pops `baseline.moving_window` (`src/monitoring/drift_detector.py:208`) | Still present |
| C10 | Branch-only work, never PR'd or closed | Unique commits on: `aurora/1161-*` (coordination spine, metrics collector, 4 branches), `codex/cloudbank-issue-1247-halo-system-activation`, `...-1257-onboarding-module`, `...-1446-gate-registry-coherence`, `...-1255-src-structure-audit`, `codex/l2-scenario-seed-simulation-initializer`, `salvage/.../revive/narrative-validation-engine`, `codex/cloudbank-pat-terminal-compat`, `codex/public-readiness-debt`, `codex/ga-ethics-hub-integration`, `codex/mesh-security-lint-hardening`, `...-806-work` (InsightLedger startup integrity), `...-830-requirements-inventory`, `codex/pages-launchpad-utility`, March 2026 rescue lineage (`reconstruct-aurora-state`, `reconstruct-bootstrap`, `salvage-runtime`) | Unique vs the 2026-11-28 `main`; recheck against current `main` |
| C11 | Disk-only branches (Travis's Mac only) | `claude/connector-sse-dns-rebinding-guard` (4 commits, connector security), `codex/cloudbank-issue-1329-catalog-routing-alerts` (3 commits) | Not on GitHub |
| C12 | 2025 attempts never landed | ARC chain import/enhancer (8 PRs #153-#163), Probabilistic Query Nexus (#97, #142), Smart Sync loop prevention (#56, #57), zero-dependency native cores (#52, #54, #127, #129), MRM persistence (#510), Quantum Forge / Vector Gen v2 docs (#338, #339), CONSTELLINK relay CLI (#414), refined Opal2 core (#43), legacy crypto removal (#157, #158), multivector decimals (#159), command-before-ethics validation (#107) | Mixed: native VSA and Quantum Forge modules exist; ARC and PQN absent |
| C13 | Queue automation that never merged | 20 weekly `aurora(queue): auto-ingest` / `record gate escalation` bot PRs (#1515-#1664) closed unmerged | Queue ingest output never reaches `main` |
| C14 | Disk archives | 193 unexamined archive blobs (`archive_content_triage__2026-08-09`), `recovery/` GUMAS lineage kits, `intake/` | Existing queue items |

## Implementation plan

Order: safety first, then the tooling that keeps this inventory honest, then
capability programs by dependency. Effort: S under a day, M one to three
sessions, L multi-PR program.

### Phase 0 — Stop the loss and restore (done 2026-12-12)

- #1785 merged. Reopened issues #567, #1066, #1067, #1068, #1231, #1234, #1304,
  #1328, #1368-#1374, #1378, #1379, #1383, #1449, #1452, #1454, #1455, #1610,
  #1625; PRs #1622, #1624, #1634.

### Phase 1 — Recovery harness (M)

1. Recheck every C10 branch with `git cherry` against current `main`; for each
   one, write a verdict (merge, port, superseded, reject with evidence).
2. Archive each lost item verbatim into `catalog/backlog_archive/` with a queue
   item, using the 2026-11-27 format (ORIONCORE #128).
3. Recover the two C11 branches from the Mac (push from a Remote Control session).
4. Build Gamma sweep slice S1 (queue `lost-intent-gamma-sweep-s1`) so this
   inventory regenerates weekly instead of by hand.

### Phase 2 — Safety and live operation (S each)

| Item | Action |
|---|---|
| #1624 / #1530 | Rebase the reopened PR onto `main`, finish health reporting, merge |
| #567 | Copy the baseline window before mutation; regression test |
| #1328 | Decision memo: hosting target + access posture (this project owns the demo host) |
| #1622 | Rebase and merge plug-in constellation docs; close the orphan queue item |

### Phase 3 — Continuity substrate (L)

Dependency order: #1368 identity/alias → #1370 normalization → #1374 capsule
export/restore/rollback → #1380 trust/consent gate → #1371 sourced memory → #1378
replay/inheritance → #1379 relay → #1373 typed commands → #1372 UX profile. Phase 4
of #1526 (issue/PR/Git adapters) lands alongside, fed by the Gamma sweep. Overlap
check with the Aurora thread before each slice.

### Phase 4 — Integration tracks (M each)

- C5 QGIA: land the two unique-commit #1231 branches, then #1383 forecast
  submission (routes through ACE for anything entering CanonRec).
- C6 simulation canonicalization (#1234).
- C7 execute the existing #1066-#1068 decision briefs.
- C8 OPAL2 roadmap (#1304) with Sherlock/Watson (`gh-cloudbank-1459`).

### Phase 5 — Routed tracks

- C3 model routing through the Aurora LLM steward (no training implied).
- C4 L1 residuals to the Aurora thread.

### Phase 6 — 2025 backlog triage (M)

For each C12 capability: revive, port, or reject with evidence. ARC chain and
the Probabilistic Query Nexus need Travis to confirm they are still wanted.

### Phase 7 — Queue automation (S)

Find why the weekly queue ingest PRs never merge (C13) and fix the merge path.

## Needs from Travis

| Item | Ask |
|---|---|
| C11 | OK to push the two disk-only branches from the Mac |
| C12 | Are ARC chain and the Probabilistic Query Nexus still wanted |
| #1328 | Review the hosting recommendation when written |
