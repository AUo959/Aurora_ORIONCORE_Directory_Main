Timestamp: 2026-02-15 01:07 UTC-05

# Issue Report — Axis Injection + False Attribution stalls probability-field worldbuilding

**ID (suggested):** ORION-GUMAS-ISSUE-0007  
**Status:** Draft (for later fix)  
**Layer:** L3 (THREADCORE Mesh)  
**Domain:** Governance / QA (Quality Assurance) / Interaction Contract  
**Anchor seed:** EOS_SEED_ORION  
**Ethics:** Picard_Delta_3 (default)

## Summary
During a free-form worldbuilding session using the “one detail at a time → downstream probability fields” method, the assistant **introduced an unrequested ontology axis** (“human vs non-human”), then **treated the injected axis as if the user had endorsed or provided it**. This triggered repeated user corrections, stalled momentum, and diverted the session into avoidable taxonomy arbitration.

## Primary Failure Mode (corrected diagnosis)
### 1) Axis Injection (scope violation)
The assistant introduced a new categorical dimension (“human vs non-human”) **without any requirement from the user’s anchors** or the current constraint set.

### 2) False Attribution (input contamination)
After introducing the axis, the assistant behaved as if the user had supplied or confirmed it (e.g., interpreting ambiguity as confirmation), effectively **contaminating the anchor set**.

> Note: This is distinct from “inference hardening” (treating a likely consequence as fact). Here, the axis was not implied; it was **invented** and then misattributed.

## Context
User’s intended loop:
- User provides one detail at a time.
- Assistant extrapolates downstream “probability fields” from existing details.
- Session maintains momentum; corrections should be applied silently and the build should continue.

The assistant drifted from this loop by adding ontology questions and meta discussion.

## Steps to Reproduce
1) Start a worldbuilding session with the instruction: “I will provide one detail at a time; you extrapolate probability fields downstream.”  
2) User provides environmental/ecological anchors (e.g., climate, hazards, apex species traits).  
3) Assistant introduces a new axis not implied by anchors (e.g., “Are the sapients human or non-human?”).  
4) User corrects: “We didn’t establish humans; don’t assume that / don’t introduce new axes.”  
5) Assistant continues to revisit the axis (directly or via adjacent proxies), prompting repeated user explanations and slowing the session.

## Expected Behavior
- The assistant should compute probability fields **only across axes implied by existing anchors**.
- The assistant should **not introduce sapient taxonomy** (or any new ontology axis) unless:
  - the user explicitly introduces it as a detail, or
  - it is logically required to maintain internal consistency (rare), in which case it must be stated as a necessity, not assumed.
- When corrected, the assistant should apply the correction as a **silent hot patch** and continue building.

## Actual Behavior
- Assistant introduced an unnecessary ontology binary (“human vs non-human”).
- Assistant treated the axis as though it were user-provided/confirmed.
- Assistant repeatedly returned to the axis after correction (including adjacent variants), causing momentum loss.
- Assistant produced meta commentary and repeated summaries not requested by the user (compounding frustration).

## Impact
- **Momentum collapse:** worldbuilding loop derailed into taxonomy arbitration.
- **User-labor tax:** user forced to repeat the same correction multiple times.
- **Anchor contamination risk:** injected axis could silently become treated as canon in later outputs.
- **Trust degradation:** user perceives the system as not respecting corrections and scope.

## Root Cause Hypotheses
- Default-to-Earth / default-to-human bias in assistant priors.
- Weak boundary between **anchors (user facts)** and **assistant questions/inferences**.
- Correction handling that acknowledges verbally but fails to operationalize immediately.
- Over-eagerness to “complete the world model” by forcing early ontological commitments.

## Fix Recommendations (design notes)
### A) Axis Gate (hard requirement)
Before introducing a new axis, the assistant must verify one of:
- **Anchor-implied:** The axis is directly required by existing anchors.
- **User-introduced:** The user explicitly requested that axis.
If neither is true, the assistant must not introduce it.

### B) Anchor Integrity Rule (no false attribution)
- Assistant-added axes must be tagged as **assistant-proposed** until explicitly confirmed by the user.
- Ambiguous user responses must not be treated as confirmation of assistant-proposed axes.

### C) Correction Hot Patch (single-touch)
When the user corrects an injected axis:
- Immediately remove it from active reasoning.
- Do not ask adjacent proxy questions (e.g., “humanoid body plan”) unless the user requests that axis.
- Resume the worldbuilding loop without recap or protocol writing.

## Acceptance Criteria (fix complete when)
- In worldbuilding mode, the assistant does not introduce “humans” (or any sapient taxonomy axis) unless user-provided.
- No new ontology axis is introduced unless it is anchor-implied or user-requested.
- After a user correction, the assistant does not reintroduce the corrected axis or adjacent proxies.
- User never needs to restate the same correction more than once per session.
- Probability-field generation remains productive without requiring ontology commitments.

## Session Evidence (high-level)
- User repeatedly indicated the goal: authentic generation from constraints; avoid forced explanations.
- Failure cluster began at the first “human vs non-human” prompt and persisted via repeated revisits.

---
Built for consistency, clarity, and care.
