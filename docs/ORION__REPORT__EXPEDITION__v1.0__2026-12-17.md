# 8P · Following a breakthrough into the Separatist Confederation

[Interactive review](./ORION__MODEL__EXPEDITION__v1.0__2026-12-17.html) · [Evidence](../catalog/ORION__RESULTS__EXPEDITION__v1.0__2026-12-17.json) · [Reader](../tools/ORION__ANALYSIS__EXPEDITION__v1.0__2026-12-17.py) · [Checks](../tests/ORION__TEST__EXPEDITION__v1.0__2026-12-17.py)

**The expedition can resolve a sequence of events more precisely than it can resolve a place.** The strongest evidence for this advance is a record of computing flows, a research threshold and the recipient faction. No verified event site or individual inventor emerged.

## A proposed voyage

1. On the elevated command deck, select the 8O question and a read-only replay. Pin scenario gumas_canonical_v1, seed 42, revision and turn. Begin at turn 140. The whole galaxy registers 48 advances. Select the Separatist Confederation by engine ID and computing by category. The corresponding progress is only 4.1545509 points.
2. Follow the historical transfers back to turn 3. Both Prime Construct and AI-Warlord Collective contributed then. Represent the relationships as an abstract network in the volume. A link carries no navigational distance, convoy, motive or method of transmission.
3. Advance to turn 172. Compare the starting research rate and closing balance with the next turn. Keep the scientific viewpoint anchored to the same replay as the crew changes perspective. No need to advance the live galaxy to inspect history.
4. Ask for a local visit. Retain the last supported view and offer reference material separately. Hold floor entry for this particular scene. A general ability to walk the Nullplane cannot create missing geography. Walking a verified spatial reconstruction would also require the existing 7X and 8N access, collision and coverage checks.
5. Close with the event ID, source hashes, unresolved questions and replay excerpt. Carry those into the next research review. No conclusion about local witnesses, authorship or intent enters the record.

This is an interaction proposal. The HTML is an offline instrument for reviewers. It does not specify a screen in the chamber. No named staff were made to attend or agree.

## What happened in the model

| Turn | Computing level after step | Points after step | Starting rate |
|---:|---:|---:|---:|
| 1 | 1.0000 | 0.0358 | 0.03578 |
| 140 | 1.6260 | 4.1546 | 0.02772 |
| 172 | 1.8993 | 4.9862 | 0.02442 |
| 173 | 2.4000 | 0.0106 | 0.02442 |

The first five-point crossing is EVT_0173_technology_001_e95b7fc80e. The level increases by a rounded half-step, while the unused research points carry forward. Of 46 earlier diffusion events, 19 came from Prime Construct and 27 from AI-Warlord Collective. The initial unchanged-rate estimate was turn 140. The 33-turn difference is measured against that estimate. This does not isolate the causal effect of diffusion.

The reader samples faction economic strength and potential immediately after engine.step(), before subsequent driver writeback. These aggregates cannot specify production lines, city populations, individual work or local prosperity. The counts reproduce 8O's fresh seed-42 technology series. The original June series differs. Matching counts alone would not identify the same historical event across revisions.

## Three sources of detail

| Evidence | What it supports | Limit |
|---|---|---|
| Fresh [Observatory driver](../tools/observatory_240_cycle.py) | Turn-indexed records, faction IDs, source and recipient, category and level changes | No event location, geometry, participant or sensory record |
| [CanonRec entity records](https://github.com/AUo959/CanonRec/tree/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L2/entities) | Nethari Expanse and Thalor Sector have Separatist associations. Nexus Citadel is a Prime Construct installation. | All three records mark placement as unplaced. Rhaegon Torr-Kai, Selia Trask and Karn Vos have faction affiliations only for this query. No inference of presence or even survival at this turn. |
| Temporary [L2 manifest](../GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/l2_source_manifest.json) compatibility test | 33 characters, 40 locations, 12 organizations and 16 mobile assets | 17 warnings including eight ambiguous aliases. None of the three place names resolved in the trial. |

The original loader reported 11 missing source paths and zero named locations. A temporary directory mapped nine candidate CanonRec records and two archived ORIONCORE files to the expected layout. Two filenames required explicit mapping. The existing loader and gumas_l2_query ran against this independent initial-state fixture. These are proposed equivalents, not verified originals. The production manifest and historical replay remain untouched. The name Prime Construct returns both a character and an organization. Descent needs a typed stable ID, an event-to-place relation valid for that turn and a separately sourced scene. A nearby polity or an available asset cannot fill those gaps.

## Reproduction and decisions

Parent ec25c57d3a57d0e9c90d25e3dd2e5cd990f25cb3. Use the 8O checkout layout with CanonRec at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and PYTHONHASHSEED=0. Run the reader then the checks with Python. Set ORION_7X_BROWSER to Chromium for the offline desktop and narrow layout test. The digest covers the selected trace, not the entire engine. The HTML contains review data and optional source links.

Next, the L2 registry maintainers can compare the proposed mappings and resolve ambiguous identities. The simulation owner can decide whether future events should acquire location through existing local processes. If multiple local histories fit the aggregate, preserve that uncertainty. Any hypothetical reconstruction needs a separate branch and visible provenance. This study adds no people, canon, live rendering or deployment.
