---
title: ORION Workshop & Forge Run Gates — Phase Declaration + Release Lint
docid: ORION.L3.WORKSHOPGATES.0001
doctype: protocol
version: 1.0.1
lastupdated: 2026-02-13
authority: canonical
layer: L3
domain: governance
tags:
  - workshop
  - forge
  - determinism
  - release
  - ssot
  - audit
  - runclass
summary: >
  Hard gates that prevent scope drift and non-compliant releases. Requires explicit phase
  declaration per run, enforces truth-in-labeling (Workshop pass vs Forge run), blocks
  “shippable” packaging unless the audit spine and required governance artifacts are present,
  and selects run-class by policy triggers (not by user wording).
relateddocs:
  - ORION.CORE.WORKSHOP.0001
  - ORION.CORE.FORGE.0001
  - ORION.ARCH.CONTRACT.0001
  - ORION.GOV.DRIFTPROTOCOL.0002
  - ORION.L3.NARRSTYLE.STRICT.0001
---

# ORION Workshop & Forge Run Gates — Phase Declaration + Release Lint (v1.0.1)

## 0) Purpose

Prevent two classes of failure:

1. **Scope drift**: labeling an intake/scan as a “complete pass” or “Forge run.”

2. **Non-compliant releases**: shipping multi-file outputs without the required audit spine, governance logs, and deterministic receipts.

This protocol is **L3 governance**. It constrains how work is labeled, packaged, and promoted.

It does **not** overwrite L1 realism or L2 simulation facts.

### Change log

- **v1.0.1**: Adds **Run-Class Resolver** so process selection is **policy-driven**, not dependent on user phrasing.

---

## 1) Core rule: Phase declaration is mandatory

Every run MUST declare its phases before producing outputs.

### Allowed phases (ordered)

- **INTAKE**: stage inputs; do not assume completeness.

- **SCAN**: bounded heuristic scan (PII/threat/structure) with size caps.

- **DEEP_SCAN**: expanded scanning ONLY when triggered (see §7).

- **DEEP_PARSE**: component inventory + structure extraction + reference mapping.

- **FORGE**: reassembly into ORION/GUMAS modules (specs, seams, dependency graph).

- **PATCH**: minimal reversible diffs to fix issues discovered in FORGE.

- **RELEASE**: produce a shippable bundle that passes the Release Linter (§5).

### Phase header (required)

Every report / README MUST include a single line like:

PHASES: INTAKE + SCAN + RELEASE

---

## 2) Run-Class Resolver (process selection is NOT based on wording)

**Hard rule:** the run-class is selected by **policy triggers derived from inputs**, not by natural-language semantics

like “workshop pass” vs “complete pass.”

### 2.1 Run classes

- **RUN_WORKSHOP_BASE**: INTAKE + SCAN (+ RELEASE if output >2 files)

- **RUN_WORKSHOP_PLUS**: RUN_WORKSHOP_BASE + targeted validations (schema checks, cross-doc refs)

- **RUN_FORGE_REQUIRED**: RUN_WORKSHOP_PLUS + DEEP_PARSE + FORGE (minimum viable Forge, §6)

- **RUN_FORGE_FULL**: RUN_FORGE_REQUIRED + PATCH (if warranted) + RELEASE

### 2.2 Resolver algorithm (deterministic)

Determine required run-class by taking the **maximum** severity required by triggers:

1. Compute triggers from staged inputs (see §2.3).

2. Map triggers → minimum run-class (see §2.4).

3. Apply explicit override **only via command grammar** (see §2.5).

4. Emit RUN_CLASS: line in README and RUN_LOCK.json.

### 2.3 Trigger extraction (input-driven)

Triggers are computed from staged inputs only (no assumptions about off-stage library):

- **T_ARCHIVE_PRESENT**: any .zip/.tar/.7z present

- **T_CODE_PRESENT**: any .py/.js/.ts/.sh/.exe/.jar present (treated as text; never executed)

- **T_SCHEMA_PRESENT**: any *.schema.json present

- **T_MANIFEST_PRESENT**: any manifest file present (bundle.manifest.json, staging manifests, etc.)

- **T_CROSSREFS_PRESENT**: documents contain explicit docids or file references

- **T_MULTI_VERSION_COLLISION**: multiple versions of same semantic artifact staged

- **T_MANIFEST_MISMATCH**: hash/size/path mismatch vs manifest (requires manifest)

- **T_GOVERNANCE_MUTATION**: changes to anchors, layer contracts, ethics protocols, or SSOT pointers

- **T_USER_EXPLICIT_FORGE**: explicit command override (see §2.5)

- **T_USER_EXPLICIT_WORKSHOP**: explicit command override (see §2.5)

### 2.4 Trigger → minimum run-class mapping

- If **T_MANIFEST_MISMATCH** or **T_GOVERNANCE_MUTATION**: minimum = **RUN_FORGE_FULL**

- Else if **T_CODE_PRESENT** or **T_SCHEMA_PRESENT** or **T_ARCHIVE_PRESENT**: minimum = **RUN_FORGE_REQUIRED**

- Else if **T_CROSSREFS_PRESENT** or **T_MULTI_VERSION_COLLISION** or **T_MANIFEST_PRESENT**: minimum = **RUN_WORKSHOP_PLUS**

- Else: minimum = **RUN_WORKSHOP_BASE**

### 2.5 Explicit overrides (command grammar only)

Natural language is **not** an override channel.

Overrides MUST use ORION command grammar and end in //.:

- +FORGE//. → force **RUN_FORGE_REQUIRED** (or higher if a higher class is already required)

- +FORGE.FULL//. → force **RUN_FORGE_FULL**

- +WORKSHOP//. → force **RUN_WORKSHOP_BASE** *only if no safety trigger requires higher*

- +WORKSHOP.PLUS//. → force **RUN_WORKSHOP_PLUS** *only if no safety trigger requires higher*

Safety triggers (manifest mismatch, governance mutation, quarantine) always win.

---

## 3) Truth-in-labeling gates (no “complete pass” drift)

### Label definitions (hard)

- **Workshop pass** = RUN_WORKSHOP_BASE or RUN_WORKSHOP_PLUS

- **Forge run / Complete pass** = RUN_FORGE_REQUIRED or RUN_FORGE_FULL

### Forbidden claims

A run that is not RUN_FORGE_REQUIRED or RUN_FORGE_FULL MUST NOT be labeled:

- “complete pass”

- “full scope”

- “forge-grade”

### Required disclosure

If dependencies are referenced but not present in the staged set, they MUST be described as:

- **UNOBSERVED / UNKNOWN**, never “missing from the project.”

---

## 4) SSOT discipline (automatic, logged)

When multiple candidate sources exist for the same semantic artifact:

1. **Highest semantic version wins** (e.g., v0.5 supersedes v0.3).

2. If versions are equal/ambiguous: **newest date wins** (YYYY-MM-DD in filename or metadata).

3. If still ambiguous: **stable tie-break** using deterministic sort order (path, then SHA-256).

### ADR-lite requirement

Every SSOT decision MUST emit an ADR-lite record:

ADR__SSOT_SELECTION__<TOPIC>__####.md

The ADR-lite MUST include:

- candidates

- selection rule used

- implications (what becomes deprecated, what remains for diff only)

---

## 5) Release Linter (ship / no-ship gate)

Any output containing **more than 2 files** MUST be delivered as a **Structured ZIP** and MUST include:

### Required root files

- 00_README_INDEX.md

- bundle.manifest.json

### Required audit spine (minimum)

- RUN_LOCK.json (replay capsule: seed, inputs, versions/identifiers, run-class)

- BUILD_RECEIPT.json (environment + checks)

- AUDIT_SPINE.json (timeline of actions + decisions)

### Required governance skeleton (minimum)

- STAGING_MANIFEST.json (staged inputs + hashes + byte counts)

- CONFLICT_MATRIX.md (known conflicts, collisions, or ambiguities)

- DRIFT_LOG.md (what changed; what was normalized; what was only noted)

- PROMOTION_QUEUE.md (what is eligible for promotion and why)

- FACT_INFERENCE_ASSUMPTION_LOG.md (explicit boundary between observation and reasoning)

### Release outcome

- If ALL required files exist: **GO — Shippable**

- If ANY required file is absent: **NO-GO — Non-shippable**

- Still emit partial artifacts, but do not label as “release” or “shippable.”

---

## 6) Forge deliverables checklist (minimum viable Forge)

A run may only claim “Forge run / complete pass” if it produces:

- **Component Inventory** (what exists, where, and why it matters)

- **Dependency Graph** (who depends on what; include referenced-but-unobserved)

- **Flow Map** (entrypoints + major logic paths)

- **Seams & Faultlines** (places likely to drift, break, or cause layer bleed)

- **Module Specs** (ORION/Aurora + GUMAS modules, each with I/O contracts)

- **Patch List** (minimal reversible diffs; no silent rewrites)

---

## 7) Deep scan triggers (avoid always-on heaviness)

Default is bounded **SCAN**. Escalate to **DEEP_SCAN** only when any trigger fires:

- manifest mismatch (hash/size/path anomalies)

- quarantine flags (suspicious content signatures)

- ethics mutation (changes to anchors, governance, or layer contracts)

- explicit user command requesting deep scan

- untrusted executables/scripts appear in staged inputs

---

## 8) Determinism requirements (for any “run”)

A run MUST be replayable:

- Seed derived from EOS_SEED_ORION + stable hash of staged inputs.

- Stable ordering (sorted lists, deterministic iteration).

- No wall-clock dependence unless explicitly allowed and logged.

- Pin identifiers/versions for any modules used in the run.

- Never unzip the same archive twice in one run.

---

## 9) Practical templates

### Recommended Structured ZIP layout

```
00_README_INDEX.md
bundle.manifest.json
01_INPUTS/
02_NORMALIZED/
03_REPORTS/
04_INDICES/
05_GOVERNANCE/
06_RECEIPTS/
```

### Minimal governance file stubs (if nothing to report)

Governance files may be “empty but present” with headers and “No findings” lines.

Absence is not allowed for releases.
