# PATCH NOTES — ORION.PROJ.NARRLINT.0001 (v0.1.2)

Date: 2026-02-07 (UTC-05)
Scope: Convert “hooks” into an explicit metadata contract for recap structure + traceability.

## Applied Changes
- Added **Data Models** for the recap contract:
  - `story_nodes` (stakes + decisions) for MODE_RECAP
  - `trace_map` linking each Story Track sentence to ≥1 event ID and/or state delta
  - `StateDelta` structure for measurable changes suitable for replay and audit
- Tightened NarrativeLinter interface notes to treat `event_ledger_id`, `paired_output_id`, `story_nodes`, and `trace_map` as first-class inputs for MODE_RECAP.
- Added success metrics for:
  - traceability coverage (sentence→event/state mapping)
  - story-graph completeness (stakes + decisions present)

## Notes / Risks
- `LINT-NARR-006` remains **warn/annotate** until story_nodes adoption stabilizes and we can measure false positives.
- Traceability is only as good as the event ledger IDs; if ledger IDs drift or get regenerated, audit trails must preserve mapping tables.

Built for consistency, clarity, and care.
