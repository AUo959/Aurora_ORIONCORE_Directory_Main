# Orion 5B · What the constellation records establish

Review only. This corrects the Phase 5 inventory. Keep the existing fleet projection and crew demand scenarios unchanged pending owner review.

## Nine positions, seven names

The [dossier][appendix] and [technical register][register] agree. The same list appears in an [August 8 branch snapshot][august]. This is the earliest verified snapshot sampled here. These are related records from one design family.

| Slot | Record | Function |
| --- | --- | --- |
| 1 | Vega | Data foresight |
| 2 | Solace | Climate governance |
| 3 | Meridian | Socio-economic modeling |
| 4 | Caladan | Oceanic systems |
| 5 | Asterion | Bio-symbolic interface |
| 6 | Link reserved | No facility identified |
| 7 | Orion | Ethical core |
| 8 | Retired | Former identity and disposition unknown |
| 9 | Heliotrope | Ethics Mirror II prototype |

[Orion synchronizes the chain][network]. The same dossier calls the chain orbital and describes a Ground Array uplink at line 62. The [owner ruling][purpose] places Orion at a Lagrange point and makes it the physical host of GUMAS. The [scaling plan][layers] treats the nine roles as simulation topology. Record a physical host separately for each role when supported. [QGIA][peer] is an Earth-based L1 peer with no L2 simulation capability. Its peer designation supplies no numbered slot.

A [queued transmission][queue] supports Heliotrope as an intended destination. Receipt, autonomy, habitation, operator and berths remain open. Slot 8 raises an archival question about retirement. No surviving hull, abandonment or spare capacity follows from that label. The records give a division of labor and no reliable construction order.

## Industrial and institutional evidence

The [equipment addendum][industry] attributes Gamma production in 2023–24 to Northrop-Shimizu Autonomous Systems Division at OMC-7, L5. Its foundry, annual engineer inspection and 72-hour priority parts commitment (lines 158 and 184–187) make this the strongest external industrial lead. The primaries, workforce residence, carrier and departure cadence remain unspecified. OMC-7 and Node 7 share a number only in the evidence reviewed.

Kratos-Fujikura offers 48–72 hour replacement parts (202, 275–280). Solaris-Voestalpine extends a fleet warranty (285, 373). Collins appears as a manufacturer (383). These support supplier relationships. No reviewed contract identifies the station funder, payroll authority or Earth passenger operator. Lunar Gateway construction appears in employment history (967–968). Current occupancy and onward service remain unknown.

The same history places an engineer with Orion in 2023. Dossier lines 375–380 and register line 665 put predecessor Project Reflex in 2038. Ask the Pilot and CanonRec maintainers whether the dates describe different institutional histories or incompatible revisions before dating the chain.

## Fleet reconciliation and human travel

The [prototype][prototype] calls Aurora Prime a command shuttle. The [aggregate][legacy] also uses the name for frigate NX-9527 and lists science vessel Insight Runner NCC-7821 and eight short-range personnel shuttles NCC-S101 through S108. [Constancy's design][hull] cites a refitted Aurora Prime hull without establishing a registry crosswalk. Treat the hull as a possible duplicate. No evidence reviewed ties Insight Runner to a current successor. Follow the [fleet receipt][receipt] and credit zero additional seats from these records.

The [crew manifest][staff] assigns four crew to Pioneer and eight to Logistics Alpha. These are working complements. A passenger itinerary still requires an Earth departure provider, transfer location if needed, compatible vehicles, life support through delays, a receiving berth, relief overlap, and a reserved return path through Earth recovery. Verify each direction independently. Longer core tours reduce rotation frequency while everyone aboard still needs contingency coverage.

For Phase 6 compare direct service against an optional industrial stop with identical crew demand and fleet availability. Start the stop with zero passenger capacity. Enable it only in a labeled sensitivity case with explicit transfer times and both legs costed. Compare missed reliefs, time away, return shortfalls and additional hull-days. Keep the parts promise separate. Fleet maintainers own the hull crosswalk, the Pilot owns physical hosts and sponsorship, and logistics modeling owns proposed capacities. No probability of habitation follows from a node name.

## Reproduction and scope

Search covered tracked text in ORIONCORE including recovered prototypes, CanonRec, CloudBank, AuroraOS, both QGIA knowledge repositories, cloudbank-quantum-en and zip_wizard for node, supplier and fleet terms. A byte search of the 41 staff archive entries found no match for Heliotrope, Northrop-Shimizu, Insight Runner, orbital chain or Aurora Prime. Nested and encoded content and unsampled history remain open.

Run python tests/ORION__TEST__CONSTELLATION_ARCHAEOLOGY__v1.0__2026-12-12.py from the repository root with CANONREC and CLOUDBANK pointing to local clones containing the pinned objects, including the August commit. The adjacent evidence register in catalog contains full revisions, ranges and SHA-256 hashes. Tests verify file identity and roster agreement, including failures on digest drift and a missing slot. Interpretation remains a human review. No station runtime or simulation was exercised.

[appendix]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L418-L426
[august]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/518f653358c7bdb42071c6c4e7c07c39ae702375/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L418-L426
[network]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L198-L198
[register]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L536-L586
[queue]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md#L425-L425
[layers]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/docs/architecture/scaling_plan.md#L39-L40
[peer]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/docs/architecture/QGIA_L1_NODE_REGISTRATION.md#L7-L13
[hull]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/simulation/fleet/ORF-01_CONSTANCY.json#L257-L261
[legacy]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/.aurora/canonical/fleet.json#L108-L118
[receipt]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/5c3287fc646de1ef34c45fb91660c2a8e60a3ebd/config/l1_fleet_authority_receipt.json#L5-L18
[prototype]: https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/679dbdc8feae223869a3c01e9078c8eced2526ed/archives/recovered_prototypes/aurora_new_11_9/02_DOCUMENTATION/Aurora_Core/AURORA_COMPREHENSIVE_REFERENCE.md#L629-L635
[purpose]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md#L17-L40
[staff]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md#L517-L520
[industry]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L148-L150
