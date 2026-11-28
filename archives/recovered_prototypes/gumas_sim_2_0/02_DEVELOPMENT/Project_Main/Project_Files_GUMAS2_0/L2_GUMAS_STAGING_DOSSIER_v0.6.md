---
document_id: L2-GUMAS-STAGING-DOSSIER
document_type: STAGING_DOSSIER
primacy: EDITORIAL
layer: L2
version: v0.6
date: 2026-01-31
design_signature: "Built for consistency, clarity, and care."
purpose: "Editorial + decision workspace. Feeds L2-GUMAS-RUNTIME-REF via CANON_PROMOTE export."
feeds: L2-GUMAS-RUNTIME-REF
last_sync: "2026-01-31T09:00:00-05:00"
sync_rule: "Entries tagged CANON_PROMOTE are promoted on export; everything else remains revisable."
---

# L2 Staging Dossier (GUMAS)

## What this is

This is the **editorial control room** for L2. It exists so we can iterate without accidental retcons, and then promote only the pieces we *mean* to lock.

## Document Relationship

| Document | Role | When to Use |
|---|---|---|
| `L2-GUMAS-STAGING-DOSSIER` | Editorial workspace | Design iteration, canon promotion decisions, narrative development |
| `L2-GUMAS-RUNTIME-REF` | Runtime reference | Engine queries, programmatic entity lookup, parametric runs |

**Sync Protocol:** Mark items `CANON_PROMOTE` → export → runtime packet upgrades those items to `CANON`.

## Certainty Tags

```json
[
  {
    "tag": "CANON",
    "meaning": "Confirmed and locked for continuity."
  },
  {
    "tag": "CANON_PROMOTE",
    "meaning": "Explicitly approved for promotion to CANON on import."
  },
  {
    "tag": "LOCKED_POSITION",
    "meaning": "Placement frozen; attributes/relationships may evolve. Use for map-critical entities."
  },
  {
    "tag": "PLACED",
    "meaning": "Placed in current L2 map layout, but revisable unless CANON/LOCKED_POSITION."
  },
  {
    "tag": "STAGING",
    "meaning": "Usable, but may be revised without being considered a retcon."
  },
  {
    "tag": "UNCONFIRMED",
    "meaning": "Mentioned/implied, but not validated by a source-of-truth artifact."
  },
  {
    "tag": "LEGEND_CONTESTED",
    "meaning": "In-universe rumor, myth, propaganda, or disputed account."
  },
  {
    "tag": "APPROX",
    "meaning": "Approximate quantity/date/extent; usable but not precise."
  }
]
```

## Controlled Ambiguity List (keep uncertainty *contained*)

- AI personhood: tool → citizen → sovereign (legal spectrum)
- Macro-economy: scarcity / managed scarcity / post-scarcity (varies by region)
- Travel topology: lane density, choke points, and constraints on trade + war

## Glossary (anti-drift)

- **entity_kind**: what the thing is (location, ship, anomaly, facility, domain)
- **subtype**: which kind (system, planet, region, station…)
- **canonical_id**: stable engine key
- **aliases**: prior labels that should resolve to canonical_id

---

## Patch Queue (editorial tracking)

```json
{
  "pr_id": "PR-L2-2026-0129-001",
  "queue": [
    {
      "patch_id": "L2-P0-001",
      "title": "YAML frontmatter + primacy designation",
      "status": "DONE",
      "notes": "Implemented in v0.4 runtime and v0.6 staging."
    },
    {
      "patch_id": "L2-P0-002",
      "title": "Cross-reference section in both L2 docs",
      "status": "DONE",
      "notes": "Added Document Relationship + Sync Protocol to both new files."
    },
    {
      "patch_id": "L2-P1-010",
      "title": "Normalize entity schema: entity_kind + subtype + canonical_id",
      "status": "PARTIAL",
      "notes": "canonical_id/subtype introduced in Master Location Table; full Draft-07 schema still pending."
    },
    {
      "patch_id": "L2-P1-011",
      "title": "Add LOCKED_POSITION certainty tag",
      "status": "DONE",
      "notes": "Included in certainty tags and used for map-critical systems."
    },
    {
      "patch_id": "L2-P1-012",
      "title": "Migration script for legacy Master Location Table",
      "status": "PENDING",
      "notes": "Convert legacy entries + alias map into stable canonical_id/subtype. Add tests + rollback."
    },
    {
      "patch_id": "L2-P1-020",
      "title": "Function registry for mechanic function_refs",
      "status": "DONE",
      "notes": "Added minimal function_registry with callable stubs."
    },
    {
      "patch_id": "L2-P1-030",
      "title": "Terminology glossary",
      "status": "DONE",
      "notes": "Added glossary in both docs."
    },
    {
      "patch_id": "L2-P1-040",
      "title": "Testing + rollback procedures",
      "status": "PENDING",
      "notes": "Schema validation, migration tests, function registry tests, rollback plan."
    }
  ]
}
```

---

## Canon Promotion Queue (empty by default)

```json
{
  "canon_promote": {
    "polities": [],
    "characters": [],
    "ships": [],
    "locations": [],
    "mechanics": []
  }
}
```

## Map Reconciliation: Immediate Fix List

- Normalize Zyphari system ID prefix (`ZY-TRADE-01` vs `ZYP-TRADE-01`)
- Confirm whether legacy IDs (`AI-FRINGE-01`, `VEL-PRI-03`, `VEL-EDGE-01`) are true distinct systems or just old labels
- Add full detail blocks for `AI-CORE-01` and `OUTER-01` into the source-of-truth map (or explicitly mark them as non-placed)

## Where the “attached ship registry” lives now

- The full ship registry is embedded in **Appendix A** of `L2-GUMAS-RUNTIME-REF` (and preserved as its own file `L2_GUMAS_SHIP_REGISTRY_v1.0.md`).

## Operational Reminder

When the engine asks “who is where, with what assets, and why,” the runtime packet should answer via:

- Master Location Table
- Moving Entity Index (ships are moving locations)
- Claim Ledger (evidence + contradictions)

---

## File Index (local artifacts)

- Map source-of-truth: `gumas_l_2_galactic_map_source_of_truth.md`
- Location index: `l_2_physical_locations_index_deduplicated_draft_v_1.md`
- Narrative galaxy packet: `GUMAS_Physical_Galaxy_Packet_v0.1.md`
- Ship registry: `L2_GUMAS_SHIP_REGISTRY_v1.0.md`
- Naming constraints: `GUMAS_NAMING_PROTOCOL_v0.1.md`
