# Lost Intent Inventory — 2026-12-12

Status: control-plane salvage receipt. Read-only survey. Nothing was promoted,
reopened, or implemented by this report.

- **Assigned crew (operating label, non-canon):** Olivia Nguyen, QA & Continuity
  Auditor (`ORION.ENTITY.0030`, CANON_PROMOTE). See "Crew assignment" below.
- **Tool model:** `docs/AURORA_GAMMA_INTENT_SWEEP_SPEC_v0.1.md` (ORD-1 Gamma
  Swarm pattern applied to lost-intent recovery).
- **Companion track:** Aurora's own recovery (definition from CloudBank #1065,
  the unstarted observe-decide-act-learn loop) is handled in a separate thread
  and is referenced, not repeated, here.

## Method

| Surface | What was checked | Evidence |
|---|---|---|
| Closed issues, 5 repos | `state_reason`, last comment, stale-bot message | GitHub REST, 1,989 closed issues/PRs |
| Closed-unmerged PRs | 134 human/Copilot PRs; title-similarity successor match; whether each PR's *added* files exist on `main` | `pulls/{n}/files` vs `git ls-files` |
| Fold chains | "folded into #N", "successor #N", "superseded by #N" | issue comments |
| Code wiring | `modules/*` packages with zero production importers | grep of imports outside the package and tests |
| Mocks and fallbacks | `Mock*` classes outside tests, silent fallbacks | grep plus file read |
| Queue and archive | `catalog/session_state.json` task_queue (65 items), `catalog/backlog_archive/` (26 records) | file read |
| Prior salvage receipts | `unlanded_work_audit__2026-06-10`, `salvage_docket__2026-06-12`, `archive_content_triage__2026-08-09`, CloudBank `ISSUE_1015_STALE_REPORT_CLASSIFICATION` | file read |

Limits: issue/PR bodies were compared on their first 400 characters; the
"docs fix dropped content" pattern (how #1065 was lost) was not scanned
systematically. It is unit G4 in the tool spec.

## Headline finding: an active loss mechanism

CloudBank `.github/workflows/stale-and-blocked-report.yml` runs `actions/stale`
daily: 30 days to `stale`, then **7 days to close as `not_planned`** with
"automatically archived due to inactivity". Only `blocked`, `pinned` and
`security` are exempt. GitHub search finds **41 issues and 7 PRs** closed this
way. Excluding weekly-report issues, **26 substantive issues** were closed with
no delivery check, including specs, epics and an owner decision. Nothing
archived them to `catalog/backlog_archive/`. The workflow is still running.

## Ranked inventory

Ranking: active harm first, then real capability with clear intent, then
verification-only items. Effort: S under a day, M one to three sessions,
L multi-PR program.

### Tier A — fix now

| # | Item | Evidence | Why | Effort | Needs from Travis |
|---|---|---|---|---|---|
| A1 | Stop the stale bot closing work | workflow above; 26 issues + 7 PRs | Still deleting intent daily; contradicts the "nothing is lost" backlog rule | S (one PR) | None (standing merge approval) |
| A2 | Playground still executes submitted code on the host when the Docker SDK is missing | `src/playground/sandbox.py:57` "falling back to local subprocess execution"; fix PR #1624 was stale-closed; queue `gh-cloudbank-1530` | Security gap on an authenticated but code-executing route; blocks any public demo that includes Playground | S (re-land #1624 branch) | None |
| A3 | Hosting target and access-control decision for live Aurora | #1071 (stale-closed 2026-07-23) → successor #1328 (stale-closed again) | Lost twice; this project owns the demo host choice; persistence half routed to the Aurora thread | M (decision memo + PR) | Review the recommendation |

### Tier B — real capability lost with clear intent

| # | Item | Evidence | Why | Effort | Needs from Travis |
|---|---|---|---|---|---|
| B1 | Salvage/continuity epic #1369 children never built: #1368 object identity + alias registry, #1370 entity/anchor normalization, #1371 sourced interpretive memory, #1372 symbolic UX profile, #1373 typed command contracts, #1374 capsule export/restore/rollback receipts, #1378 replay + selective inheritance, #1379 relay sync | All stale-closed 2026-09-23/24. Delivered siblings: #1375 → #1382, #1376/#1377 → #1381. #1380 survives as queue `gh-cloudbank-1380` | The continuity substrate that #1526 builds on | L | Which two to revive first |
| B2 | Corpus archaeology follow-on phases (cross-platform adapters, work-queue adapter) | #1526 Phase 1 merged (#1533, #1536); phases 2-5 never started; queue `gh-cloudbank-1526` | This is the extraction engine the Gamma sweep feeds | M | None |
| B3 | ARC chain import/enhancer | 8 parallel PRs #153-#163 (2025-09-24), none landed; no ARC code on `main` | Repeated intent, zero delivery | S-M | Is ARC still wanted? |
| B4 | Probabilistic Query Nexus | PRs #97, #142 (design doc + modules), never landed | Designed capability absent from `main` | M | Still wanted? |
| B5 | GPT-6 model-role adoption | #1610, #1625, spike PR #1634 all stale-closed; ORIONCORE #90 work order in queue | Aurora LLM program T1 input | M | Route via LLM steward (no training implied) |
| B6 | OPAL2 post-2.1 roadmap | #1304 stale-closed | Portability/trust/scale plan with no successor | M | Priority call |
| B7 | Eight unwired modules | `agents`, `compatibility`, `continuity`, `field_state_manager`, `instance_bridge`, `narrative_river`, `patchweaver`, `relays` have zero production importers | Code exists but nothing runs it (same failure shape as Aurora's loop) | M (audit: wire, gate, or deprecate) | None |
| B8 | `OrganizationalIntelligence` | `modules/hr_system/api/hr_routes.py:172` imports a module that does not exist; route returns a degraded response | Open since the #1015 Missing Reference Ledger seed | S-M | None |
| B9 | Plug-in constellation reconciliation | PR #1622 stale-closed; queue `plugin-constellation-peer-review-20260930` still points at it | Orphaned queue item | S | None |

### Tier C — tracked but dormant (not lost, parked)

| # | Item | Evidence | Next step |
|---|---|---|---|
| C1 | 19 `gh-*` queue items from the 2026-11-27 archive | `catalog/backlog_archive/manifest.json` | Rank into the program queue, not just store |
| C2 | Canon parked at STAGING with no next step, including `SPEC__SALVAGE_OPERATIONS__v0_1_0.md` (since 2026-06) and `staging_2026-04` packets | CanonRec `canon/L1/station/` | ACE run on the Mac (L1 routes to Aurora) |
| C3 | 193 archive blobs never examined | `archive_content_triage__2026-08-09.md` | Queue `archive-content-triage-450` |
| C4 | March 2026 pre-reset rescue lineage (~16 commits) and never-PR'd branches | `unlanded_work_audit__2026-06-10.md` | Re-run `git cherry` sweep (unit G2) |
| C5 | `canon_superseded_names.py` built but not wired into a gate | queue `superseded-name-check-wiring` | Wire or close with evidence |

### Verified delivered (no action, recorded so they are not re-chased)

| Item | Successor evidence |
|---|---|
| AuroraOS #3/#4/#5 (closed without comment) | `src/symbolic/{seal,drift,manifest,glyphcard,export-guard}.ts`, `beaconReinforcement.ts` on `main` |
| CloudBank #1329 model-catalog drift | merged #1408 |
| L1 population #1449/#1452/#1454/#1455 | partly by merged #1461 (residual to verify) |
| #613-#615 hardcoded `ethical_verified`/`success=True` | no hardcoded values remain in non-test code |
| #529 MockARCHY | no `MockARCHY` remains |
| #1124 QGIA as L2 signal source | `docs/architecture/QGIA_SIM_BRIDGE.md` |
| ORIONCORE #68, #4, #7, #168; CanonRec #22 | superseded per closing comments |
| quantum-en #11-#13 | `scripts/check-lockfile-drift.mjs` on `main` |

## Crew assignment

Picked from committed CanonRec L1 canon only. This is a non-canon operating
label, like Julian Markov on the weekly secret scan; it creates no canon fact.

| Candidate | Canon record | Fit |
|---|---|---|
| **Olivia Nguyen** (chosen) | `ORION.ENTITY.0030`, QA & Continuity Auditor: "audits quality and continuity... regression prevention" | Lost intent is a continuity regression; she owns the audit role |
| Carmen Rivas | `ORION.ENTITY.0005`, Simulation Binding Specialist; the technical addendum also names her Gamma Swarm lead technician | Natural operator of the Gamma-pattern tool. Note: role differs between the entity record and the addendum |
| Alex Thorne | `ORION.ENTITY.0001`, Commander; manages continuity seals | Too senior for a standing sweep |

## Gamma Swarm reference

"Gamma Swarm" is ORD-1, Orion Station's maintenance drone swarm (crew manifest
§12: hull repair, diagnostics; coordinated by the OPPY Swarm Kernel with Aurora
Sub-Node J "Janus" as ethics oversight; units hold for human confirmation
before repair). The tool spec models lost-intent recovery on that pattern. A
recovered prototype (`ord_drone_fleet_v1.0.py`) recasts Gamma Swarm as response
sanitization; that version diverges from canon (CanonRec `DRIFT_LOG.md`) and
was not used.
