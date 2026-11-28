# CANON INDEX — L2 Primacy & Tie-Break Rules (Staging)

## Purpose
This file defines primacy (tie-break) rules for deduplication and conflict resolution inside the GUMAS (Galactic Union Multi-Agent Simulation) staging bay.
It prevents silent merges and ensures auditability.

## Format rule (engine ingestion)
Any document intended to be consumed by the simulation engine MUST be shipped as a **paired bundle** per:
- `ORION.L3.DOCFORMAT.PAIRING.0001` (DOC_PAIRING_PROTOCOL)

Unpaired Markdown (Markdown (MD)) documents MAY exist, but MUST be treated as **human reference only** until upgraded.

## Primacy order (highest wins)
1. **Explicit authorities** for the relevant slice (e.g., “Source of Truth” map docs, authoritative indexes)
2. **Indexes / registries** (entity registry, schema registry, reconciliation tables)
3. **L2 runtime packets** (machine-readable run / tag / promote rules)
4. **Narrative / synthesis dossiers** (editorial summaries, origin narratives)
5. **Ad-hoc notes / excerpts** (working notes, partial transcripts)

## Tie-break rules (when two items compete)
If two candidates address the same subject and are both eligible for ingestion:
1) **Authority tier** wins (`authority` > `revision` > `draft` > `duplicate`).  
2) If authority tier ties, **higher precedence** wins (numeric).  
3) If precedence ties, **higher SemVer (Semantic Versioning)** wins.  
4) If SemVer ties, the newer `lastupdated` wins.  
5) If still tied: treat as a conflict requiring arbitration (do not silently merge).

## Conflict handling rules
- Never erase history: keep both versions; mark one as superseded.
- If neither version is designated canon elsewhere, propose a merge with a Decision Note.
- Layer separation is mandatory:
  - L1 (Layer 1) realism stays physically plausible.
  - L2 (Layer 2) simulation logic can be abstract but MUST NOT leak into L1 as literal events.
  - L3 (Layer 3) symbolic governance can arbitrate but SHOULD NOT rewrite L1 facts.

## Promotion gate (minimum)
An item may enter the Promotion Queue only if it has:
- Stable filename + version
- Clear layer tag (L1/L2/L3)
- No unresolved template tokens (or tokens are explicitly TODO-labeled)
- A provenance note: where it came from, and what it supersedes
- If engine-consumed: valid paired bundle (`.md` + `.data.json` + `.schema.json`)

---
Built for consistency, clarity, and care.
