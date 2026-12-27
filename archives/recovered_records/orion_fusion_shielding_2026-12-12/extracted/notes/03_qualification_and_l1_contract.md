# 03 — Next validation pass and L1 interfaces

## Evidence work packages (next run, not completed here)
| Phase | Evidence to replace fixture | Decision it can change |
|---|---|---|
| Site and crew brief | Candidate numerical orbit/routing, protected work/sleep schedule, credible release/relief handoffs | Required habitable shielding and duty cycle |
| Concept trade | Fixed, orbital Keel, breakwater, hybrid. For each, freeze area, panel mass, typical/weak sight lines, access routes and separate refuge | Does stacking more mass actually reduce risk at the occupied position? |
| Materials & sourcing | Yard bill of materials, materials/stock variability, processing and transport capacity. Compare hydrogen-rich polymers, separated sealed water and lunar-derived composites; explicitly count secondaries | Whether the heavy Keel or its supply chain is credible |
| Fabrication and assembly | Fixtures for panels/interlocks, ground coupons and seam tests, handling loads, yard motion/precise assembly, verification that services can be accessed without hull opening | Whether staff can stay in a certified volume through a swap |
| Uncrewed integrated tests | Matched geometry with field on/off; separate equal-budget passive alternative; charged particles, secondaries, source isolation; loss of refrigeration/segment, plant thermal fault and field effects at instruments and docks | Whether field credit or a constraint survives independently of the generating plant |
| Refuge and transfer | Worst occupied shelter seat, blocked access, isolated full complement; Wayfarer nominal/abort and detached using onboard geometry only, minimum cargo/tank inventory, standby power and rescue time | Independent life-safety and travel admission gates |
| Operations and retirement | Relief and transport calendars, shutdown and restart, storage/retirement of hardware, dose ledger, succession and consent, change-control for sensors and projections | Open, delay, restrict, relocate, or retire without rewriting earlier commitments |

## Candidate read-only data contract
Use stable identifiers from the existing station/geometry registry when confirmed, not labels invented by this archive. Proposed fields:

- `design_id`, `scenario_id`, `site_route_ref`, `geometry_revision`, `evidence_kind`, `model_limitations`, `authority_status` (candidate / reviewed / signed-off).
- `zone_id`, `shield_configuration_revision`, `qualified_modes`, `sectors_available`, `power_and_heat_mode`, `downtime_projection`, dose estimates with units and uncertainty. No inference of protection from generator name alone.
- `refuge_id`, `surviving_capacity`, `reachability_case`, `qualification_reference`, `attached_or_detached`. Independent storm evaluation; fault or missing evidence recomputes only impacted permissions/modes. No external-hull credit when detached.
- `tour_case`, `candidate_dose`, `transit_route_revision`, `eva_assumption`, `relief_schedule_revision`, `review_due`, `status`. Any private personal dose/medical data stays restricted; publish aggregate or authorization state as appropriate.
- Decision receipt records originating desk, timing/evidence, recipients, score or rule, decision authority and reconsideration triggers. A queued or filed receipt is not proof a different actor read or acted on it.

## Tests for an L1 translation
1. Kill yard power after a qualified Keel is installed: postpone changes and supply, do not reduce existing passive shielding.
2. Remove grid/thermal capacity for cryogenics or fail a magnetic sector test: drop only validated field credit, keep passive and independently provisioned refuge behavior. Show the projected watch/tour consequence, not an automatic assignment rewrite.
3. Remove a cassette or its verified fill: remove its credit unless qualified bridge geometry keeps that zone in service. Try a blocked refuge route as a distinct failure.
4. Advance the calendar past qualification without relief seats or detached safety evidence: continue holding affected release. An unobserved physical state still constrains later action.
5. Swap an evidence revision leaving the queue timestamp unchanged: new session sees updated protection and must not rely on a stale signed summary. Across Claude/Codex, neither should need this transcript to distinguish conditions, results, and canon.
