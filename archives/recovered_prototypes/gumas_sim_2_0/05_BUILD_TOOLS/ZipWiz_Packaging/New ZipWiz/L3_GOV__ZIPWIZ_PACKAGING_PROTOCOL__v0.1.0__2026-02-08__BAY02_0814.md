---
title: ZIPWIZ Packaging and Export Protocol
docid: ORION.L3.GOV.ZIPWIZ.PACKAGING.0001
doctype: protocol
version: 0.1.0
lastupdated: 2026-02-08
authority: approved
layer: L3
domain: governance
anchor_seed: EOS_SEED_ORION
ethics_protocol: Picard_Delta_3
tags:
  - zipwiz
  - packaging
  - export
  - bundles
  - manifests
summary: >
  Defines ZipWiz as the canonical packaging tool for ORION/GUMAS staging exports.
  ZipWiz MAY compress and seal bundles, but MUST NOT change engine-consumable semantics.
---

# ZIPWIZ Packaging and Export Protocol (v0.1.0)

## 0) Scope
This protocol governs **how files are packaged and transported** across the ORION ecosystem.

It does **not** define simulation truth. Simulation truth lives in validated `.data.json` payloads.

## 1) Definitions (normative)
### 1.1 Document Bundle (engine-consumable unit)
A **Document Bundle** is the smallest unit the simulation engine recognizes:

- `{name}.md` (human wrapper; governance + narrative)
- `{name}.data.json` (machine payload; engine-ingested)
- `{name}.schema.json` (validation contract; required for ingestion)

**Hard rule:** The engine MUST ingest only `.data.json`, validated by `.schema.json`.

### 1.2 Package Bundle (transport unit)
A **Package Bundle** is a zip (or tar) container produced by ZipWiz for transfer, archival, or promotion.
It contains one or more Document Bundles plus indices/manifests.

**Hard rule:** Packaging MUST NOT alter meanings or IDs.

## 2) ZipWiz role in the pipeline (normative)
ZipWiz is authorized to perform:
- Archive analysis (counts, depth, nested archives, duplicates)
- Compression and bundling for exports
- Repository archive audits (space + duplicate detection)
- Optional extraction into a staging directory **when used for inspection**

ZipWiz is **not** authorized to:
- rewrite `.data.json` payloads
- rename docids, entity IDs, or map IDs
- reorganize canonical paths inside a promoted repo without simultaneously updating manifests

## 3) Required Package Bundle structure (normative)
Every Package Bundle MUST include:

### 3.1 Root files
- `bundle.manifest.json` (required; validates against `bundle.manifest.schema.json`)
- `bundle.manifest.schema.json` (required)
- `STAGING_MANIFEST.json` (recommended when exporting from staging)
- `L3_INDEX__ORION_MASTER_INDEX__*.data.json` (recommended)

### 3.2 Document Bundles
Each Document Bundle MUST appear as a trio of files in the package.
If a Document Bundle is missing any member of the trio, the bundle is **invalid for ingestion**.

## 4) Beacon capsules (recommended, not engine-required)
When operating in Beacon mode, a Package Bundle SHOULD include:
- `ZIPWizard_Universal_Beacon_Capsule.json` (export intent + channels)
- `ZIPWizard_Handshake_Archy.json` (handoff + seal state)

These files support continuity transfer and auditability, but are not required for engine ingestion.

## 5) Safe optimization rules
ZipWiz MAY:
- remove exact duplicate files inside an export archive **only if**
  - `bundle.manifest.json` continues to reference the kept path, and
  - provenance is recorded (Decision Note) in `DRIFT_LOG.md` or bundle notes.

ZipWiz MUST NOT:
- flatten directory structures if any manifest uses relative paths that would break
- “organize by file type” inside a canonical repo snapshot (it can do this only in a local inspection workspace)

## 6) Recommended enforcement checks
A packaging run SHOULD produce a report containing:
- `paired_bundle_check`: for every `{name}.data.json`, confirm sibling `.md` and `.schema.json`
- `schema_validation_check`: validate every `.data.json` against its schema
- `hash_index`: sha256 of every file listed in `bundle.manifest.json`
- `duplication_report`: any identical hashes across distinct paths

## 7) Operational note
ZipWiz is a **transport and audit layer**. The simulation engine should treat ZipWiz output as a container and rely on:
- primacy indices
- doc envelope + domain schemas
- explicit authority tiers

---

Built for consistency, clarity, and care.
