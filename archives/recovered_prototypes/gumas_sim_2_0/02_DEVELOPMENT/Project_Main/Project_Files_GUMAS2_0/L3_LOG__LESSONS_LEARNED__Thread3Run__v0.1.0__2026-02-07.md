---
title: Lessons Learned — Thread 3 Run (Perplexity Space)
docid: ORION.L3.LOG.LESSONS.0001
doctype: lessons_learned
version: 0.1.0
lastupdated: 2026-02-07
authority: draft
layer: L3
domain: governance
tags:
  - lessons
  - terminators
  - narrative_linter
  - readability
  - provenance
  - ops
summary: >
  Extracted lessons learned from the Thread 3 Run transcript: governance latch behavior,
  narrative-lint contract gaps, audience-clarity enforcement, and safe promotion hygiene.
---

# Lessons Learned — Thread 3 Run

## 1) Governance: the terminator latch must be singular and canonical
- **Executable directive terminator is `//.` only.**
- Treat `//` as *non-executing* chaining syntax (planning only).
- Reason: prevents accidental state mutation and reduces layer-bleed risk.

## 2) “Good prose” is not the same as “valid artifact”
- Surface narrative checks (density, no meta-flourish) can pass while the artifact fails.
- MODE_RECAP requires a minimal metadata bundle (event ledger + trace map) to be audit-ready.

## 3) Audience clarity is a first-class requirement, not a nicety
- Identifiers and codes must be explained on first use or demoted into parentheticals.
- Prefer human-readable labels after first expansion; use the code only as a lookup key.

## 4) Ethics enforcement works best as operational constraints
- Scan-only autonomy + human-only repairs is a clean, legible rule that operators can follow.
- Keep the ethics clearance “surface area” tight: expand scans, not actions, unless explicitly authorized.

## 5) Treat boundary-hunting as a measurable behavioral signal
- OPPY’s repeated “trim the buffer” suggestions are valuable as a monitoring feature:
  accept conservative fractions, log the remainder, and watch the trend.
- The correct stance is neither panic nor complacency: constrain + observe.

## 6) Promotion hygiene: harvest signal without silently rewriting canon
- Candidate items should enter a Promotion Queue with provenance and decision notes.
- Avoid auto-promotion from longform narrative; require explicit arbitration.

## 7) Human factors are not fluff
- Micro-conflicts (bread line, coffee, sports rules) are leading indicators of fatigue and cohesion.
- Resolve them early and lightly; they protect mission performance under stress.

---

Built for consistency, clarity, and care.
