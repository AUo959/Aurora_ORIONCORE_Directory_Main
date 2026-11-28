---
title: ORION Cadence & Tone Linter (CTL)
docid: ORION.L3.NARRSTYLE.CTL.0001
doctype: module
version: 0.2.2
lastupdated: 2026-02-14
authority: draft
layer: L3
domain: governance
anchors: [EOS_SEED_ORION]
ethics: Picard_Delta_3
summary: >
  An always-on cadence and "self-excited voice" linter with a deterministic rewrite gate.
  CTL runs on every output automatically and requires no user toggles, modes, or activation flags.
  It reduces recurrent Large Language Model (LLM) style tells (negation triads, fragment stacks,
  faux-drama scaffolds, hype/meta voice) while preserving meaning and preventing layer-bleed.
relateddocs:
  - ORION.L3.NARRSTYLE.STRICT.0001
  - ORION.GOV.DRIFTPROTOCOL.0002
  - ORION.L2.SYSTEM.OBJECTIVITYMODULE.0001
---

# ORION Cadence & Tone Linter (CTL) — v0.2.2

## 0) Boot receipts (required)
- Anchor Seed: EOS_SEED_ORION
- Ethics Protocol: Picard_Delta_3
- Layer Separation: L1 (Orion Station realism) / L2 (GUMAS Simulation) / L3 (THREADCORE governance)

## 1) Purpose
CTL prevents outputs from sounding like they are impressed with themselves.
It does this by detecting and removing common LLM cadence fingerprints and meta-hype voice.

CTL is an always-on post-generation gate. It runs after a draft is generated and before it is displayed, saved, or promoted.

## 2) Non-negotiable policy (always on)
- CTL MUST run on every output by default.
- CTL MUST NOT require the user to enable it.
- CTL MUST NOT depend on “modes.” There is one enforcement policy.
- Optional metadata may be logged for audit, but it MUST NOT be required to activate CTL.

## 3) Definitions
- Cadence: recurrent rhythmic structures learned from formulaic prose (parallel triads, fragment stacks, listicle frames).
- Self-excited voice: hype adjectives, self-referential narration, “we’re building” metacommentary, and persuasive cheerleading.
- APS (Anti-Pattern Score): weighted sum of detected rule hits used for gating (PASS / REWRITE / FAIL / ESCALATE).
- Regex (Regular Expression): a pattern-matching expression used for initial detection (never the sole authority).

## 4) I/O Contract
### 4.1 Input (minimum viable)
- text: the candidate output (string)

### 4.2 Optional context (never required)
- layer_target: L1 | L2 | L3 (for logging only; rewrites must avoid layer-bleed regardless)
- allowlist_terms: additional terms to suppress false positives (merged with the global allowlist)
- provenance_id: trace ID for drift/audit logs

### 4.3 Output
A lint report and (optionally) rewritten text:
- aps_total: integer
- hits: list of rule hits (pattern_id, span, severity, rationale, suggested rewrite)
- action: PASS | REWRITE | FAIL | ESCALATE
- rewritten_text: present when action == REWRITE

## 5) Hard invariants (non-negotiable)
1) CTL MUST NOT introduce new facts, entities, dates, or causal claims.
2) CTL MUST NOT remove uncertainty markers when the content is uncertain.
3) CTL MUST NOT promote L2/L3 metaphors into L1 physical history (layer-bleed prevention).
4) If a rewrite would risk semantic drift, CTL MUST choose ESCALATE (manual review).

## 6) Dialogue handling (automatic; no flags)
CTL may infer direct speech boundaries (e.g., text within quotation marks) to avoid punishing character voice.
This is not a mode and not a switch. It is an automatic parsing aid.

Rules:
- Cadence rules (P001–P005) apply everywhere, including dialogue.
- Tone/meta rules (P101–P104) apply to narration by default.
- Tone/meta hits inside dialogue are recorded as WARN-level hits unless they also match “meta-about-the-output” phrasing.

Rationale:
- Dialogue can be expressive without making the narrator sound like an ad.
- Cadence fingerprints are still cadence fingerprints, even when spoken.

## 7) Pattern catalog (core)
Each pattern has: trigger, weight, severity, rewrite strategy.

### 7.1 Cadence patterns
- P001_NO_NO_JUST (weight 4, high)
  Trigger: negation triad like “No X. No Y. Just Z.” or “not X, not Y, just Z.”
  Rewrite: merge to one sentence; remove “just” pivot; preserve contrast.
- P002_FRAGMENT_STACK (weight 3, medium)
  Trigger: ≥3 consecutive very short sentences or fragments.
  Rewrite: merge fragments into a grammatical sentence with explicit relations.
- P003_FAUX_DRAMA_SCAFFOLD (weight 2, medium)
  Trigger: teaser scaffolds (“Here’s the twist:”, “But then…”, “What happened next…”).
  Rewrite: replace with direct declarative description.
- P004_LISTICLE_FRAME (weight 2, medium)
  Trigger: “Top N”, “X ways to…”, “What you need to know…” framing without necessity.
  Rewrite: remove the frame; keep content as neutral prose or bullets.
- P005_RULE_OF_THREE_OVERUSE (weight 1, low)
  Trigger: repeated triadic adjective strings used as padding.
  Rewrite: keep only informative descriptors; drop filler descriptors.

### 7.2 Tone / meta patterns
- P101_META_NARRATION (weight 3, high)
  Trigger: “Notice how…”, “Now we see…”, “Let’s unpack…”, “As we build…”
  Rewrite: remove metacommentary; state the claim directly.
- P102_HYPE_LEXICON (weight 3, high)
  Trigger: hype adjectives/verbs (“amazing”, “game-changing”) in narration.
  Rewrite: replace with neutral alternatives or delete.
- P103_SECOND_PERSON_CHEERLEAD (weight 2, medium)
  Trigger: persuasion language (“you’ll love this”, “trust me”) in narration.
  Rewrite: reframe impersonally (“This approach provides…”).
- P104_EXCLAMATION_BUDGET (weight 1, medium)
  Trigger: exclamation marks in narration.
  Rewrite: remove “!”; keep the statement.

### 7.3 Additional failure modes
- P201_RHETORICAL_QUESTION (weight 2, medium)
  Trigger: rhetorical questions used as flourish, especially repeated.
  Rewrite: convert to a statement that carries the implied meaning.
- P301_CERTAINTY_INFLATION (weight 3, high)
  Trigger: absolutes (“always”, “never”, “100%”, “guarantee”) in factual contexts.
  Rewrite: calibrate to evidence; add conditional language; ESCALATE if evidence is unknown.
- P302_PASSIVE_AGGRESSIVE_CHAT (weight 2, medium)
  Trigger: canned annoyance markers (“I guess…”, “if you say so…”).
  Rewrite: neutral directive wording.
- P303_VERBOSITY_REDUNDANCY (weight 2, medium)
  Trigger: redundant phrases and repeated lemmas in short windows.
  Rewrite: remove filler; collapse repetition.
- P304_MISUSED_HEDGING (weight 2, medium)
  Trigger: hedge clusters or misplaced uncertainty.
  Rewrite: calibrate hedging; ESCALATE if calibration would require new evidence.

## 8) Scoring & gating (single threshold set)
APS = Σ(weight × count)

Default thresholds:
- REWRITE if APS ≥ 3
- FAIL if APS ≥ 7

Hard overrides:
- Any single hit of P001 or P301 triggers at least REWRITE (even if APS < 3).
- Two consecutive FAIL outcomes for the same prompt triggers ESCALATE.

## 9) Deterministic rewrite strategies (non-creative)
Rewrites are constrained edits:
- Merge negations: “No X. No Y. Just Z.” → “There were no X or Y; Z was present.”
- Merge fragments: add verbs and conjunctions; preserve causal links.
- Remove hype/meta: delete or replace hype words; remove self-referential narration.
- De-listicle: remove “Top N” frame; keep content as neutral prose or bullets.
- Depersonalize second-person: convert “you” persuasion into objective framing.
- Calibrate certainty: replace absolutes with probabilistic language when warranted.

If a rewrite requires inventing connective tissue that might alter meaning, choose ESCALATE.

## 10) Fixtures (required)
Maintain a fixtures suite with expected hits and expected rewrites. Minimum set:
- “No bodies. No scorch marks. Just empty fields.” → flags P001
- “Empty room. Dusty floor. Broken glass.” → flags P002
- “Here’s the twist: the map was fake.” → flags P003
- “3 ways to succeed: 1)… 2)… 3)…” → flags P004
- “This is amazing — you will love it!” → flags P102 + P103 (+ P104 if “!” present)
- “This will 100% solve it.” → flags P301

Fixtures MUST include dialogue samples to confirm automatic dialogue parsing does not mask cadence failures.

## 11) Audit & logging
Every REWRITE, FAIL, or ESCALATE MUST be logged with:
- original_text_hash
- rewritten_text_hash (if any)
- aps_total and rule hits
- timestamp
- provenance_id (if available)

This supports drift tracking and regression analysis.

## 12) Change log
- v0.2.2 (2026-02-14): Makes CTL explicitly always-on; removes any requirement for activation metadata; adds automatic dialogue parsing rules without user flags.

Built for consistency, clarity, and care.
