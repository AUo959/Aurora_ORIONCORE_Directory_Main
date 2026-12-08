# cloudbank-quantum-en#33: feat(ui): add a Canon Operations review workspace

- URL: https://github.com/AUo959/cloudbank-quantum-en/issues/33
- State at archive: open
- Author: AUo959
- Created: 2026-07-28T02:20:01Z
- Updated: 2026-11-27T06:07:21Z
- Labels: none
- Milestone: none

## Linked pull requests (head SHA at archive time)

- cloudbank-quantum-en#44 — Add the read-only Canon Operations review workspace — merged — `codex/canon-operations-review-workspace` @ `b7eb900d21c4dde4ceee673a808c477e18c24499` (merge commit `009d813fa41a131b143f37227bfdc1972a97a3b3`)

## Branches named in the issue

- none

## Remaining scope at archive time

PR #44 delivered suggested-sequencing step 1 (read-only fixture viewer). Still open per the issue's own checklist:
live CanonQuery integration, staging/approval actions, scenario comparison and outcome attachment, promotion-review request
surface, duplicate-submission handling, receipt-mismatch/stale-state errors, and full keyboard/accessibility coverage of the
review path. Upstream dependency: ORIONCORE #48 read bridge (available) and AuroraOS #10.

## Original body

## Parent

Part of `AUo959/Aurora_ORIONCORE_Directory_Main#47` — Aurora Canon Operations Bridge.

Depends on:

- `AUo959/CanonRec#5` — canonical query, mutation, and receipt contracts.
- `AUo959/Aurora_ORIONCORE_Directory_Main#48` — ground-segment bridge service.

## Purpose

Turn CloudBank's separate Forecast, Simulation, Knowledge, Network, and Aurora surfaces into one evidence-bearing review workflow for Canon Operations.

CloudBank is a projection and interaction client. It must not become a canonical database, write directly to CanonRec, or perform promotion.

## Workspace model

Add a Canon Operations workspace that can display one linked analytical chain:

- QGIA forecast and evidence references;
- L1 mediation/approval record;
- CanonRec staging claims and certainty states;
- approved scenario seed;
- GUMAS run receipt and output inventory;
- Station Chronicle operational atom;
- outcome and calibration records;
- reconciliation recommendation and promotion-review status.

## Required views

### Chain timeline

Show every transition in order with actor, layer, status, timestamp, source ref, and receipt hash.

### Evidence and provenance

Allow the operator to inspect source paths, pinned refs, hashes, assumptions, unknowns, and supersession links.

### Scenario comparison

Compare approved branches and deterministic run results without presenting simulation outputs as facts.

### Review panel

Permit authorized users to:

- approve, reject, or partially approve QGIA-to-scenario translation;
- submit a staging request;
- request simulation execution;
- attach an outcome;
- request CanonRec promotion review.

Every action must call the bridge and display the resulting receipt. No direct Git or CanonRec write is permitted.

## Truth labeling

The interface must visibly distinguish:

- `CANON`;
- `CANON_PROMOTE` recommendation;
- `STAGING`;
- `UNCONFIRMED`;
- `OPERATIONAL` chronicle event;
- simulation instance output;
- `ASSUMPTION` and `UNKNOWN` evidence statuses;
- superseded records.

Do not infer one state from visual placement, color, or navigation context alone.

## Acceptance criteria

- [ ] The workspace renders a pinned vertical-slice fixture end to end.
- [x] Every factual record exposes its source path/ref and receipt hash.
- [x] Simulation output is never labeled canonical unless CanonRec reports `CANON`.
- [x] Review actions are disabled when authorization or prerequisite receipts are missing.
- [ ] Duplicate submission surfaces the existing request rather than creating another.
- [ ] Receipt mismatch and stale-state errors are presented clearly.
- [x] The existing local/random forecast demonstration is not used as evidence in this workflow.
- [x] The UI remains useful in read-only mode when the bridge is unavailable for writes.
- [ ] Accessibility and keyboard navigation cover the complete review path.

## Verified read-only workspace

[PR #44](https://github.com/AUo959/cloudbank-quantum-en/pull/44) added the linked evidence timeline, source and receipt inspector, replay table, and local snapshot import. Browser checks verified keyboard selection, valid and invalid imports, and a 390 px layout. The included synthetic fixture contains one approved run. Live queries and authenticated review actions remain in scope.

## Non-goals

- Replacing the existing top-level views immediately.
- Implementing CanonRec reconciliation logic in TypeScript.
- Direct promotion or repository mutation.
- Creating another registry or Chronicle store.

## Suggested sequencing

1. Read-only fixture viewer.
2. Live CanonQuery integration.
3. Staging and approval actions.
4. Scenario comparison and outcome attachment.
5. Promotion-review request surface.

## Comments

- none
