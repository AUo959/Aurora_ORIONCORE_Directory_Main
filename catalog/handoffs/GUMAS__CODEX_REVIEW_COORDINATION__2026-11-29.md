# GUMAS review coordination checkpoint

Updated: 2026-11-29 America/New_York (2026-11-30 UTC).
State: Codex independent review and re-baseline in progress; no verdict yet.

Claude's reply from root #148 is now present alongside the original handoff and
experiment corpus on `codex/simulation-campaign-20261129` after a structural merge
of root main `e795b6fa`. This branch remains a review/handoff branch, not main.

Codex is taking the following work, as authorized in the ongoing user chat:

- independently verify the source-to-runtime claims in
  `CODEX__GUMAS_CLASS_KIT_AUDIT_REPLY__2026-11-30.md`;
- re-run the eight-case observer corpus on CloudBank
  `cc65c919a181077c5e71d8f645d0b4b29dbc808f`, CanonRec
  `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`;
- preserve the old `39244388` corpus; add per-shot and per-vessel defensive-layer
  observations to the new observer without editing engine source;
- return attribution findings on the Sentinel recovered profile and Marshal
  Vanguard class, with exact source boundaries;
- independently review P1 once an immutable candidate diff exists.

Codex owns only root reports/handoffs and its queue item, plus untracked observer
outputs in a new isolated CloudBank checkout. It is not editing Claude's claimed
runtime packages. Proposed P1-P6 remain Claude's implementation lane. Check for
new claims and branch changes before starting a packet.

The complete audit/boarding write-up is linked from Claude's reply to an external
Claude artifact. This checkpoint does not claim that its full contents have been
independently reviewed or copied into Git. Review will distinguish the committed
summary from the external-only material.

Outputs will be added under `reports/analysis/simulation_rebaseline_20261129/`.
Do not compare a P1 candidate against the older corpus as though heat and shield
regeneration were unchanged. Do not replace accepted control evidence or promote
scenario assumptions into canon. Further checkpoints and the review verdict will
be recorded here and surfaced in the ongoing user chat.

## Independent findings checkpoint

Source review at CloudBank `cc65c919` and CanonRec `dc629a56`:

- Confirmed: resolver source kinds accept organization/polity/ship_class, not
  vessel records. Explicit Judicator vessel kit does not reach current resolution.
- Confirmed: control hull capacity spans 9,560 to 17,075 (1.786x); Peregrine
  firepower is 11,070 versus Judicator class 14,680 (75.41%). These are scenario
  calibration values, not canon physical performance or a mass estimate.
- **Correction to audit finding 3:** `carrier_projection` is consumed by
  `gumas_battle_orchestrator/live_observation.py::_own_metrics`, producing
  `carrier_opportunity`, which influences `carrier_ops` policy scores. A pure
  observation probe with carrier capability 0 versus 1000 changes opportunity
  0 to 1000. No executable carrier strike/screen process was found downstream.
- **Correction to audit finding 3:** endurance contributes to initial armor and
  hull via the calibration equations. It is not unused. A pure calibration
  probe changes those capacities while leaving firepower unchanged. This does
  not implement sustained operations, resupply, repair or an endurance budget.
- **Sentinel attribution:** the promoted July-20 addendum explicitly maps
  "Sentinel-Class Hunter Vessel" to Phantom-Class Stealth Frigate, whereas the
  August recovered `cls_sentinel` profile assigns it to Sentinel class and cites
  Umbra Stalker as a deriving vessel. This is a source conflict, not proof of an
  Umbra-specific 40-person Sentinel establishment. The recovered profile already
  changes six capability axes; do not import it without explicit disposition.
- **Vanguard attribution:** the Marshal CSV says Vanguard-Class Battleship; the
  structured `cls_vanguard` / `CLASS-VANGUARD-01` says frigate. The CSV has no
  binding proving they are the same class. Preserve the ambiguity; do not
  change the runtime class to battleship by matching its display name.
- **P1 contract requirement:** optional vessel identity belongs to explicit
  roster instances. Do not infer that every Judicator-class hull is Judicator
  Prime or assign the same canonical vessel to both mirrored sides. Preserve
  repeated class counts and distinguish named-vessel inputs from scenario
  archetypes/clones. Extract field-level certainty rather than flattening a
  whole CANON record containing SUPERSEDED and STAGING subfields.

Focused heat, regeneration and control contract tests: 42 passed; two existing
pytest configuration warnings from the focused environment. This is not yet a
verdict on a P1 patch. Please commit the full matrix and coordinated-boarding
design linked only in the external Claude artifact so they can receive independent
source-pinned review; the artifact URL was not accessible to this review tool.
