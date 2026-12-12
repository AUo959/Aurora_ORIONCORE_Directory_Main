---
doc_type: contract
status: DRAFT (operating contract; not canon)
version: 0.1.1
date: 2026-12-11
owner_repo: AUo959/Aurora_ORIONCORE_Directory_Main
implements: tools/aurora_l1/ (resolver), tools/aurora_l1_resolve.py (CLI)
answers: ORIONCORE #182 (L1 part: how Aurora reads L1 canon sources)
rulings:
  - CanonRec DRIFT_LOG.md RULING-ACE-SCOPE-L1 (owner, 2026-12-10)
---

# Aurora's L1 Path — read contract v0.1

## Why this exists

On 2026-12-10 Travis ruled that ACE is not meant for L1: retrieval, naming
and record creation for Orion Station personnel are Aurora's prerogative
(RULING-ACE-SCOPE-L1). ACE now refuses L1 lookups with
`out_of_scope_layer` and tells the caller to "route this subject to
Aurora's L1 path" (ORIONCORE #185). Until this contract, that path did not
exist, so every L1 question dead-ended.

This contract defines the path as **retrieval with receipts**. It gives
Aurora a reader, not new authority: it does not change who decides L1 canon.

## Who decides what

| Act | Who | Where it is recorded |
| --- | --- | --- |
| Read a committed L1 fact | Aurora's L1 path (this contract) | `aurora_l1_resolution_receipt` |
| Decide a new, changed or disputed L1 fact | The owner (Travis) | CanonRec `DRIFT_LOG.md`, as a RULING-* entry with sources |
| Land a ruled L1 fact in a record | A CanonRec PR citing the ruling | CanonRec commit, then a `repo_registry.yaml` repin |
| Anything at L2 or L3 | ACE (unchanged) | ACE determination receipts |

The path never writes to CanonRec. Every receipt carries `"writes": []`.

## Sources read, in order

**Aurora's own record**, `canon/AURORA.md` (layer ALL), is read first. It
defines Aurora as Simulation Director across every layer and names the staff
registry's `aurora_core` node as Aurora's L1 seat. A lookup for "Aurora"
returns this record with the seat in `facts.l1_seat`; a lookup for
`aurora_core` returns the seat itself.

All paths are under the CanonRec checkout (`GUMAS_SIM_2.5/CanonRec` in this
workspace, pinned by `catalog/repo_registry.yaml`).

1. **Character records** — `canon/L1/characters/*.md`. Matched by
   `entity_id`, `name`, `display_name`, `aliases` and the H1 title.
2. **Station definitions** — `canon/L1/station/*.md` that carry an
   `entity_id` in front matter (for example `ORION.ROLE.PILOT`,
   `ORION.STATION.PURPOSE`). Matched by `entity_id`, name fields and the
   H1 title (and its short form before an em dash).
3. **Staff registry technical nodes** —
   `canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json`,
   `orion_station_staff_manifest.technical_nodes`. Ref form:
   `ORION.STAFF_REGISTRY.technical_nodes.<key>`. Matched by the key, the
   node label and, for labels like `Aurora (AU)`, each part. **Aurora's
   L1 seat is recorded here** (`aurora_core`). That node is evidence for
   the station core, not a full definition of Aurora, whose role reaches
   across all layers (`canon/AURORA.md`).

Reference material under `canon/L1/station/operational_library_v2_2/` and
`mesh_transcripts/` is not indexed in v0.1. It is cited by path when used.

Only committed sources are read. In a Git checkout, any staged, unstaged,
untracked or ignored change to `canon/L1` or `canon/AURORA.md` stops the lookup with
`UNCOMMITTED_L1_SOURCES` and no matches, so a receipt never cites a commit
for text that commit does not hold.

## Certainty

- A record's own `certainty` field is reported as is (`CANON`,
  `CANON_PROMOTE`, …).
- An untagged source (today: the staff registry) is reported with
  `certainty: null` and a `certainty_basis` that says so. The path does
  **not** apply ACE's L3 rule ("untagged under `canon/L3/` reads as CANON",
  #186) to L1. Whether committed-but-untagged L1 counts as CANON is an
  owner ruling, listed under open questions.

## Receipt

`record_type: aurora_l1_resolution_receipt`, `receipt_version: 0.1.0`.

| Field | Meaning |
| --- | --- |
| `receipt_id` | Deterministic: hash of the normalized query, CanonRec commit and matched refs |
| `query`, `layer` | The lookup as given; always `L1` |
| `status` | `RETRIEVED_L1` (one ref), `AMBIGUOUS_L1` (several refs), `NO_L1_RECORD`, `UNCOMMITTED_L1_SOURCES` (local changes; nothing read) |
| `canonrec_commit` | CanonRec HEAD at read time, or null outside a Git checkout |
| `matches[]` | `ref`, `kind`, `display_name`, `source_path` (CanonRec-relative), `source_sha256`, `certainty`, `certainty_basis`, `facts` |
| `writes` | Always `[]` |
| `authority`, `next_step` | What the receipt does and does not settle, and what to do next |

Receipts carry only CanonRec-relative paths, never home-folder paths.
`NO_L1_RECORD` never hands the subject back to ACE and never invites record
creation: its next step is an owner ruling.

## How to call it

```sh
python3 tools/aurora_l1_resolve.py "Aurora"
python3 tools/aurora_l1_resolve.py ORION.ENTITY.0020 --out reports/analysis/aurora_l1/<name>.json
```

Exit code 0 for `RETRIEVED_L1`, 1 for the other statuses, 2 when the
CanonRec L1 tree is missing. ACE's `out_of_scope_layer` blocker names this
command in its recovery action.

## ACE boundary changes in the same PR

- ACE's L1 guard now also indexes the staff registry technical nodes, so a
  lookup for "Aurora", "AU" or `ARCHY_BRIDGE_L1` routes out of scope
  instead of reporting `no_prior_record` and inviting an L2 duplicate.
- `ORION.STAFF_REGISTRY.technical_nodes.*` refs count as L1 refs.

## Open questions for the owner

1. **Aurora's layer and record: settled.** Aurora spans all layers and
   `aurora_core` is the L1 seat. This is standing truth that the record had
   left out, not a new ruling. It is recorded in CanonRec `canon/AURORA.md`
   (CanonRec #28).
2. **Untagged L1.** Should committed-but-untagged L1 sources read as CANON
   (mirroring #186 for L3), or stay `certainty: null` until tagged?
3. **Determination beyond retrieval.** v0.1 retrieves. Any step where
   Aurora proposes an L1 determination (for example from a transcript)
   would be a v0.2 change and needs its own review.
