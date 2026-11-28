---
title: GUMAS Naming Systems Bible
docid: L2.SYS.NAMING.BIBLE.0001
doctype: reference
version: 1.0.0
lastupdated: 2026-02-09
authority: draft
layer: L2
domain: systems
tags:
  - naming
  - linguistics
  - simulation
  - ssot
  - collision-avoidance
summary: >
  Engine-ready naming doctrine for GUMAS. Defines faction naming profiles,
  in-tick name resolution, collision/cadence safeguards, address-form rendering,
  and contact-drift modifiers so names emerge as part of simulated history.
relateddocs:
  - GUMAS_NAMING_PROTOCOL_v0.1
  - L2_GUMAS_ENGINE__API_REFERENCE__v1.1 (Naming Integrated)
---

# GUMAS Naming Systems Bible (v1.0.0)

## Purpose
Names in GUMAS are **observations produced by the simulation**, not decorative text.  
This bible makes that operational: it specifies how the engine **mints**, **renders**, **audits**, and **evolves** names under constraints.

## Scope
Applies to any new entity that becomes **socially referable** in-world:
- persons (officials, operatives, civilians)
- places (systems, stations, ports, spindles, districts)
- assets (ships, drones, platforms)
- institutions (treaties, committees, operations, programs)

---

## Principles
1) **Names are data structures.** They carry cultural and political meaning.  
2) **Names are generated in-tick.** A simulation step is incomplete until new referents have names or officially-valid interim designators.  
3) **Collision avoidance is multi-layered.** Prevent exact duplicates *and* pattern-family overuse (the “Kestrel failure mode”).  
4) **Rendering depends on context.** Logs, dialogue, formal decrees, and field comms surface different name forms.  
5) **Contact changes language.** Trade, conquest, diaspora, and diplomacy introduce drift that the engine can model.

---

## Engine Interfaces

### A) NameService (required)
A deterministic service called during the engine tick (Phase 6.5).

**Core functions**
- `resolve_name(entity_ref, context) -> NameBundle`
- `check_collision(candidate, entity_type, locale_scope) -> CollisionResult`
- `register_name(name_bundle) -> None`

### B) NameRegistry (required)
Persistent state container. Must survive exports and diffs.

**Minimum fields**
- `canonical_index`: map canonical string -> `{entity_id, entity_type, faction, minted_at_turn}`
- `aliases_index`: map alias string -> canonical string
- `token_stats`: rolling counts for stems/roots and semantic families
- `cadence_stats`: rolling counts for cadence fingerprints (syllable patterns, punctuation, hyphen rate)
- `cooldown_list`: stems/families on cooldown with expiry criteria

### C) NamingAuditLog (required)
Per-tick emitted log entries:
- accepted name bundle
- rejected candidates (bounded list)
- collision checks and reasons
- diversity constraints triggered

---

## NameBundle Schema (engine output)

A `NameBundle` is the atomic output of naming resolution.

```json
{
  "entity_id": "string",
  "entity_type": "person|place|ship|treaty|org|operation|asset",
  "faction": "string",
  "locale_scope": "system|sector|union|galaxy",
  "canonical_name": "string",
  "aliases": ["string"],
  "rendering": {
    "display_name": "string",
    "formal_name": "string",
    "operational_name": "string",
    "address_forms": {
      "formal": "string",
      "neutral": "string",
      "intimate": "string",
      "derogatory": "string"
    }
  },
  "signature": {
    "register": "formal|neutral|callsign|ceremonial",
    "origin": "core|colony|border|diaspora|unknown",
    "status": "civil|military|guild|elite|outlaw|clerical|mixed",
    "language_style": "string",
    "romanization": "string|null",
    "tokens_used": ["string"],
    "cadence_fingerprint": "string",
    "notes": "string"
  },
  "provenance": {
    "method": "ssot_hit|minted|interim_designator",
    "ssot_source": "string|null",
    "minted_at_turn": "int",
    "seed": "string"
  }
}
```

---

## Naming Profiles (Faction Naming Physics)

A **Naming Profile** defines bounded diversity for a faction or subculture.

### Profile fields (required)
- **phoneme_inventory:** allowed consonants/vowels (including clusters)
- **phonotactics:** constraints on ordering and clustering
- **syllable_templates:** e.g., `CV`, `CVC`, `CCV`, etc.
- **morpheme_bank:** stems, affixes, honorifics, houses, geographic markers
- **structure_rules:** component order (title/given/house/etc.)
- **romanization_rules:** how sounds map to script
- **register_rules:** how formal/casual/callsigns differ
- **taboos:** forbidden stems and punctuation habits (hard constraints)
- **semantic_families:** categories used for throttling (avian, nautical, stellar, mythic, numeric, etc.)

### Template
```yaml
profile_id: FACTION_X_CORE
display: "Faction X (Core)"
phoneme_inventory:
  consonants: ["k","t","s","m","n","r","v", "..."]
  vowels: ["a","e","i","o","u", "..."]
phonotactics:
  max_cluster: 2
  allowed_clusters: ["kr","st","vr"]
syllable_templates: ["CV","CVC","CCV"]
structure_rules:
  person:
    components: ["given","house"]
    separator: " "
  place:
    components: ["descriptor","feature"]
    separator: "-"
register_rules:
  callsign:
    cadence: "short"
    punctuation: "none"
taboos:
  stems: ["Kestrel"]   # example: moved here if cooldown becomes doctrine
  punctuation: ["''"]  # example
semantic_families:
  avian: ["..."]
  stellar: ["..."]
```

---

## Collision & Cadence Safeguards

### 1) Hard collisions (reject)
- exact canonical match exists in scope
- alias collision with different canonical
- edit-distance similarity above threshold within same entity_type and locale_scope

### 2) Soft collisions (reject or penalize)
- **stem/root reuse** above threshold in rolling window
- **semantic family dominance** above threshold (e.g., too many avian roots in frontier places)
- **cadence fingerprint overuse** (e.g., repeated apostrophe/hyphen patterns)

### 3) Cooldowns
When a stem/family becomes overused:
- add to `cooldown_list` with an expiry rule (by turns, by new region, or by token entropy recovery)
- the engine must treat cooldown violations as hard rejects during minting

**Default windows (recommended)**
- People: last 200 names per faction
- Places: last 120 names per sector
- Treaties/Ops: last 60 names per union cycle

---

## Contextual Rendering Rules

The same entity can surface differently depending on channel:

### Channels
- **MODE_LOG:** prefer `operational_name` or `display_name` (brevity, clarity)
- **MODE_PRIMARY_SOURCE:** allow fuller `formal_name` and address forms
- **MODE_DIPLOMATIC:** prefer formal + honorific components
- **MODE_TACTICAL_COMMS:** callsigns/short forms only

### Rule
The engine must never create *new identities* by rendering.  
Rendering only selects among fields inside the `NameBundle`.

---

## Interim Designators (when minting must wait)
Sometimes the sim creates a referent before culture has time to name it (or collisions block safe minting).

Allowed interim formats (in-world plausible):
- `GU–PERIPHERY_ACCORD_07`
- `SPINDLE_NODE_09`
- `RELAY_PORT_02`
- `OPS_CLEANHAND_12`

Interims are **in-universe bureaucratic labels**, not developer placeholders.  
They must still be registered and collision-checked.

---

## Contact Drift (history changes language)

Contact drift is a modifier layer applied to naming profiles based on simulated history.

### Drift triggers
- sustained trade volume
- intermarriage/diaspora
- conquest/occupation
- alliance treaties
- institutional schooling/standardization campaigns

### Drift effects (examples)
- loan-phoneme adoption probability increases
- honorific borrowing in diplomatic register
- romanization shifts (standardized spellings)
- hybrid structures (double surnames, compound place features)

### Implementation hook
Drift is applied as a small, bounded mutation to naming profile parameters, logged as:
- `drift_event_id`
- `profile_id`
- deltas applied
- justification evidence (trade level, treaty status, etc.)

---

## Governance Hooks (optional but recommended)
L3 can audit for drift and repetition:
- flag semantic-family dominance
- flag cadence collapse
- veto minting if collision thresholds are exceeded
- require re-mint with new constraints

---

## Compliance Checklist (engine-ready)
- [ ] Phase 6.5 naming resolution is executed for every tick that creates new referents.
- [ ] All minted names are deterministic by seed and logged in `NamingAuditLog`.
- [ ] Hard + soft collision rules enforced.
- [ ] Rendering uses NameBundle fields only.
- [ ] Contact drift modifiers are bounded and auditable.
- [ ] Interims are treated as in-world labels and registered.

---

## Appendix: Quick “Kestrel Failure Mode” Test
A regression test the engine must pass:
1) Generate 30 new place names in a frontier sector.
2) Enforce semantic-family throttling and cadence fingerprints.
3) Verify no single stem/family dominates.
4) Verify no repeated `X-<Gate>` patterns exceed threshold.
