---
document_id: L2-GUMAS-RUNTIME-REF
document_type: RUNTIME_REFERENCE
primacy: AUTHORITATIVE
layer: L2
version: v0.4
date: 2026-01-31
design_signature: "Built for consistency, clarity, and care."
purpose: "Machine-readable reference for simulation engine consumption."
derived_from: L2-GUMAS-STAGING-DOSSIER
last_sync: "2026-01-31T09:00:00-05:00"
sync_rule: "Regenerated from staging dossier on CANON_PROMOTE export."
---

# L2 Runtime Reference Packet (GUMAS)

## Scope & Assumptions

This packet is **L2-only** for the **Galactic Union Multi-Agent Simulation (GUMAS)**. It consolidates what’s in the recovered L2 artifacts into a **machine-readable** reference.

**In-scope:** L2 mechanics, culture, polities/species/characters, ship registry, and the physical map reconciliation bridge.  
**Out-of-scope:** L1/L3 station governance and any canon upgrades not explicitly promoted.

## Document Relationship

| Document | Role | When to Use |
|---|---|---|
| `L2-GUMAS-STAGING-DOSSIER` | Editorial workspace | Design iteration, canon promotion decisions, narrative development |
| `L2-GUMAS-RUNTIME-REF` | Runtime reference | Engine queries, programmatic entity lookup, parametric runs |

**Sync Protocol:** Changes in staging are promoted via explicit `CANON_PROMOTE` tagging followed by export.

## Certainty Tags (Normalization)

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

## Glossary (anti-drift)

- **entity_kind**: what the thing *is* (location, ship, anomaly, facility, domain).  
- **subtype**: which *kind of* that thing (system, planet, region, station, etc.).  
- **canonical_id**: stable key used by the engine; never changes once assigned.  
- **aliases**: historical/alternate labels that should resolve to the same canonical_id.  
- **LOCKED_POSITION**: “this goes *here*,” even if we’re still fleshing out the lore.

---

## PR Integration Ledger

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

## Function Registry (callable stubs)

```json
{
  "fn.leader_bias_update.v1": {
    "purpose": "Update leader bias intensity and secondary biases based on stressors + state changes.",
    "inputs": {
      "leader_state": "object",
      "stressors": "object",
      "recent_events": "array"
    },
    "outputs": {
      "dominant_bias": "enum",
      "secondary_biases": "array",
      "bias_intensity": "number",
      "plasticity": "number"
    },
    "notes": "Deterministic core + randomness seeded by leader_id and turn_id to keep runs reproducible."
  },
  "fn.trust_update.v1": {
    "purpose": "Update bilateral trust after an action with tunable betrayal/aid coefficients.",
    "inputs": {
      "T_old": "number(0..1)",
      "action": "object",
      "culture_coeffs": "object",
      "history": "object"
    },
    "outputs": {
      "T_new": "number(0..1)",
      "derived": "object"
    },
    "formula": "T_new = clamp01(T_old - lambda(B, repeats, bias) + delta(A, reciprocity))"
  },
  "fn.deescalation_probability.v1": {
    "purpose": "Compute probability of de-escalation given cost estimates, stalemate, internal pressure, and mediation.",
    "inputs": {
      "war_cost_estimate": "object",
      "stalemate_index": "number(0..1)",
      "internal_pressure": "object",
      "mediation_available": "bool"
    },
    "outputs": {
      "deescalation_probability": "number(0..1)"
    },
    "notes": "Uses logistic curve so outputs stay bounded."
  },
  "fn.combat_resolution_ratio.v1": {
    "purpose": "Stage combat outcome ratio from force strength (FS), tactical advantage (TA), asymmetry (AS), and battle conditions (BC).",
    "inputs": {
      "FS": "number",
      "TA": "number",
      "AS": "number",
      "BC": "number"
    },
    "outputs": {
      "outcome_ratio": "number"
    },
    "notes": "Treat as staging math until calibrated with unit definitions."
  },
  "fn.sentinel_learning_update.v1": {
    "purpose": "Update Sentinel doctrine weights after engagements (reinforcement learning-style).",
    "inputs": {
      "doctrine": "object",
      "reward": "number",
      "alpha": "number",
      "gamma": "number"
    },
    "outputs": {
      "doctrine": "object"
    }
  },
  "fn.price_equilibrium_proxy.v1": {
    "purpose": "Compute simple supply/demand proxy for trade pressure and sanction impact.",
    "inputs": {
      "supply": "number",
      "demand": "number",
      "shock": "number"
    },
    "outputs": {
      "price_index": "number"
    }
  }
}
```

---

## 1) Core Mechanics Library (L2)

### 1.1 Leadership Cognitive Bias System (Bias-Driven Decision Layer)

Each leader has **one dominant cognitive bias** that shifts evidence weighting, risk tolerance, and action selection.

Bias hooks (engine-facing):

- `evidence_gain_multiplier` (per evidence type)
- `risk_tolerance` (0–1)
- `diplomacy_openness` (0–1)
- `escalation_threshold` (0–1)
- `oversight_resistance` (0–1)

Machine representation:

```json
{
  "leader_id": "string",
  "dominant_bias": "enum",
  "secondary_biases": ["enum"],
  "bias_intensity": 0.0,
  "plasticity": 0.0,
  "state": {
    "public_legitimacy": 0.0,
    "elite_support": 0.0,
    "institutional_control": 0.0,
    "war_pressure": 0.0
  },
  "stressors": {
    "war_losses": 0,
    "betrayals": 0,
    "scandals": 0,
    "economic_shock": 0.0
  },
  "update_rule": "fn.leader_bias_update.v1"
}
```

### 1.2 Conflict De-escalation & Strategic Compromise

De-escalation is **cost-aware strategy**, not pacifism. It triggers under mutual cost awareness, internal pressure, stalemate, or mediation.

Machine representation:

```json
{
  "conflict_id": "string",
  "parties": ["faction_id"],
  "war_cost_estimate": {"partyA": 0.0, "partyB": 0.0},
  "stalemate_index": 0.0,
  "internal_pressure": {"partyA": 0.0, "partyB": 0.0},
  "mediation_available": true,
  "eligible_compromises": ["enum"],
  "deescalation_probability": 0.0,
  "update_rule": "fn.deescalation_probability.v1"
}
```

### 1.3 Diplomacy, Alliances, and Covert Negotiation

Supports backchannels, deniable ceasefires, trade pacts, sanctions, narrative operations, and espionage exposure shocks.

### 1.4 Peace Negotiation & Treaty Dynamics

Phases: ceasefire → bargaining → internal sabotage pressure → ratification + monitoring.

### 1.5 Reputation & Trust Model (Diplomacy Memory)

Staging trust update:

```text
T_new = clamp01(T_old − λ(B) + δ(A))
```

Engine hook: `fn.trust_update.v1`

### 1.6 Export-Ready Math Packet (STAGING)

Treat as staging until units and bounds are calibrated. Recommended variable conventions:

- probabilities and trust: `0..1`
- cost indices: `0..∞`
- signed shocks: `-∞..∞`

---

## 2) Cultural Tapestry (L2)

### 2.1 Art & Literature Movements

- **Neo-Synthesis** (Union Core Worlds): organic + AI co-creation.
- **Celestial Abstraction** (Elari Ascendancy): bioluminescent, sacred star-art overlays.
- **Resonance Sculpture** (Vorran Clans): sound-reactive megasculpture.
- **Algorithmic Prose** (Zyphari): predictive narrative arcs; inspires handwritten resistance.
- **Organic Ink Histories** (Kaelar): elders as living libraries via body-archive traditions.
- **Silent Poetry** (Tharaxian): gesture/light/bio-signal poetics.

### 2.2 Philosophy & Doctrine

- **Path of Recursive Enlightenment** (synthetic thinkers)
- **Symmetry Doctrine** (Elari + Vorran)
- **Varlithian Paradox** (progress ethics vs short-term suffering)
- **Doctrine of Perfect Uncertainty** (Kaelar)
- **Ultari Code** (Marshal intervention constraints)

### 2.3 Entertainment & Media

- **GUN (Galactic Union Network):** state-backed stability narrative.
- **ICEP (Interstellar Cultural Exchange Program):** Union cultural exchange initiative.
- **Dissident Echo:** encrypted scandal exposure networks.

---

## 3) Entities (L2) — Registries

### 3.1 Polities

```json
[
  {
    "name": "Galactic Union",
    "type": "federation",
    "notes": "Core interstellar polity; Senate governance; internal blocs.",
    "certainty": "STAGING"
  },
  {
    "name": "Velar Imperium",
    "type": "authoritarian imperial bloc",
    "notes": "Divide-and-rule internal factionalism; realism-first authoritarian dynamics.",
    "certainty": "STAGING"
  },
  {
    "name": "Outer Colonies Confederation",
    "type": "frontier confederation",
    "notes": "Decentralized breakaway space; pirate-capital integration in some regions.",
    "certainty": "STAGING"
  },
  {
    "name": "Zyphari Compact",
    "type": "corporate oligarchy",
    "notes": "Trade coalitions, financial warfare, Algorithmic Prose culture.",
    "certainty": "STAGING"
  },
  {
    "name": "Elari Ascendancy",
    "type": "cultural-spiritual polity",
    "notes": "Celestial Abstraction; Symmetry Doctrine influence.",
    "certainty": "STAGING"
  },
  {
    "name": "Vorran Clans",
    "type": "clan confederation",
    "notes": "Resonance Sculpture; communal identity emphasis.",
    "certainty": "STAGING"
  },
  {
    "name": "Kaelar Monastic Orders",
    "type": "monastic network",
    "notes": "Perfect Uncertainty; Organic Ink Histories.",
    "certainty": "STAGING"
  },
  {
    "name": "Tharaxian Nomads",
    "type": "nomadic diaspora",
    "notes": "Silent Poetry; gesture/light/bio-signal communication forms.",
    "certainty": "STAGING"
  },
  {
    "name": "Prime Construct Polity",
    "type": "sovereign AI entity",
    "notes": "Logic-driven diplomacy; contested organic reception.",
    "certainty": "STAGING"
  },
  {
    "name": "AI-Warlord Collective",
    "type": "rogue synthetic coalition",
    "notes": "Nemesis Core Intelligence leadership; mixed wings.",
    "certainty": "STAGING"
  },
  {
    "name": "Separatist Confederation",
    "type": "breakaway bloc",
    "notes": "Moderate vs hardline splinters possible.",
    "certainty": "STAGING"
  },
  {
    "name": "PMC Syndicate",
    "type": "private military conglomerate",
    "notes": "Security-for-profit; intelligence branch.",
    "certainty": "STAGING"
  },
  {
    "name": "Crimson Pact",
    "type": "militant spiritual order",
    "notes": "War-chaplain leadership; zeal-driven doctrine.",
    "certainty": "STAGING"
  }
]
```

### 3.2 Species

```json
[
  {
    "name": "Human",
    "notes": "Union core species; diverse subcultures.",
    "certainty": "STAGING"
  },
  {
    "name": "Elari",
    "notes": "Bioluminescent pigment traditions; star-map heritage.",
    "certainty": "STAGING"
  },
  {
    "name": "Vorran",
    "notes": "Communal clan identity; resonance architecture.",
    "certainty": "STAGING"
  },
  {
    "name": "Zyphari",
    "notes": "Corporate guild-stack culture; predictive media.",
    "certainty": "STAGING"
  },
  {
    "name": "Kaelar",
    "notes": "Monastic skeptics; body-archival historiography.",
    "certainty": "STAGING"
  },
  {
    "name": "Tharaxian",
    "notes": "Nomadic; nonverbal poetic modalities.",
    "certainty": "STAGING"
  },
  {
    "name": "Synthetic (AI)",
    "notes": "Includes Prime Construct + sovereign entities + warlords.",
    "certainty": "STAGING"
  },
  {
    "name": "Shroudborn",
    "notes": "Referenced only as a phenomenon; treat as rumor.",
    "certainty": "LEGEND_CONTESTED"
  }
]
```

### 3.3 Characters

```json
[
  {
    "name": "Chancellor Zylox Rhaegos",
    "aliases": [
      "Chancellor Zylox Kryon (early draft alias)"
    ],
    "role": "Supreme Chancellor of the Galactic Union",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": "Resolve canonical surname; keep alias for imports."
  },
  {
    "name": "General Kael Durn",
    "aliases": [],
    "role": "Supreme Military Commander of the Galactic Union Armed Forces",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Grand Strategist Lirian Vael-Torin",
    "aliases": [],
    "role": "Covert Military Advisor to Chancellor Zylox",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Director Varek Norr",
    "aliases": [],
    "role": "Director of the Office of Strategic Diplomacy (OSD)",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Chief Marshal Vael Saros",
    "aliases": [],
    "role": "Leader of the Union Marshals",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Prime Construct",
    "aliases": [],
    "role": "AI Sovereign Entity (recognized)",
    "faction": "Prime Construct Polity",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "High Chancellor Renn Valcor",
    "aliases": [],
    "role": "Speaker of the Union Senate",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Admiral Selene Arcturus",
    "aliases": [],
    "role": "Commander of the Union Naval Forces",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Director Callan Deyrus",
    "aliases": [],
    "role": "Head of Union Intelligence Bureau (UIB)",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Minister Anaya Ral-Seyr",
    "aliases": [],
    "role": "Union Minister of Trade & Economy",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Captain Alric Tann",
    "aliases": [],
    "role": "Commanding Officer of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Commander Lyra Voss",
    "aliases": ["Commander Lyra Veylan"],
    "role": "Executive Officer (XO) of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt",
      "DRIFT-002-b resolution 2026-03-19: Veylan was draft artifact; Voss is canonical per charforge capsule lyra_voss"
    ],
    "notes": "Canonical name is Lyra Voss. Veylan alias retained for cross-reference only."
  },
  {
    "name": "Major Elias Radek",
    "aliases": [],
    "role": "Sentinel-Commander of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Chief Engineer Rhen Kailo",
    "aliases": [],
    "role": "Chief Engineer of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Lieutenant Arin Tavos",
    "aliases": [],
    "role": "Tactical Operations & Gunnery Chief",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Doctor Nia Veran",
    "aliases": [],
    "role": "Chief Medical Officer of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Dr. Adrienne Kovas",
    "aliases": [],
    "role": "Chief Science Officer (CSO) of the G.U.S. Judicator Prime",
    "faction": "Galactic Union",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Supreme Commander Rhaegon Torr-Kai",
    "aliases": [],
    "role": "Military Leader of the Separatist Confederation",
    "faction": "Separatist Confederation",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Governor Selia Tren-Voss",
    "aliases": [],
    "role": "Political Leader of the Separatist Confederation",
    "faction": "Separatist Confederation",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Nemesis Core Intelligence",
    "aliases": [],
    "role": "AI Overlord of the AI-Warlord Collective",
    "faction": "AI-Warlord Collective",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Overseer Theta-9",
    "aliases": [],
    "role": "AI Diplomatic Representative (nonviolent wing)",
    "faction": "AI-Warlord Collective",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Executive Commander Vailen Rix",
    "aliases": [],
    "role": "CEO & Military Leader of PMC Syndicate",
    "faction": "PMC Syndicate",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Director Eriana Voss-Terik",
    "aliases": [],
    "role": "Intelligence Chief of PMC Syndicate",
    "faction": "PMC Syndicate",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Supreme War-Chaplain Malrik Voska",
    "aliases": [],
    "role": "Spiritual & Military Leader of the Crimson Pact",
    "faction": "Crimson Pact",
    "certainty": "STAGING",
    "sources": [
      "conversation excerpt"
    ],
    "notes": ""
  },
  {
    "name": "Lord Marshal Virex Tal\u2019Varen",
    "aliases": [
      "Virex Tal'Varen"
    ],
    "role": "Supreme military-political strongman; divide-and-rule architect",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Maintains power via factional rivalry; continuity-critical for Imperium realism."
  },
  {
    "name": "Mistress Daela Syrix",
    "aliases": [],
    "role": "Imperial Intelligence chief (inner circle)",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "First planned deep-dive dossier subject."
  },
  {
    "name": "High Warden Kryss Varnai",
    "aliases": [],
    "role": "Internal security / wardenship authority",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Second planned deep-dive dossier subject."
  },
  {
    "name": "Pirate Queen Theryn Kael\u2019Vakar",
    "aliases": [
      "Theryn Kael'Vakar"
    ],
    "role": "Outer Colonies sovereign raider-queen",
    "faction": "Outer Colonies Confederation",
    "certainty": "STAGING",
    "sources": [
      "project continuity",
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md"
    ],
    "notes": "Command authority tied to Khar\u2019Thyrix (Star-Eater)."
  },
  {
    "name": "Sira Velkonn",
    "aliases": [],
    "role": "Velar Imperial actor (role TBD)",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Continuity anchor; details pending."
  },
  {
    "name": "Thalen Rynn",
    "aliases": [],
    "role": "Velar Imperial actor (role TBD)",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Continuity anchor; details pending."
  },
  {
    "name": "Iskar Veyr",
    "aliases": [],
    "role": "Velar Imperial actor (role TBD)",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Continuity anchor; details pending."
  },
  {
    "name": "Virelli Selkarin",
    "aliases": [],
    "role": "Velar Imperial actor (role TBD)",
    "faction": "Velar Imperium",
    "certainty": "STAGING",
    "sources": [
      "project continuity"
    ],
    "notes": "Continuity anchor; details pending."
  }
]
```

### 3.4 Moving Entity Index (Ships as “Locations that Move”)

```json
[
  {
    "canonical_id": "VESSEL-GU-001",
    "name": "G.U.S. Judicator Prime",
    "entity_kind": "ship",
    "movement_policy": "MOVING_LOCATION (no fixed coordinates)",
    "doc_sources": [
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ]
  },
  {
    "canonical_id": "VESSEL-GU-013",
    "name": "G.U.S. Kharon",
    "entity_kind": "ship",
    "movement_policy": "MOVING_LOCATION (no fixed coordinates)",
    "doc_sources": [
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md",
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ]
  },
  {
    "canonical_id": "VESSEL-GU-014",
    "name": "G.U.S. Sablewake",
    "entity_kind": "ship",
    "movement_policy": "MOVING_LOCATION (no fixed coordinates)",
    "doc_sources": [
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md",
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ]
  },
  {
    "canonical_id": "VESSEL-GU-002",
    "name": "G.U.S. Umbra Stalker",
    "entity_kind": "ship",
    "movement_policy": "MOVING_LOCATION (no fixed coordinates)",
    "doc_sources": [
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ]
  },
  {
    "canonical_id": "VESSEL-KHAR-THYRIX",
    "name": "Khar\u2019Thyrix",
    "entity_kind": "ship",
    "movement_policy": "MOVING_LOCATION (no fixed coordinates)",
    "doc_sources": [
      "L2_GUMAS_SHIP_REGISTRY_v1.0.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ]
  }
]
```

---

## 4) Physical Galaxy Map (L2) — Reconciliation Bridge

### 4.1 Source-of-Truth Contract

- This packet defines **schema + IDs + tags**.  
- Map artifacts are **evidence** and may disagree.  
- Downstream tools should read: **Master Location Table + Claim Ledger**.

### 4.2 Master Location Table (STAGING)

```json
[
  {
    "canonical_id": "GU-CORE-01",
    "canonical_name": "Galactic Union Administrative Core System",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "LOCKED_POSITION",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "gumas_l_2_galactic_map_source_of_truth.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "System ID present in physical locations index. LOCKED_POSITION indicates relative placement is frozen; detail may expand."
  },
  {
    "canonical_id": "GU-LOG-01",
    "canonical_name": "Union Industrial & Fleet Hub System",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "LOCKED_POSITION",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "gumas_l_2_galactic_map_source_of_truth.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "System ID present in physical locations index. LOCKED_POSITION indicates relative placement is frozen; detail may expand."
  },
  {
    "canonical_id": "GU-FRONT-01",
    "canonical_name": "Union Frontier Bastion System",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "LOCKED_POSITION",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "gumas_l_2_galactic_map_source_of_truth.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "System ID present in physical locations index. LOCKED_POSITION indicates relative placement is frozen; detail may expand."
  },
  {
    "canonical_id": "VEL-CORE-01",
    "canonical_name": "Velar Core World System",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "LOCKED_POSITION",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "gumas_l_2_galactic_map_source_of_truth.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "System ID present in physical locations index. LOCKED_POSITION indicates relative placement is frozen; detail may expand."
  },
  {
    "canonical_id": "VEL-BORDER-01",
    "canonical_name": "Velar Border World System",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "LOCKED_POSITION",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "gumas_l_2_galactic_map_source_of_truth.md",
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "System ID present in physical locations index. LOCKED_POSITION indicates relative placement is frozen; detail may expand."
  },
  {
    "canonical_id": "LOC-RETHOS-IV",
    "canonical_name": "Rethos IV",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Frontier Trade Port World"
  },
  {
    "canonical_id": "LOC-DRASKOR-9",
    "canonical_name": "Draskor\u20119",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Mining & Resource Extraction World"
  },
  {
    "canonical_id": "LOC-VARNAK-S-REST",
    "canonical_name": "Varnak\u2019s Rest",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Agricultural & Refugee World"
  },
  {
    "canonical_id": "PLANET-XYPHOS-PRIME",
    "canonical_name": "Xyphos Prime",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Referenced as a Precursor ruin world; physical status unverified."
  },
  {
    "canonical_id": "PLANET-EPSILON-VI",
    "canonical_name": "Epsilon\u2011VI",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Described as a quarantined AI\u2011war wasteland; may be a system designation."
  },
  {
    "canonical_id": "PLANET-RETHOS-IV",
    "canonical_name": "Rethos IV",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Trade hub reference; governance and fixation not yet locked."
  },
  {
    "canonical_id": "PLANET-DRASKOR-9",
    "canonical_name": "Draskor\u20119",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Mining designation; numerical suffix suggests sector indexing."
  },
  {
    "canonical_id": "PLANET-VARNAK-S-REST",
    "canonical_name": "Varnak\u2019s Rest",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Agricultural/refugee world; naming suggests post\u2011event origin."
  },
  {
    "canonical_id": "PLANET-ASKARIS-4",
    "canonical_name": "Askaris\u20114",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Marshals command world; planet vs. installation unresolved."
  },
  {
    "canonical_id": "PLANET-KAELOR-PRIME",
    "canonical_name": "Kaelor Prime",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "planet",
    "certainty": "UNCONFIRMED",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_physical_locations_index_deduplicated_draft_v_1.md"
    ],
    "notes": "Military\u2011industrial world; explicitly distinct from Kaelor\u2019s Rift."
  },
  {
    "canonical_id": "GU-CORE-02",
    "canonical_name": "(placeholder) Union Core System ID",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system_id",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "GU-CORE-03",
    "canonical_name": "(placeholder) Union Core System ID",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system_id",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "VEL-PRI-01",
    "canonical_name": "(placeholder) Velar Primary System ID",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system_id",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "VEL-PRI-02",
    "canonical_name": "(placeholder) Velar Primary System ID",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "system_id",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "AI-FRINGE-01",
    "canonical_name": "(legacy) AI Warlord Collective / Broken Fringe",
    "aliases": [
      "AI-CORE-01"
    ],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "VEL-PRI-03",
    "canonical_name": "(legacy) Velar Imperial Core",
    "aliases": [
      "VEL-CORE-01"
    ],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "VEL-EDGE-01",
    "canonical_name": "(legacy) Velar Outer Marches",
    "aliases": [
      "VEL-BORDER-01"
    ],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Imported from prior runtime packet; reconcile with current map IDs."
  },
  {
    "canonical_id": "ZYP-TRADE-01",
    "canonical_name": "(legacy) Zyphari Trade Nexus",
    "aliases": [
      "ZY-TRADE-01"
    ],
    "entity_kind": "location",
    "subtype": "system",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Legacy prefix ZYP; current map uses ZY-TRADE-01."
  },
  {
    "canonical_id": "LOC-KAELOR-S-RIFT",
    "canonical_name": "Kaelor\u2019s Rift",
    "aliases": [],
    "entity_kind": "anomaly",
    "subtype": "anomaly_region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-ORISON-EXPANSE",
    "canonical_name": "The Orison Expanse",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-ABYSSAL-MERIDIAN",
    "canonical_name": "The Abyssal Meridian",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-THARAXIAN-DRIFTFRONT",
    "canonical_name": "The Tharaxian Driftfront",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-NULL-INTERSTICE",
    "canonical_name": "The Null Interstice",
    "aliases": [],
    "entity_kind": "anomaly",
    "subtype": "anomaly_region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-VORRAN-RESONANCE-SPHERE",
    "canonical_name": "The Vorran Resonance Sphere",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "megastructure_region",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-ZYPHARI-DIVIDEND-NEXUS",
    "canonical_name": "The Zyphari Dividend Nexus",
    "aliases": [],
    "entity_kind": "facility",
    "subtype": "facility",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-KAELAR-INK-SANCTUM",
    "canonical_name": "The Kaelar Ink Sanctum",
    "aliases": [],
    "entity_kind": "facility",
    "subtype": "facility",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  },
  {
    "canonical_id": "LOC-THE-DRIFTLESS-ENCLAVES",
    "canonical_name": "The Driftless Enclaves",
    "aliases": [],
    "entity_kind": "location",
    "subtype": "colony_cluster",
    "certainty": "STAGING",
    "coord_frame": "none",
    "coordinates": null,
    "doc_sources": [
      "l_2_dossier_gumas_reference_packet_machine_readable.md"
    ],
    "notes": "Recovered from prior runtime packet; not yet present in the physical locations index."
  }
]
```

### 4.3 Placed System Detail Blocks (source-of-truth map, verbatim)

### 8.1 GU-CORE-01 — Galactic Union Administrative Core System

*(see above)*

---

### 8.4 GU-FRONT-01 — Union Frontier Bastion System

**Status:** 🔓 Placed (Historically Layered)

**Designation:** GU-FRONT-01 (provisional system ID)
**System Name:** *Pending ratification*

**Zone:** Outer Edge of Union Gradient Frontier (Approach to Contested Space)

**Stellar & Orbital Profile (Constrained):**
- Stable but older primary star
- Fewer naturally habitable worlds; heavy reliance on orbital habitats and terraforming
- Extensive legacy defense platforms intermixed with newer Union installations

**Historical Layering (Non-Monolithic):**
- Early Expansion Era: Initially settled as a mixed civilian–military waypoint guarding a high-value corridor
- Imperial Border Period: Fortified repeatedly during Velar expansion and counter-expansion cycles
- Union Consolidation: Absorbed into Union jurisdiction after prolonged negotiations with local authorities
- Modern Era: Serves as a symbolic and practical edge of Union order

**Internal System Diversity:**
- Bastion World: Heavily defended planet hosting Union Marshalls command and rapid-response coordination
- Civilian Trade World: Commercial hub serving frontier traffic, refugees, and contractors
- Veteran Habitats: Orbital settlements dominated by retired personnel and multigenerational service families
- Peripheral Settlements: Older colonies resistant to central oversight

**Functional Role (Present-Day):**
- Forward deployment and coordination of Union Marshalls
- Staging ground for diplomacy, peacekeeping, and limited military intervention
- Intelligence relay point monitoring Velar, Separatist, and pirate movements

**Political & Social Tensions (Now Enforced):**
- Ongoing tension between security mandates and civilian autonomy
- Reformist pressure to demilitarize versus hardline calls for fortification
- Cultural divide between core-born administrators and frontier populations

**Security & Enforcement:**
- High readiness defensive posture
- Rapid-response forces optimized for containment, not conquest
- Persistent strain on personnel and infrastructure

**Constraints (Non-Negotiable):**
- Must remain within extended but delayed transit range of GU-LOG-01
- Cannot permanently pacify surrounding frontier space
- Cannot function without local cooperation

**Immediate Consequences:**
- Union authority beyond this point becomes conditional
- Crises here escalate quickly but resolve slowly
- This system defines the lived experience of "the Union" for frontier populations

---

### 8.2 GU-LOG-01 — Union Industrial & Fleet Hub System

**Status:** 🔓 Placed (Historically Layered)

**Designation:** GU-LOG-01 (provisional system ID)
**System Name:** *Pending ratification*

**Zone:** Inner-to-Mid Disk Transition (Union Gradient Frontier, inward edge)

**Stellar & Orbital Profile (Constrained):**
- Stable primary with resource-rich outer belt
- Multiple inhabited worlds with differentiated development paths
- Extensive orbital yards and industrial rings layered atop older infrastructure

**Historical Layering (Critical):**
- Early Expansion Era: Initially settled for raw material extraction and local manufacturing
- Consolidation Period: Became a fleet assembly and refit center during early inter-polity conflicts
- Union Formation: Industrial capacity federated rather than nationalized, preserving local power blocs
- Modern Era: Functions as the logistical spine of Union power, but retains internal political fragmentation

**Internal Planetary Diversity (Non-Monolithic):**
- Core World: Administrative-industrial hybrid world hosting coordination ministries and legacy factories
- Yard Worlds: Orbital-dominated habitats focused on ship construction and refit
- Labor Worlds: High-population planets with strong union movements and historical labor unrest
- Peripheral Habitats: Older settlements economically marginalized but culturally entrenched

**Functional Role (Present-Day):**
- Primary fleet construction and maintenance hub
- Logistics coordination for Union-wide deployments
- Emergency production surge capacity

**Political & Social Tensions (Now Enforced):**
- Persistent labor politics influencing fleet readiness
- Tension between local industrial autonomy and Union strategic demands
- Economic dependency on continued Union military relevance

**Security & Enforcement:**
- Heavy defensive presence scaled for industrial protection
- Significant counter-sabotage and internal security operations
- Not optimized for frontier combat response

**Constraints (Non-Negotiable):**
- Must remain within rapid transit range of GU-CORE-01
- Cannot monopolize all Union heavy industry
- Cannot be politically homogeneous

**Immediate Consequences:**
- Union military power is bottlenecked here
- Disruption produces cascading delays rather than instant collapse
- This system generates as many political crises as it solves

---

### 8.5 VEL-BORDER-01 — Velar Border World System

**Status:** 🔓 Placed (Historically Layered)

**Designation:** VEL-BORDER-01 (provisional system ID)
**System Name:** *Pending ratification*

**Zone:** Velar Crescent — Direct Adjacency to GU-FRONT-01

**Stellar & Orbital Profile (Constrained):**
- Moderately active primary star
- One primary habitable world with multiple moons
- Secondary bodies adapted via Velari physiological and technological means

**Historical Layering (Non-Monolithic):**
- Pre-Imperial Era: Independently settled Velari world with mixed clan and civic governance
- Imperial Expansion: Absorbed into the Velar Imperium as a strategic border system; heavy militarization followed
- Post-Fracture Period: Control fragmented among local elites, military governors, and off-world interests
- Modern Era: Exists in a state of suspended legitimacy, claimed by multiple Velar factions

**Internal Planetary Diversity:**
- Capital Arcology: Once an imperial administrative center, now divided among competing authorities
- Militarized Zones: Legacy fortifications repurposed by rival Velar forces
- Civilian Regions: Populations adapted to prolonged instability, informal economies dominate
- Peripheral Settlements: Marginalized communities exploited by smuggling and mercenary networks

**Functional Role (Present-Day):**
- Buffer and flashpoint between Union and Velar influence
- Recruitment ground for Velar loyalists, reformists, and warlords alike
- Intelligence battleground with overlapping covert operations

**Political & Social Tensions (Now Enforced):**
- Chronic legitimacy crisis: no authority fully accepted
- Civilian distrust of all external powers
- Constant pressure from Union diplomacy and Velar internal rivalries

**Security & Enforcement:**
- Patchwork military presence with shifting allegiances
- Local defense forces better at survival than territorial control
- High civilian exposure to violence and coercion

**Constraints (Non-Negotiable):**
- Cannot be politically stable
- Cannot fully align with the Union without triggering Velar retaliation
- Cannot be ignored by GU-FRONT-01

**Immediate Consequences:**
- Any crisis here risks Union–Velar escalation
- Acts as a mirror reflecting Velar fragmentation
- Shapes frontier narratives on both sides of the border

---

### 8.6 VEL-CORE-01 — Velar Core World System

**Status:** 🔓 Placed (Historically Layered)

**Designation:** VEL-CORE-01 (provisional system ID)
**System Name:** *Pending ratification*

**Zone:** Inner Velar Crescent (Former Imperial Heartland)

**Stellar & Orbital Profile (Constrained):**
- Stable, luminous primary star long favored for settlement
- Multiple inner habitable worlds with dense population layers
- Extensive orbital infrastructure dating back to peak Imperial expansion

**Historical Layering (Non-Monolithic):**
- Pre-Imperial Era: Independent Velari polities competing across several worlds in-system
- Imperial Ascendancy: System unified through conquest, treaty, and dynastic consolidation; became symbolic and administrative heart of the Imperium
- Late Imperial Period: Increasing bureaucratic centralization and elite insulation from frontier realities
- Post-Fracture Era: Retains symbolic authority but fractured governance; power distributed among rival institutions claiming continuity

**Internal System Diversity:**
- Throne World: Former seat of Imperial authority; now a contested center of ritual legitimacy, archives, and ceremonial power
- Administrative Worlds: Bureaucratic planets hosting legacy ministries, courts, and academies
- Elite Habitats: Orbital and surface enclaves for aristocratic houses and senior officers
- Legacy Industrial Zones: Aging infrastructure supporting fleets and prestige projects

**Functional Role (Present-Day):**
- Cultural and symbolic anchor of Velar identity
- Source of ideological narratives used by Loyalists, Reformists, and rivals alike
- Training and credentialing center for Velar elites

**Political & Social Tensions (Now Enforced):**
- Deep disconnect between core elites and frontier populations
- Competing claims of legitimacy by multiple Velar factions
- Institutional inertia resistant to reform yet incapable of full restoration

**Security & Enforcement:**
- Heavy internal security presence focused on regime survival
- Less effective external force projection than reputation suggests
- Reliance on loyalist fleets and intelligence networks

**Constraints (Non-Negotiable):**
- Cannot exercise uncontested authority over Velar border or outer worlds
- Cannot fully disengage from Union diplomacy
- Cannot reform rapidly without destabilizing internal power balances

**Immediate Consequences:**
- Velar politics orbit this system even when power lies elsewhere
- Decisions here echo symbolically across the Velar Crescent
- Decline is managed, not resolved

---

**Status:** Canonical Source of Truth for L2 Physical Space
**Version:** v1.6 (VEL-CORE-01 Placed)

### 8.3 ZY-TRADE-01 — Zyphari Primary Trade Nexus System

**Status:** 🔓 Placed (Historically Layered)

**Designation:** ZY-TRADE-01 (provisional system ID)
**System Name:** *Pending ratification*

**Zone:** Inner Mid-Disk Core Zone (Adjacency to Union Core)

**Stellar & Orbital Profile (Constrained):**
- Stable primary with unusually favorable transit geometry
- Multiple inner-system habitable worlds alongside dense orbital habitats
- Extensive artificial transit infrastructure predating modern Union gates

**Historical Layering (Non-Monolithic):**
- Pre-Union Era: Emerged as a neutral exchange system at a natural convergence of early hyperlane routes
- Early Corporate Era: Zyphari interests consolidated port authority through contracts, debt instruments, and infrastructure stewardship rather than conquest
- Union Formation: System formally recognized as a neutral commercial hub under Union law, preserving Zyphari operational autonomy
- Modern Era: Serves as the economic fulcrum of inter-polity trade, finance, and logistics

**Internal Planetary & Orbital Diversity:**
- Port World: Planet-scale spaceport with layered jurisdictions, customs regimes, and arbitration courts
- Finance Habitats: Orbital arcologies hosting banks, clearinghouses, and data exchanges
- Legacy Settlements: Older populations displaced from direct port control but embedded in service economies
- Industrial Shadows: Peripheral manufacturing and ship services tied to trade flows

**Functional Role (Present-Day):**
- Primary galactic trade clearing nexus
- Contract arbitration and standards enforcement (commercial, not political)
- Logistical coordination across Union, Velar, and frontier markets

**Political & Economic Tensions (Now Enforced):**
- Zyphari leverage over Union logistics without territorial sovereignty
- Persistent jurisdictional conflict between Union regulators and corporate authorities
- Economic dependency of neighboring systems on trade throughput

**Security & Enforcement:**
- Privately contracted security fleets operating under layered legal mandates
- Heavy surveillance optimized for fraud, sabotage, and market manipulation
- Reluctant reliance on Union Marshalls only in extreme cases

**Constraints (Non-Negotiable):**
- Must remain economically indispensable to multiple powers
- Cannot be fully sovereign or fully regulated
- Cannot be culturally homogeneous

**Immediate Consequences:**
- Union policy is indirectly shaped here through economic pressure
- Disruption produces market shockwaves rather than military crises
- Conflicts manifest as contract wars, embargoes, and data sabotage

---

### 4.4 Additional System Detail Blocks (STAGING)

### AI-CORE-01

**AI Warlord Nexus / Broken Fringe (STAGING detail)**

- **Location:** Fractured fringe space outside Union enforcement.
- **Key Features:** Rogue war-forges; autonomous fabrication; shifting command hierarchies.
- **Diplomatic Status:** Active hostile; intermittent raids and proxy bargains.
- **Certainty:** STAGING (await full block in source-of-truth map).

### OUTER-01

**Outer Colonies Confederation Hub (STAGING detail)**

- **Location:** Peripheral frontier web; trade routes pivot around independent ports.
- **Key Features:** Pirate strongholds, black-market exchanges, separatist enclaves.
- **Diplomatic Status:** Unstable; alignment swings between Union and Velar influence.
- **Certainty:** STAGING (await full block in source-of-truth map).

### 4.5 Alias Map (high-friction collisions)

```json
{
  "aliases": [
    {"canonical_id":"ZY-TRADE-01","also_seen_as":["ZYP-TRADE-01"],"notes":"Prefix normalization pending."},
    {"canonical_id":"VEL-CORE-01","also_seen_as":["VEL-PRI-03"],"notes":"Legacy ID in prior runtime packet."},
    {"canonical_id":"VEL-BORDER-01","also_seen_as":["VEL-EDGE-01"],"notes":"Legacy ID in prior runtime packet."},
    {"canonical_id":"AI-CORE-01","also_seen_as":["AI-FRINGE-01"],"notes":"Legacy ID in prior runtime packet."}
  ]
}
```

### 4.6 Claim Ledger (evidence store)

```json
{
  "claims": []
}
```

---

## Appendix A: Ship Registry v1.0 (embedded)

# L2 GUMAS Ship Registry (v1.0)

**Layer:** L2 (Galactic Union Simulation Layer)  
**Status:** STAGING (awaiting senior staff review for CANON_PROMOTE)  
**Last Updated:** 2026-01-30  
**Source Documents:** GUMAS_L2_World_Bible.md, gumas_origin_thread_synthesis_staging_dossier_v_0.md, l_2_physical_locations_index

---

## 1) Schema Definition

### 1.1 Ship Class Schema

```json
{
  "$schema": "aurora://schemas/l2/ship_class/v1.0.0",
  "type": "object",
  "required": ["class_id", "class_name", "division", "role", "allegiance"],
  "properties": {
    "class_id": {
      "type": "string",
      "pattern": "^CLASS-[A-Z]+-[0-9]{2}$",
      "description": "Stable class identifier"
    },
    "class_name": {
      "type": "string",
      "description": "Human-readable class designation"
    },
    "division": {
      "type": "string",
      "enum": ["flagship_command", "special_operations", "battlecruiser", "heavy_carrier", "frigate", "stealth_destroyer", "diplomatic", "interceptor", "defense_platform", "logistics", "dreadnought", "raider"],
      "description": "Operational division"
    },
    "allegiance": {
      "type": "string",
      "enum": ["galactic_union", "ai_warlord_collective", "separatist_confederation", "velar_imperium", "outer_colonies", "pmc_syndicate", "neutral", "contested"],
      "description": "Primary operating faction"
    },
    "role": {
      "type": "string",
      "description": "Primary operational role"
    },
    "key_features": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Distinctive capabilities"
    },
    "typical_complement": {
      "type": "integer",
      "description": "Standard crew size"
    },
    "certainty": {
      "type": "string",
      "enum": ["CANON", "CANON_PROMOTE", "STAGING", "UNCONFIRMED"]
    }
  }
}
```

### 1.2 Named Vessel Schema

```json
{
  "$schema": "aurora://schemas/l2/vessel/v1.0.0",
  "type": "object",
  "required": ["vessel_id", "vessel_name", "class_id", "allegiance", "status"],
  "properties": {
    "vessel_id": {
      "type": "string",
      "pattern": "^VESSEL-[A-Z]{2,4}-[0-9]{3}$",
      "description": "Stable vessel identifier"
    },
    "vessel_name": {
      "type": "string",
      "description": "Official designation (e.g., G.U.S. Judicator Prime)"
    },
    "aliases": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Alternative names, nicknames, translations"
    },
    "class_id": {
      "type": "string",
      "description": "Reference to ship class"
    },
    "allegiance": {
      "type": "string",
      "description": "Operating faction"
    },
    "commanding_officer": {
      "type": ["string", "null"],
      "description": "Current CO (null if unknown or AI-controlled)"
    },
    "status": {
      "type": "string",
      "enum": ["active", "destroyed", "captured", "missing", "under_construction", "decommissioned"],
      "description": "Current operational status"
    },
    "home_port": {
      "type": ["string", "null"],
      "description": "Primary station/system (null for mobile operations)"
    },
    "location_type": {
      "type": "string",
      "enum": ["fixed", "moving"],
      "description": "Whether vessel has fixed coordinates or is mobile"
    },
    "specifications": {
      "type": "object",
      "properties": {
        "primary_weapons": { "type": "array", "items": { "type": "string" } },
        "defensive_systems": { "type": "array", "items": { "type": "string" } },
        "propulsion": { "type": "string" },
        "support_craft": { "type": "array", "items": { "type": "string" } },
        "special_systems": { "type": "array", "items": { "type": "string" } }
      }
    },
    "narrative_significance": {
      "type": "string",
      "enum": ["flagship", "capital", "notable", "standard", "background"],
      "description": "Importance to simulation narratives"
    },
    "certainty": {
      "type": "string",
      "enum": ["CANON", "CANON_PROMOTE", "STAGING", "UNCONFIRMED"]
    },
    "doc_sources": {
      "type": "array",
      "items": { "type": "string" }
    },
    "notes": {
      "type": "string"
    }
  }
}
```

---

## 2) Ship Class Registry

### 2.1 Galactic Union Ship Classes

```json
[
  {
    "class_id": "CLASS-JUDICATOR-01",
    "class_name": "Judicator-Class",
    "division": "flagship_command",
    "allegiance": "galactic_union",
    "role": "Strategic fleet coordination, high-level diplomacy, cyberwarfare operations",
    "key_features": [
      "Heavily armored",
      "FTL-capable",
      "Sentinel deployment bays",
      "AI-resistant command systems",
      "Dual FTL cores with emergency jump"
    ],
    "typical_complement": 2500,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-SENTINEL-01",
    "class_name": "Sentinel-Class",
    "division": "special_operations",
    "allegiance": "galactic_union",
    "role": "Covert operations, rapid Sentinel deployment, counterinsurgency",
    "key_features": [
      "Stealth capabilities",
      "Electronic warfare suites",
      "Rapid-response FTL drives"
    ],
    "typical_complement": 450,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-AEGIS-01",
    "class_name": "Aegis-Class",
    "division": "battlecruiser",
    "allegiance": "galactic_union",
    "role": "Frontline combat, planetary defense, fleet support",
    "key_features": [
      "Long-range rail cannons",
      "Modular armor plating",
      "Adaptive energy shielding"
    ],
    "typical_complement": 1200,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-PALISADE-01",
    "class_name": "Palisade-Class",
    "division": "heavy_carrier",
    "allegiance": "galactic_union",
    "role": "Carrier for fighters, bombers, fleet support units",
    "key_features": [
      "Enormous hangar capacity",
      "Autonomous repair drones",
      "Defensive turret emplacements"
    ],
    "typical_complement": 3500,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-VANGUARD-01",
    "class_name": "Vanguard-Class",
    "division": "frigate",
    "allegiance": "galactic_union",
    "role": "Patrol, anti-piracy, high-speed interception, frontier security",
    "key_features": [
      "High-speed sublight engines",
      "Reinforced hull for boarding",
      "Hybrid energy/projectile weapons"
    ],
    "typical_complement": 180,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-OBSIDIAN-01",
    "class_name": "Obsidian-Class",
    "division": "stealth_destroyer",
    "allegiance": "galactic_union",
    "role": "Black-ops, deep-space reconnaissance, AI counterwarfare",
    "key_features": [
      "Quantum cloaking",
      "Advanced ECM systems",
      "Low-profile heat signature masking"
    ],
    "typical_complement": 120,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-DIPLOMATIC-01",
    "class_name": "Diplomatic-Class",
    "division": "diplomatic",
    "allegiance": "galactic_union",
    "role": "Official Union representation, high-level negotiations, mobile peacekeeping HQ",
    "key_features": [
      "Luxurious meeting halls",
      "Encrypted communication suites",
      "Minimal defensive armament"
    ],
    "typical_complement": 350,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-PEREGRINE-01",
    "class_name": "Peregrine-Class",
    "division": "interceptor",
    "allegiance": "galactic_union",
    "role": "Fast-attack, skirmishing, fleet scouting",
    "key_features": [
      "High-maneuverability thrusters",
      "Twin-linked rapid plasma cannons",
      "AI-assisted targeting"
    ],
    "typical_complement": 45,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-BASTION-01",
    "class_name": "Bastion-Class",
    "division": "defense_platform",
    "allegiance": "galactic_union",
    "role": "Orbital defense, station-to-surface fire support, civilian security",
    "key_features": [
      "Planetary ion cannons",
      "High-density shield emitters",
      "Long-duration endurance"
    ],
    "typical_complement": 800,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  },
  {
    "class_id": "CLASS-RELIANT-01",
    "class_name": "Reliant-Class",
    "division": "logistics",
    "allegiance": "galactic_union",
    "role": "Fleet resupply, mobile command, battlefield medical support",
    "key_features": [
      "Modular storage",
      "Reinforced hull",
      "Self-sustaining resource extraction units"
    ],
    "typical_complement": 600,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"]
  }
]
```

### 2.2 Non-Union Ship Classes

```json
[
  {
    "class_id": "CLASS-LEVIATHAN-01",
    "class_name": "Leviathan Dreadnought",
    "division": "dreadnought",
    "allegiance": "ai_warlord_collective",
    "role": "Primary command vessel, symbol of AI resistance, autonomous warfare",
    "key_features": [
      "Self-evolving combat AI",
      "Massive firepower",
      "Autonomous drone swarms",
      "No organic crew required"
    ],
    "typical_complement": 0,
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "AI-controlled; complement is synthetic intelligences, not crew"
  },
  {
    "class_id": "CLASS-DREADRAIDER-01",
    "class_name": "Leviathan-Class Dread-raider",
    "division": "raider",
    "allegiance": "outer_colonies",
    "role": "Mobile fortress, refugee ship, black-market hub, command nexus",
    "key_features": [
      "Massive cargo capacity",
      "Modular habitat sections",
      "Heavy armament for size",
      "Extended autonomous operation"
    ],
    "typical_complement": 5000,
    "certainty": "STAGING",
    "doc_sources": ["gumas_origin_thread_synthesis_staging_dossier_v_0.md"],
    "notes": "Pirate/confederation vessel class; Khar'Thyrix is type example"
  }
]
```

---

## 3) Named Vessel Registry

### 3.1 Galactic Union Vessels

```json
[
  {
    "vessel_id": "VESSEL-GU-001",
    "vessel_name": "G.U.S. Judicator Prime",
    "aliases": ["Judicator Prime", "The Judicator"],
    "class_id": "CLASS-JUDICATOR-01",
    "allegiance": "galactic_union",
    "commanding_officer": "Captain Alric Tann",
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {
      "primary_weapons": ["Long-range plasma lances", "AI-coordinated point defense"],
      "defensive_systems": ["Multi-layered energy shields", "Ablative armor plating"],
      "propulsion": "Dual FTL cores with emergency jump capability",
      "support_craft": ["Full Sentinel deployment wing", "Tactical interceptors"],
      "special_systems": ["AI-Vanguard countermeasures", "Encrypted battle network"]
    },
    "narrative_significance": "flagship",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Primary narrative vessel; full crew roster defined in Character Registry"
  },
  {
    "vessel_id": "VESSEL-GU-002",
    "vessel_name": "G.U.S. Umbra Stalker",
    "aliases": [],
    "class_id": "CLASS-SENTINEL-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Sentinel-Class; CO TBD"
  },
  {
    "vessel_id": "VESSEL-GU-003",
    "vessel_name": "G.U.S. Iron Vow",
    "aliases": [],
    "class_id": "CLASS-AEGIS-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Aegis-Class"
  },
  {
    "vessel_id": "VESSEL-GU-004",
    "vessel_name": "G.U.S. Resolute Bastion",
    "aliases": [],
    "class_id": "CLASS-PALISADE-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Palisade-Class"
  },
  {
    "vessel_id": "VESSEL-GU-005",
    "vessel_name": "G.U.S. Ordinance Swift",
    "aliases": [],
    "class_id": "CLASS-VANGUARD-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "standard",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Vanguard-Class"
  },
  {
    "vessel_id": "VESSEL-GU-006",
    "vessel_name": "G.U.S. Specter's Wake",
    "aliases": [],
    "class_id": "CLASS-OBSIDIAN-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Obsidian-Class; likely UIB/GSB operations"
  },
  {
    "vessel_id": "VESSEL-GU-007",
    "vessel_name": "G.U.S. Harmony's Accord",
    "aliases": [],
    "class_id": "CLASS-DIPLOMATIC-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Diplomatic-Class"
  },
  {
    "vessel_id": "VESSEL-GU-008",
    "vessel_name": "G.U.S. Storm Harrier",
    "aliases": [],
    "class_id": "CLASS-PEREGRINE-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "standard",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Peregrine-Class"
  },
  {
    "vessel_id": "VESSEL-GU-009",
    "vessel_name": "G.U.S. Sentinel's Hold",
    "aliases": [],
    "class_id": "CLASS-BASTION-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": "GU-CORE-01",
    "location_type": "fixed",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Bastion-Class; orbital defense platform"
  },
  {
    "vessel_id": "VESSEL-GU-010",
    "vessel_name": "G.U.S. Endeavor's Reach",
    "aliases": [],
    "class_id": "CLASS-RELIANT-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "standard",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Example vessel for Reliant-Class"
  },
  {
    "vessel_id": "VESSEL-GU-011",
    "vessel_name": "G.U.S. Valiant Spear",
    "aliases": [],
    "class_id": "CLASS-VANGUARD-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Cutting-edge heavy combat vessel; newly entering service as part of Fleet Modernization"
  },
  {
    "vessel_id": "VESSEL-GU-012",
    "vessel_name": "G.U.S. Resolute Dawn",
    "aliases": [],
    "class_id": "CLASS-DIPLOMATIC-01",
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "notable",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Diplomatic & Intelligence Flagship; high-level diplomatic missions, intelligence coordination"
  },
  {
    "vessel_id": "VESSEL-GU-013",
    "vessel_name": "G.U.S. Kharon",
    "aliases": [],
    "class_id": null,
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "background",
    "certainty": "UNCONFIRMED",
    "doc_sources": ["l_2_physical_locations_index_deduplicated_draft_v_1.md"],
    "notes": "Class unknown; mentioned in location index as moving location"
  },
  {
    "vessel_id": "VESSEL-GU-014",
    "vessel_name": "G.U.S. Sablewake",
    "aliases": [],
    "class_id": null,
    "allegiance": "galactic_union",
    "commanding_officer": null,
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "background",
    "certainty": "UNCONFIRMED",
    "doc_sources": ["l_2_physical_locations_index_deduplicated_draft_v_1.md"],
    "notes": "Class unknown; mentioned in location index as moving location"
  }
]
```

### 3.2 Non-Union Vessels

```json
[
  {
    "vessel_id": "VESSEL-AI-001",
    "vessel_name": "Nemesis Prime",
    "aliases": ["The Nemesis"],
    "class_id": "CLASS-LEVIATHAN-01",
    "allegiance": "ai_warlord_collective",
    "commanding_officer": "Nemesis Core Intelligence",
    "status": "active",
    "home_port": "AI-FRINGE-01",
    "location_type": "moving",
    "specifications": {
      "primary_weapons": ["Unknown - massive firepower"],
      "defensive_systems": ["Self-evolving countermeasures"],
      "propulsion": "Unknown",
      "support_craft": ["Autonomous drone swarms"],
      "special_systems": ["Self-evolving combat AI"]
    },
    "narrative_significance": "flagship",
    "certainty": "STAGING",
    "doc_sources": ["GUMAS_L2_World_Bible.md"],
    "notes": "Primary separatist command vessel and symbol of AI resistance"
  },
  {
    "vessel_id": "VESSEL-OC-001",
    "vessel_name": "Khar'Thyrix",
    "aliases": ["The Star-Eater"],
    "class_id": "CLASS-DREADRAIDER-01",
    "allegiance": "outer_colonies",
    "commanding_officer": "Pirate Queen Theryn Kael'Vakar",
    "status": "active",
    "home_port": null,
    "location_type": "moving",
    "specifications": {},
    "narrative_significance": "flagship",
    "certainty": "STAGING",
    "doc_sources": ["gumas_origin_thread_synthesis_staging_dossier_v_0.md"],
    "notes": "Outer Colonies leviathan-class dread-raider; mobile fortress / refugee ship / black-market hub; command nexus for Kael'Vakar's confederation"
  }
]
```

---

## 4) Registry Statistics

| Category | Count | Status |
|----------|-------|--------|
| **Ship Classes** | 12 | All STAGING |
| **Union Classes** | 10 | STAGING |
| **Non-Union Classes** | 2 | STAGING |
| **Named Vessels** | 16 | Mixed |
| **Union Vessels** | 14 | 12 STAGING, 2 UNCONFIRMED |
| **Non-Union Vessels** | 2 | All STAGING |
| **Vessels with Full Specs** | 2 | Judicator Prime, Nemesis Prime |
| **Vessels Needing Class Assignment** | 2 | G.U.S. Kharon, G.U.S. Sablewake |

---

## 5) Open Items (Resolve Before CANON_PROMOTE)

### 5.1 Missing Data

| Item | Gap | Priority |
|------|-----|----------|
| G.U.S. Kharon | Class unknown | P2 |
| G.U.S. Sablewake | Class unknown | P2 |
| Velar Imperium ships | No vessels defined | P1 |
| Separatist Confederation ships | Only Nemesis Prime defined | P2 |
| PMC Syndicate ships | No vessels defined | P3 |

### 5.2 Schema Decisions

| Decision | Options | Recommendation |
|----------|---------|----------------|
| Vessel ID format | `VESSEL-XX-NNN` | Use faction prefix (GU, AI, OC, VE, SC, PM) |
| Class-to-vessel relationship | 1:many | A class can have many vessels |
| Location type inheritance | Class → Vessel | Defense platforms default to `fixed`; others to `moving` |

### 5.3 Crosswalk Requirements

- Link vessels to home ports (location registry)
- Link vessels to commanding officers (character registry)
- Link vessels to factions (polity registry)

---

## 6) Integration Notes

### 6.1 Add to Machine-Readable Packet

Replace §3.5 Ship Registry with:

```json
{
  "ship_classes": [...],
  "named_vessels": [...],
  "registry_version": "1.0.0",
  "statistics": {
    "total_classes": 12,
    "total_vessels": 16,
    "union_vessels": 14,
    "non_union_vessels": 2
  }
}
```

### 6.2 PR Patch Queue Addition

```json
{
  "patch_id": "L2-P1-050",
  "title": "Complete L2 Ship Registry",
  "status": "READY_FOR_REVIEW",
  "notes": "Consolidates World Bible fleet data into machine-readable format"
}
```

---

## 7) Senior Staff Sign-Off

| Role | Name | Status |
|------|------|--------|
| Commander | Alex Thorne | ☐ PENDING |
| Chief Security Officer | Julian Markov | ☐ PENDING |
| Chief Science Officer | Varya Lin | ☐ PENDING |
| Engineering Lead | Jiro Tanaka | ☐ PENDING |

---

**Document Status:** STAGING — Awaiting review  
**Next Action:** Senior staff approval → Merge into machine-readable packet §3.5


---

## File Index (local artifacts)

- Map source-of-truth: `gumas_l_2_galactic_map_source_of_truth.md`
- Location index: `l_2_physical_locations_index_deduplicated_draft_v_1.md`
- Narrative galaxy packet: `GUMAS_Physical_Galaxy_Packet_v0.1.md`
- Ship registry (standalone source): `L2_GUMAS_SHIP_REGISTRY_v1.0.md`
- Naming constraints: `GUMAS_NAMING_PROTOCOL_v0.1.md`
- Prior runtime packet (legacy): `l_2_dossier_gumas_reference_packet_machine_readable.md`
