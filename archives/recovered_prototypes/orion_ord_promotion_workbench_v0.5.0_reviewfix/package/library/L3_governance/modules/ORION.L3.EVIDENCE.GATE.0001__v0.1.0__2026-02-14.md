---
title: ORION Evidence Gate — Evidence-First Claim Discipline
docid: ORION.L3.EVIDENCE.GATE.0001
doctype: module
version: 0.1.0
lastupdated: 2026-02-14
authority: draft
layer: L3
domain: governance
tags:
  - evidence
  - receipts
  - auditability
anchors:
  - EOS_SEED_ORION
ethics:
  protocol: Picard_Delta_3
summary: >
  Minimal enforcement rules that prevent unsupported claims about staged inputs and prevent PASS/FAIL style
  assertions without an auditable mini-receipt (method + limits + counts).
---

# ORION Evidence Gate — Evidence-First Claim Discipline

## Scope
Applies to any output that:
1) makes claims about staged inputs (files/archives), or
2) asserts status claims (PASS/FAIL/REWRITE), or
3) recommends promotion/shipping.

## Hard rules (must follow)
1) **No claim without a pointer.**
   If you assert something about an input, include a pointer (file path or ZIP member path).
   If you cannot point, label it **UNKNOWN** or **ASSUMPTION**.

2) **No PASS/FAIL/REWRITE without a mini-receipt.**
   Any status claim MUST include:
   - **method** (what check ran),
   - **limits** (caps/scope),
   - **counts** (what was scanned/flagged).

3) **No “absence” claims without exhaustive method.**
   Forbidden: “no issues found”, “guaranteed”, “clean”.
   Use bounded language instead, including the scan limits.

4) **No “promotion-ready” without evidence pointers.**
   Promotion recommendations MUST cite the specific files/paths they rely on.

## Output posture
Prefer short, specific statements over prose. Missing specificity is not filled with narrative; it is reported as UNKNOWN with the missing artifact named.

Built for consistency, clarity, and care.
