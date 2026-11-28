---
title: ORION/GUMAS Paired Document Format Protocol (Markdown + JSON Sidecars)
docid: ORION.L3.DOCFORMAT.PAIRING.0001
doctype: protocol
version: 0.1.0
lastupdated: 2026-02-08
authority: draft
layer: L3
domain: governance
anchor_seed: EOS_SEED_ORION
ethics_protocol: Picard_Delta_3
tags:
  - ingestion
  - document-format
  - schemas
  - auditability
  - anti-drift
summary: >
  Defines the canonical "paired document" format for any module consumed by the simulation engine:
  a human-readable Markdown wrapper plus machine-readable JSON sidecars and schemas.
relateddocs:
  - ORION.ARCH.CONTRACT.0001
  - ORION.ENT.REGISTRY.0001
---

# ORION/GUMAS Paired Document Format Protocol
**Status:** draft (staging)  
**Applies to:** any document intended to be consumed by the simulation engine  
**Format:** Markdown (MD) wrapper + JSON (JavaScript Object Notation) sidecars + JSON Schema validation

## 0. Purpose
This protocol makes the “Option A” pattern official: every engine-consumed module is shipped as a **paired bundle**:
1) a human-readable Markdown file, and  
2) a machine-readable JSON payload file (plus a schema).

The goal is to reduce symbolic drift, parsing ambiguity, and precedence confusion while keeping the documentation pleasant for humans.

## 1. Normative language
The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are to be interpreted as requirements levels.

## 2. Required artifacts (the “paired bundle”)
For an engine-consumed module **M**, the bundle MUST include:

- `M.md`  
  Human-readable wrapper: narrative, intent, examples, and *normative rules* written for reviewers.
- `M.data.json`  
  Machine payload: the only file the engine should ingest for state changes.
- `M.schema.json`  
  JSON Schema contract that validates `M.data.json`.

Optional but recommended:
- `M.html` (rendered wrapper for cross-platform viewing)
- `M.pdf` (polished export for printing / review)
- `M.examples.json` (golden test vectors)

### 2.1 Backward compatibility
Markdown-only documents MAY exist in the repository, but they MUST be treated as **human reference only** unless they are upgraded to the paired bundle format.

## 3. Deterministic naming & versioning
All bundle files MUST share the same stem.

Recommended deterministic stem pattern:
`L{N}_{DOMAIN}__{Subject}__v{X.Y.Z}__YYYY-MM-DD__{BAYID}_{HHMM}`

Examples:
- `L2_MAP__LOCATION_AUTHORITY_TABLE__v0.1.0__2026-02-08__BAY02_0814.md`
- `L2_MAP__LOCATION_AUTHORITY_TABLE__v0.1.0__2026-02-08__BAY02_0814.data.json`
- `L2_MAP__LOCATION_AUTHORITY_TABLE__v0.1.0__2026-02-08__BAY02_0814.schema.json`

SemVer (Semantic Versioning) guidance:
- Patch bumps (0.1.0 -> 0.1.1): typo fixes, clarifications, non-semantic changes.
- Minor bumps (0.1.0 -> 0.2.0): additive fields, new enum values, backward compatible expansions.
- Major bumps (0.x.y -> 1.0.0): breaking schema changes or governance changes.

## 4. Mandatory metadata (governance)
### 4.1 Markdown wrapper metadata
`M.md` MUST include YAML (YAML Ain’t Markup Language) front matter declaring at minimum:
- `docid`, `doctype`, `version`, `lastupdated`
- `layer` (L1/L2/L3)
- `domain` (map/lore/system/governance/etc.)
- `authority` (draft/duplicate/revision/authority)
- `anchor_seed: EOS_SEED_ORION`
- `ethics_protocol: Picard_Delta_3`
- `summary`

### 4.2 Machine payload envelope
`M.data.json` MUST conform to a common envelope structure (see Appendix A) that includes:
- `envelope.docid` matching the Markdown `docid`
- `envelope.version` matching the Markdown version
- `envelope.layer`, `envelope.domain`, `envelope.authority`
- `envelope.anchor_seed` and `envelope.ethics_protocol`
- `envelope.precedence` (integer) OR `envelope.precedence_tier` (enum)
- `envelope.conflict_policy` (override | merge | error)
- `payload` (domain-specific object)

## 5. Parsing rules (what the engine reads)
The simulation engine MUST:
- ingest **only** `M.data.json` for operational state changes;
- validate `M.data.json` against `M.schema.json` before accepting it;
- treat `M.md` as explanatory context unless a separate lint pipeline is explicitly implemented.

## 6. Conflict resolution & precedence
To prevent “who wins?” ambiguity, `M.data.json` MUST declare precedence in machine terms.

### 6.1 Recommended tiers
- `authority`: top-level source of truth for a domain slice
- `revision`: a newer candidate that may supersede earlier drafts
- `draft`: non-binding proposal
- `duplicate`: provenance-only copy

### 6.2 Hard rules
- If two accepted payloads conflict and both have `conflict_policy: error`, the engine MUST halt ingestion and surface a conflict report.
- If one payload has strictly higher precedence, `override` MAY be applied automatically (but MUST be logged).
- `merge` MUST be deterministic (stable sort + stable rules). If deterministic merge is not implemented, treat `merge` as `error`.

## 7. Normative vs descriptive separation (anti-vibes safeguard)
The Markdown wrapper SHOULD separate:
- **Normative Rules** (what MUST be enforced), from
- **Notes / Examples** (descriptive, non-binding).

A recommended heading pattern:
- `## Rules (Normative)`
- `## Notes (Non-normative)`
- `## Examples (Non-normative)`

## 8. Validation requirements
`M.schema.json` MUST validate at minimum:
- required envelope fields (docid/version/layer/domain/anchor/ethics)
- payload type constraints
- enum constraints for zones/tiers/policies where applicable

The engine SHOULD also enforce:
- uniqueness of IDs in payload arrays (e.g., location IDs)
- referential integrity against `ORION.ENT.REGISTRY.0001` when relevant

## 9. Ingestion pipeline (reference algorithm)
Non-executable outline:

1) Discover bundles by matching `.data.json` files.  
2) Locate sibling `.schema.json` with the same stem.  
3) Validate data against schema.  
4) Validate envelope invariants:
   - anchor seed matches `EOS_SEED_ORION`
   - ethics protocol matches `Picard_Delta_3`
   - layer is one of L1/L2/L3
5) Apply conflict policy + precedence against currently accepted state.  
6) Write an append-only audit entry (docid, version, hash, decision).

## 10. Migration plan (staging -> canon)
- New modules MUST be created as paired bundles from day one.
- Existing Markdown-only modules SHOULD be upgraded opportunistically:
  - extract an explicit machine payload (`.data.json`)
  - define a schema (`.schema.json`)
  - keep the Markdown as the interpretive wrapper

---

## Appendix A: Common Document Envelope Schema
A repository-wide schema file SHOULD exist and be referenced by domain schemas.

This staging bay provides a first draft at:
`L3_SCHEMA__ORION_DOCUMENT_ENVELOPE__v0.1.0__2026-02-08__BAY02_0814.schema.json`

---

Built for consistency, clarity, and care.
