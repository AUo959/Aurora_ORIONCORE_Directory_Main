# ACE Addendum: Existing-Record Field Completion (v0.14, 2026-11-30)

Closes ORIONCORE #144. Before this slice, ACE had no executable route for a gap
in a record that already exists. Generic entity completion is new-entity-only,
and canon retrieval is read-only. A null field such as `vessel_gu_warspite.class_id`
also came back as `RETRIEVED_CANON` with value `null`.

## What changed

| Surface | Behaviour |
|---|---|
| Canon retrieval (`tools/ace/canon_resolution.py` 0.3.3) | A `null` claim is an open field, not a canonical value. The query blocks with `semantic_coverage_incomplete`, and the recovery action names `ace.capability.canonrec.complete.field` and the open record(s). |
| Field completion resolver (`ace.capability.canonrec.complete.field`) | Takes one committed CANON record under `canon/L2/entities/**`, the top-level `updates`, the `source_refs` the values come from, and a `basis`. Optional inputs: `remove_fields`, `resolve_undetermined`, `field_certainties`, `ruling_ref`. Produces a commit-ready packet, or `TRUE_CONFLICT`. |
| Field revision materializer (`ace.capability.canonrec.materialize.field_revision`) | Writes the packet as a compare-and-swap single-file CanonRec commit. The final determination is `CANON_REVISION`. |
| Code layout | `tools/ace/field_completion.py` holds the request contract (validation, conflict checks, candidate build). `tools/ace/field_completion_receipts.py` builds determination receipts. `tools/ace/field_completion_runtime.py` holds the resolve and materialize entrypoints and the preview/commit token gate. |
| Operator CLI | `python3 tools/aurora_ace_field.py compile / resolve / preview / commit` (two-phase token gate, the same as generic entities). |

## Rules

- ACE does not invent values. Every request needs `source_refs` and a `basis`.
- Identity fields (`entity_id`, `canonical_id`, `entity_kind`, `name`, `aliases`, `certainty`, naming receipts) and `*_certainty` markers cannot be edited through this route.
- A field that already holds a canonical value is never overwritten silently. Without `ruling_ref` the result is `TRUE_CONFLICT`. A field counts as canonical when it is non-null and either has no `<field>_certainty` marker or the marker is `CANON`.
- Built-in equivalent claim paths (`typical_complement` ↔ `recovered_profile.crew_complement`) are checked the same way.
- A string `*_id` value must name an existing CanonRec entity.
- The patched record must pass the Aurora Canon Reconciler validator. Each change is appended to `ace_field_revisions` with its prior value, sources, basis, ruling and, once published, the determination id and authority reference.
- Publication refuses to run if the target file or the CanonRec head changed since the determination.
