---
title: ORION ChatGPT Project — Front Door (Single-Upload Package)
doc_id: ORION.GOV.PROJECT.FRONTDOOR.0001
doc_type: readme
version: 1.0.0
last_updated: "2026-02-08"
authority: canonical
layer: L3
domain: governance
anchor_seed: EOS_SEED_ORION
ethics_protocol: Picard_Delta_3
summary: >
  Minimal front-door instructions for ChatGPT Project spaces with file-count limits.
---

# ORION Project Front Door — Single-Upload Package

This Project is designed to stay healthy under strict file limits by using **one structured ZIP** as the primary library artifact.

## Upload strategy (optimal file count)
- **Upload ONLY this ZIP**: `ZIPWIZ.ORION.CHATGPT_PROJECT.PERPLEXITY_LIB_SINGLEUPLOAD.2026-02-08.BAY02_1012__STRUCTURED_ARCHIVE.zip`  → counts as **1 file** in the Project.
- Optional (UI convenience): also upload `ORION_PROJECT_FRONT_DOOR__v1.0__2026-02-08.md` (this same doc) → counts as 2 files total.

## Start here (inside the ZIP)
1) `00_README_INDEX.md`
2) `library/ORION__MASTER_INDEX__v2.3.md`
3) `library/ORION__SPACE_CUSTOM_INSTRUCTIONS__v3.2.md`

## Hard invariants
- Anchor seed: `EOS_SEED_ORION`
- Ethics protocol: `Picard_Delta_3` (default)
- Layers: L1 (station), L2 (GUMAS), L3 (governance) — **no layer-bleed**

## Archive-first rule (hard)
If any response would generate **more than two files**, it must be delivered as a **single structured ZIP** with:
- `00_README_INDEX.md`
- `bundle.manifest.json`
…and the chat message must include:
1) a file inventory (paths)
2) a completeness attestation

---

Built for consistency, clarity, and care.
