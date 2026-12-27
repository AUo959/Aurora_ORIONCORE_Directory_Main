# Gamma Intent Sweep — Tool Model v0.1

Status: DRAFT design. Slice S1 (G1-G3) implemented in `tools/aurora_intent_salvage_sweep.py` (2026-12-12); later slices are design only.
Operating label: Olivia Nguyen (QA & Continuity Auditor), non-canon.
First run: `reports/analysis/lost_intent_inventory__2026-12-12.md`.

## Purpose

Find intended work that was lost (specified, designed, approved, or partly
built, then dropped without delivery) and extract it as reviewable recovery
candidates. It extends two existing surfaces rather than replacing them:

| Existing surface | What it covers | Gap this tool fills |
|---|---|---|
| `tools/aurora_salvage_scan.py` + `SPEC__SALVAGE_OPERATIONS` | Files on disk that never reached a registered repo | Intent lost *inside* GitHub: closed issues, orphaned PRs, unwired code |
| CloudBank `tools/salvage/corpus_archaeology*.py` (#1526 Phase 1) | Analysis of a prepared corpus: claims, lineage, relationships, ranking | Its planned Phase 4 adapters for issue/PR/Git history were never built |

## The Gamma Swarm pattern

ORD-1 Gamma Swarm (L1 canon, crew manifest §12) is a swarm of micro-units that
scan hull sections, detect microfractures, report to the OPPY Swarm Kernel for
prioritization, pass Janus ethics oversight, and hold for human confirmation
before any repair. The tool maps one to one:

| Gamma Swarm | Tool |
|---|---|
| Micro-unit scanning one hull section | Scan unit G1-G8, each a narrow deterministic adapter |
| Microfracture | Lost-intent signal (closure without delivery, orphaned code) |
| OPPY Swarm Kernel | Merge, dedupe, successor resolution, explainable ranking |
| Janus ethics oversight | Read-only gate, secret/personal-content scrub, preservation presumption |
| "Awaiting human confirmation" | Proposals only; queue writes need a reviewed `session_state_io add-pending` |
| Hull section restored | Candidate resolved as delivered, revived, or rejected with evidence |

## Scan units

| Unit | Hull section | Signal | Successor check |
|---|---|---|---|
| G1 Stale closure | Issues/PRs | Closed by bot or with "automatically archived"; `not_planned` with no comment | Merged PR referencing it; queue item |
| G2 Orphan PR | Closed-unmerged PRs | Added files absent from default branch | "superseded by #N"; title similarity ≥ 0.4; `git cherry` patch equivalence |
| G3 Fold chain | Issue comments | "folded into / successor / superseded by #N" | Follow to the terminal item; flag a terminal closed without delivery |
| G4 Docs drop | Issues closed by docs-only PRs | Feature/spec issue closed by a PR touching only `docs/` (the #1065 pattern) | Content diff: removed sections with no new home |
| G5 Unwired code | Modules and routes | Package with zero production importers; router never mounted | Entry-point scripts, CLI registration |
| G6 Mock and stub | Runtime code | `Mock*` outside tests, silent fallbacks, hardcoded success, `NotImplementedError` | Real implementation behind a flag |
| G7 Spec without code | Docs and specs | Referenced path or symbol does not exist (Missing Reference Ledger) | Renamed target |
| G8 Dormancy | Queue, archive, canon | Queue item `ready` past review date; STAGING with no next step | Recent activity |

Each unit emits sources in the CloudBank `corpus_archaeology_input` schema
(`source_type` issue / pull_request / code / document; `content_access`
`metadata_only` unless the content is public and scrubbed).

## Kernel

1. Merge unit outputs; key by repo + number or repo + path.
2. Resolve successors (G2/G3 checks). A successor counts only if it preserves the
   capability, per #1526.
3. Classify with both existing vocabularies:
   - salvage ladder: registered, cargo, beacon, derelict, debris;
   - #1526 relationship: successor, superseded, lost_in_transition, orphaned,
     dormant, uncertain.
4. Rank with explainable components: harm (security, active loss), intent
   strength (spec length, owner-authored, approvals), repetition (parallel
   attempts), dependency count, implementation gap, age.
5. Emit `reports/analysis/intent_salvage_report_latest.{json,md}`.

## Janus gate (hard rules)

- Read-only against GitHub and every repo. No reopening, commenting, or labeling.
- Absence of implementation is not evidence of rejection (#1526 preservation
  presumption). Default disposition is `investigate`.
- Never copy secrets or personal material into public reports. Flag by location only.
- No canon promotion; L1 findings route to Aurora, canon work to ACE.
- Deterministic output for fixed inputs.

## Placement

- Root `tools/aurora_intent_salvage_sweep.py` (control plane reads GitHub, as
  `aurora_salvage_scan.py` reads the workspace).
- The report file is the only coupling to CloudBank; CloudBank's corpus
  archaeology and `SalvageSensor` consume it. Code never crosses the boundary.
- Cadence: weekly, after the CSO secret scan; plus on demand.

## Delivery slices

| Slice | Content | Effort |
|---|---|---|
| S1 | G1 + G2 + G3 with fixtures; JSON/MD report | M |
| S2 | G5 + G6 + G7 static scans | M |
| S3 | G4 docs-drop diffing; G8 dormancy | M |
| S4 | Corpus archaeology input emitter + work-queue projection (review-gated) | S |

## Open questions

1. Should G1 also archive each stale-closed item into `catalog/backlog_archive/`
   automatically, or only list it?
2. Whether Rivas (Gamma Swarm lead technician in the technical addendum) should
   carry the tool operator label alongside Nguyen as audit owner.
