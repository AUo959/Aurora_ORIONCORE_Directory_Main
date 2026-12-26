# Orion tugboats: berthing and module service

**DRAFT — L1 design proposal.** The Pilot chose **tugboats** as the name for a new vehicle class. This is a station-layout study, not adopted fleet canon, a flight qualification, or an implementation.

## The job the new class has to earn

Orion needs a small reusable workboat for moving physical cargo around its immediate work area. A tugboat moves a sealed parts cassette between a visiting freighter or Pioneer and a station service bay while the larger vessel continues its route. The same service interface can take a cargo cradle or inspection package. Authorized recovery of secured station equipment is another candidate civil task. These jobs do not imply passenger carriage, independent long-haul service, physical activation, or authority to move someone else's property.

Pioneer remains the larger logistics shuttle; Archimedes remains the construction and repair shuttle. Gamma Swarm handles work on the hull, Delta Scout surveys, and Wisp is primarily a data and specialized-packet courier. No change is proposed for Shadowfax or its audit function. The remaining fleet has distinct command, research, liaison, survey, relay, and support duties. Do not count a reported hull as available or repurpose it just because a design reference exists.

## What Phase 7A needs to compare

1. **Shared service berth.** Tugboats use an existing service space and traffic window. This needs little dedicated station space, but even a brief interruption can displace freight or block somebody else's approach.
2. **Separate tug berth and module rack.** Give the workboats a service-side parking and swap location, with a surveyed path to the cargo receiving point. Keep a reserved window for urgent inspection. A second berth is not useful if the same crane, approach or power branch is still a single point of failure.

Draw both on the same revision of Orion's section. Mark the visiting craft envelope, the rotating habitat's sweep, clearance to the Observatory and its heat rejection, crew and EVA routes, cargo handover, module storage and access for maintenance. Also trace an independent safe return or holding option for a disabled berth. Do not select a deck number, fleet count, separation, or operational limit from this document. Keep the Observatory's work and access routes primary, and treat these as candidates for the physical design register rather than changes to its in-flight branch.

## First check: is independence worth drawing?

A small discrete-slot exercise compared both layouts with identical demands. Slots are illustrative and do not represent minutes or hours. The shared approach is occupied in slots 0–2 and 7–8. Freight needs two consecutive swap slots followed by one open departure slot no later than 5. An urgent inspection occupies slots 3–5 on the tug's selected approach. Swap-fixture outage removes all swap slots. Enumerating possible starts yields:

| Case | Shared approach | Separate tug approach |
| --- | --- | --- |
| Routine traffic | Freight leaves by 5, earliest slot 3 | Freight leaves by 5, earliest slot 2 |
| Urgent inspection | Freight misses its cutoff | Freight leaves by 5, earliest slot 2 |
| Single swap fixture unavailable | Freight misses its cutoff | Freight misses its cutoff |

This is a scheduling witness, not geometry or a prediction. It assumes truly distinct approaches in the separate case. It argues for testing that layout and a shared fixture outage, not for declaring either design safe. The next replay needs actual approach constraints, tug availability, cargo and inspection demand, maintenance, and an unobstructed recovery path. Test a late or failed cargo handoff as well. A filed PAT is not proof that the receiving bay accepted custody.

## Boundaries and next decision

Design and evaluate civil cargo, inspection and authorized recovery only. No weapon payloads, impactor or explosive design, tactical targeting, deployment or new authority is in scope. A threat outside the tugboat's civil operating envelope goes to ordinary station traffic and safety procedures for assessment, not improvisation by the craft.

If a separately berthed tug can keep an urgent inspection available without displacing a larger craft or blocking an Observatory service route, carry it forward to the Phase 7A section. If a separate berth still shares the critical fixture, test a second service path or accept and record the loss of service. Do not adopt a fleet size until those duties and downtime are modeled.

## Sources

- [Fleet authority receipt](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/config/l1_fleet_authority_receipt.json): 12 projected identities, distinct from authority to adopt fleet facts or use present-day status.
- [Fleet reconciliation draft #206](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/206): 12 projections plus three support records reviewed; no change to their authority.
- [Pioneer design](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/simulation/fleet/ORS-04_PIONEER.json) and [ORD family design](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/simulation/fleet/ORD_SERIES.json): service-role precedents, not guarantees of availability or a validated docking interface.
- [Physical design register draft #234](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/234): station appearance, Observatory priority, and unresolved layout constraints.
