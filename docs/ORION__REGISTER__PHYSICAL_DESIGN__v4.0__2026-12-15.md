# Orion Station | What it has to look like

Living physical design register • v4.0 • 7Z integrated layout • 15 December 2026

**Current layout trial · [7Z](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md)** — Separate elevated bridge and walk-in Nullplane. No shared screen in any mode. Earlier central-gallery, panel, tube and gravity entries below describe prior trials. See the final section for current decisions.

Read alongside [What must be true v4.0](ORION__REGISTER__WHAT_MUST_BE_TRUE__v4.0__2026-12-15.md). That register asks what has to work. This one asks what someone approaching, living in, repairing or drawing Orion should be able to see. This is the working record for creating Orion’s canonical physical layout.

## Design the station around the Observatory

**Orion Station exists to operate the Observatory.** Start with the people and equipment conducting a GUMAS watch. Trace what keeps that watch possible, then decide where the structure, services, living spaces and traffic belong. We are designing one station. Use the freedom within established canon to resolve its actual layout. The Observatory's purpose is fixed. Its position on the axis, its physical extent and its prominence on the skyline remain design questions.

| ID | Status | Architectural consequence |
|---|---|---|
| PD-028 | Record | Pilot direction, 13 December 2026. Make Observatory operations the organizing purpose of the canonical layout. Read the [station purpose ruling](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md#L17-L40) with PD-016. Keep the staffed command and simulation space, the Core that runs GUMAS and the social lounge functionally distinct. |
| PD-029 | Derived | On the first section drawing, trace the watch team's arrival and handover, power and data connections to the Core, heat rejection and a path for replacing equipment. Show where each path crosses a rotating interface or another busy route. Identify which work can continue when a path closes. |
| PD-030 | Open | Preserve supported functions and the authority of each source. Reconsider proportions, room placement, adjacency, circulation and exterior expression where the evidence permits. Flag any departure from a documented arrangement. PD-001 and the silhouette below are reference evidence. PD-004 supplies no mandatory chamber envelope. |
| PD-031 | Proposal | Compare two sections before selecting a floor plan. One brings the watch chamber and Core close together on the central axis. The other keeps both on the axis but gives the Core a separate service approach from the docks. Compare handover distance, equipment access, heat paths and disturbance to off-watch quarters. Use the comparison to select a single arrangement and record why it won. |

**Review question.** If someone removed every label from the section, could a designer explain which choices were made to keep the Observatory running and which let the people who sustain it live well?

## Canonical layout decision record

| Decision | Status | Consequence for the station |
|---|---|---|
| CL-001 | Established by the Pilot | Operating the Observatory governs the architecture. Every major spatial decision must explain how it supports the watch, the engine or the people who sustain them. |
| CL-002 | 7A selection for review | Place the staffed Observatory and Core next to each other on the stationary axis. Enter the watch from the ring transfer. Give the Core an independent service approach from docking. Chamber envelope remains unresolved. |
| CL-003 | 7A working geometry | Use 2 RPM and 0.3 g at the walking surface, radius 67.07 m. The readout supplies the paired values. Keep PD-002 open pending reconciliation of 0.9 g. |

As each question is settled, record the selected geometry, evidence, rationale, affected rooms and routes, and what earlier interpretation it supersedes. Carry the decision into the next plan, section and simulation. Keep rejected options in the history. A drawing that conflicts with a settled decision must identify the conflict.

## Reference appearance

**The most recognizable view supported by the technical and crew-life references** is a turning habitat wheel around a steady central cylinder. Solar wings track the Sun. A delicate communications array stands out against patched silver-gray plating. From inside the wheel the floor curves away upward in both directions along the rim. In the core a person needs a way to stop drifting. Those two interiors should be distinguishable even in a close-up without a window.

**How to read the rows.** Record means a named source describes the feature. Derived means a consequence under stated assumptions. Open means drawings must retain alternatives. Proposal means an idea to test. Source descriptions can conflict. The recovered [mapping notes](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/physical_space/README.md#L1-L12) are explicitly staged. Their repetition of another reference supplies no independent confirmation.

## Scale before silhouette

![Two conditional ring radii and an independent chamber volume comparison](ORION__DIAGRAM__PHYSICAL_SCALE__v1.0__2026-12-13.svg)

| ID | Status | What a designer should preserve or resolve |
|---|---|---|
| PD-001 | Record | [Technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L8-L14) and [crew-life description](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L8-L14) support a modular wheel and central cylinder. Show which assemblies turn. The core cylinder length, width, axis orientation in space and spoke count remain open. |
| PD-002 | Open | [Readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L39-L44) pairs 2 RPM with 0.3 g. The [technical register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L325-L335) gives 0.9 g. If spin alone supplies gravity at the walking surface, r = ag / ω², where a is the gravity fraction, g = 9.80665 m/s² and ω = 2π RPM / 60. At 2 RPM the alternatives give 67.1 or 201.2 m radius. The second combines separate references for sensitivity. At 67.1 m, 0.9 g instead takes about 3.46 RPM. No outer hull diameter follows. |
| PD-003 | Derived | A 2 RPM ring completes a turn in 30 seconds. At 67.1 m the floor travels about 14 m/s relative to the axis. Draw a transfer interface that accounts for relative motion. Keep the [22.1-hour station day and 90-second tram circuit](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L27-L56) separate from that spin. |
| PD-004 | Open | The [120 m spherical Observatory](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L52-L66) encloses about 904,779 m³ if literal, 48.9 times the [18,500 m³ station habitable volume](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L8-L14). Both cannot describe fully habitable volumes on the same accounting basis. Ask whether the dimension describes a physical void, display extent or different revision. Do not silently rescale it. |
| PD-005 | Derived | The smaller walking circle is about 421.4 m around. Allocating all 18,500 m³ uniformly along it would give about 43.9 m² mean habitable section per metre of path. Central rooms consume some of that allowance. This is a volume budget check, with no tube width or number of stacked decks implied. |
| PD-006 | Open | The [dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L33-L47) describes six external Halo rings, two docking arms and twin fusion cores totaling 1.2 GW. The [readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L14-L20) lists four primary bays, eight auxiliary ports, 18 MW nominal reactor output and 4.2 MW supplemental solar. Preserve alternative system envelopes. Arms, ports and bays may be different levels of one arrangement. Resolve power basis before sizing radiators. |

## What a visitor sees on approach

| ID | Status | Drawing and review instruction |
|---|---|---|
| PD-007 | Record | [Hull and exterior](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L10-L14) give a dull silver-gray surface, impact marks and repairs by the Gamma Swarm. The [technical construction](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L39-L44) describes titanium-aluminum composite and Whipple shielding. Preserve evidence of upkeep. No exposed pressure breach is implied. |
| PD-008 | Record | Solar wings extend from the core. The communications array has an open, web-like appearance. Show active radiator panels as separate heat-rejection surfaces. Array count, color, radiator placement and deployment geometry need engineering evidence. See PD-006 and PD-007. |
| PD-009 | Derived | In a plan and a side view trace one complete sweep of all moving hardware. Keep docking approaches, antenna sightlines, radiator views to space, solar tracking and maintenance routes mutually compatible across that sweep. Review blocked positions as well as the best view. |
| PD-010 | Record | [Core docking](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L10-L12) supports large-vessel interfaces and smaller shuttle ports. Use [Constancy at 92.4 m](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L92-L97) as a scale reference. A berth need not enclose a whole ship. No permanent vessel assignment follows. |
| PD-011 | Open | [Hull-grid notes](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/physical_space/DATA__OrionStationPhysicalSpace__v1.0__2026-02-15.md#L333-L353) include 7-Alpha and 8-Alpha. Preserve names where used. Their coordinates, panel dimensions, lettering and mapping to interior decks remain open. |
| PD-012 | Proposal | Draw one serviced panel showing access clearance, attachment points and a route for the removed part. Allow small differences in finish across replacement batches. Check against [maintenance obligations OR-031–034](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.1__2026-12-13.md). Do not infer an assembly chronology from surface wear. |

## What the crew experiences

| ID | Status | Drawing and review instruction |
|---|---|---|
| PD-013 | Derived | In a spin-supported ring, local down points away from the axis and overhead points inward. Along the rim, a long passage rises visibly relative to a tangent. Across the axis direction, that curvature need not appear. Show the orientation in sections, furniture and window views. |
| PD-014 | Derived | In the nonrotating research and docking spaces, show how a person translates, stops, secures a parcel and reads signs from another orientation. Make the change in gravity legible on both sides of a transfer. Handholds and restraint placement are design choices. |
| PD-015 | Record | The [lettered deck schedule](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L258-L295) places command and observation on A, core systems on B, research on C, habitation on D, life support and recreation on E–F, operations on G and engineering on H. Retain this as a functional index. Radial stacking, adjacency and equivalence with numbered decks are unresolved. |
| PD-016 | Open | Distinguish the [Observatory command and simulation chamber](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_STATION_OVERVIEW__v1.1.md#L25-L34), the [Deck A Observation Dome](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L59-L79) and the [Deck 4 ring lounge](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L97-L103). Preserve the functions without assuming three separate structures or one shared room. |
| PD-017 | Open | The ring lounge description gives 270° windows and transparent aluminum. The exterior narrative gives a 360° view. The dossier gives a silica-titanium hemisphere. Separate clear aperture, cumulative view over a rotation, material and physical location in each option. Avoid a continuous glazed belt by default. |
| PD-018 | Record | The lounge has favorite seats, a shared guitar, board games and a ceiling used for movies. Give the room a quiet unoccupied state. Leave room to join, pass through or sit apart. Those last circulation choices are proposed. The room remains recognizable when nothing is scheduled. |
| PD-019 | Record | [Crew quarters](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L71-L78) include compact pods and viewport shutters. [Crew life](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L107-L116) includes tending plants in quarters. Show somewhere to put belongings and close off a private view. No identical fit-out for all cabins is implied. |
| PD-020 | Record | [Food and cultivation](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L50-L70) and the [coffee gathering](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L213-L219) make food preparation and informal gathering part of the spatial program. Show where someone can pause with a cup while others carry on working. |
| PD-021 | Open | [Crew-life lighting](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L245-L253) shifts from bright white to warm amber. The [dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L41-L47) also describes Cognitive Blue. Test local and time-dependent lighting. Avoid imposing a permanent blue palette across the station. Retain ventilation noise and machinery hum as acoustic design inputs. |
| PD-022 | Record | The [Command Bridge drawing](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_ARCHITECTURE.md#L642-L658) bounds the holographic field. It supplies no Liora permission. A proposed light-field alcove needs a named endpoint, panels, viewing area and calibrated volume. Preserve private sightlines and separate personal and room displays. No unbounded avatar projection. |

## What the next drawing must demonstrate

| ID | Status | Review test |
|---|---|---|
| PD-023 | Derived | Follow a real cargo-sized object from reception to storage, inspection, installation and return. Show hatches, turns, staging, gravity changes and clearance around occupied workstations. Tie this route to OR-007 and OR-013. |
| PD-024 | Derived | Draw a resident's route between sleeping quarters, hygiene, food, work and an off-watch place. Include a quiet route past any gathering and show what can be seen or overheard from shared areas. No private conversations or personal movement records are needed. |
| PD-025 | Derived | Show what separates a protected sleeping or work point from the exterior. Trace openings, a closed passage, an alternate route and one removed shielding panel. [Shielding study](ORION__REPORT__HABITATION_SHIELDING__v1.0__2026-12-12.md) is a test case. No Keel installation is presumed. |
| PD-026 | Proposal | Compare the same room during an ordinary watch, off watch and maintenance. Keep fixed structure, access panels, clearances and local down consistent. Let movable belongings and lighting carry the differences. |
| PD-027 | Proposal | Submit an approach view, axial section, ring cross-section, transfer cutaway and eye-level inhabited view with a shared scale key. Include orientation, moving envelopes, source IDs and uncertain dimensions. Keep distinct options until the Pilot and CanonRec reconcile PD-002, PD-004, PD-006 and PD-016. |

## Continuity

Keep PD identifiers stable across revisions. For every new subsystem ask where it fits, what is visible, what must move around it, how it ages and who experiences it. Link its OR requirement and evidence. Preserve unresolved alternatives, superseded values and the reason for each change. New illustrations are interpretations until separately adopted.

v1.0 opens PD-001 through PD-027 before 7A. No site, deck conversion, gravity regime, chamber dimension, fixture permission or exterior styling was promoted. [Scale calculation](../tools/ORION__ANALYSIS__PHYSICAL_SCALE__v1.0__2026-12-13.py) regenerates the diagram.

v1.1 adds PD-028 through PD-031 following the Pilot’s clarification. It establishes CL-001 and opens CL-002 and CL-003 to resolve the canonical layout. [Previous register](ORION__REGISTER__PHYSICAL_DESIGN__v1.0__2026-12-13.md).

## Integrated section • 7A

[Section comparison](ORION__DIAGRAM__INTEGRATED_STATION__v1.0__2026-12-13.svg) and [decision report](ORION__REPORT__INTEGRATED_STATION__v1.0__2026-12-13.md).

| ID | Status | Drawing obligation |
|---|---|---|
| PD-032 | Proposal | Keep the quiet ring path and Observatory handover clear during a large Core replacement. Show the separate dock approach, isolation points, swept volume and an actual maintenance turning envelope before fixing dimensions. |
| PD-033 | Derived | Show radiator area and unobstructed view to space beside the ring sweep, visiting craft and solar tracking envelope. Area depends on coolant temperature and actual rejected power. Preserve the two power records separately. |

v1.2 selects the split approach over the shared lobby for access continuity. The two arrangements have equal modeled power, data and heat paths. No claim of shorter distance or acoustic performance. [Previous decisions](ORION__REGISTER__PHYSICAL_DESIGN__v1.1__2026-12-13.md) retain the original open questions. No canon promotion.

## 7B | Timing review

| ID | Status | Drawing obligation |
|---|---|---|
| PD-034 | Derived | A dock-to-Core handling movement must leave the relief route usable or have a verified unbroken time slot. Draw where a load can wait without obstructing the transfer or the lobby. In the [7B sweep](ORION__REPORT__STATION_INTERVAL__v1.0__2026-12-13.md) the shared route avoided holds at only four of 24 start hours. |
| PD-035 | Open | The voluntary display experiment used a synthetic Crew Lounge screen. Establish actual room identity, sightlines, grants and withdrawal path before drawing a permanent endpoint. Do not identify the test room with the Dome. |

v1.3 retains the [7A layout](ORION__REGISTER__PHYSICAL_DESIGN__v1.2__2026-12-13.md). The comparison establishes a time advantage under the assumed work rules. Corridor widths, staging volume, alternate egress and acoustic separation remain open.

## 7C • Section for review

[Working drawing](ORION__DIAGRAM__STATION_ARCHITECTURE__v1.0__2026-12-13.svg) • [Study](ORION__REPORT__STATION_ARCHITECTURE__v1.0__2026-12-13.md) • [Previous register](ORION__REGISTER__PHYSICAL_DESIGN__v1.3__2026-12-13.md)

| ID | Standing | Physical consequence |
|---|---|---|
| CL-004 | Proposed | Keep the 120 m chamber forward on the fixed axis with the dais at its center. Budget a 16 m diameter occupied gallery. The surrounding medium and second way out remain open. |
| CL-005 | Proposed | Put two opposing transfers on the wheel, quiet quarters on one arc and social spaces on the other. Keep a continuous bypass. |
| PD-036 | Derived | Show the 26 m axial gap between wheel band and arena rear pole occupied in part by the fixed trunk. Draw a bearing boundary before detailing the transfer. |
| PD-037 | Conditional | Reserve two aft 150 by 90 m radiator banks for the 300 K case. Protect views from both faces and reserve a separate approach study for visiting traffic. |
| PD-038 | Open | Show the second independent gallery escape path and its pressure isolation before treating the watch position as habitable. |

## 7D • Surviving isolation

[Fault study](ORION__REPORT__STATION_SURVIVABILITY__v1.0__2026-12-13.md) · [Prior version](ORION__REGISTER__PHYSICAL_DESIGN__v1.4__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| CL-006 | Proposed | Terminate the second gallery passage in an isolated refuge with separate access to the transfer. |
| PD-039 | Derived | Mark the common bearing as a single point of failure. Reserve refuge space on both sides. |
| PD-040 | Proposed | Test three independently fed 150 × 105 m banks around the aft truss. Recheck traffic, mutual heating and sightlines. |
| PD-041 | Proposed | Branch passenger reception ahead of cargo handling. Identify where passengers remain if both approaches close. |
| PD-042 | Open | Map protected places by occupancy during relief overlap and loss of the bearing. |

## 7E • Physical arrangement

[Section](ORION__DIAGRAM__PHYSICAL_STATION__v1.0__2026-12-13.svg) · [Study](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) · [Prior register](ORION__REGISTER__PHYSICAL_DESIGN__v1.5__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| CL-007 | Proposed | Extend the fixed truss aft to x = −275 m. Place the docking node between the wheel and thermal banks. Keep two separate 75 m stationary circulation lanes. |
| PD-043 | Proposed | Alternate four residential sectors with four service sectors. Supersede the uninterrupted quiet arc in CL-005 for this trial. Preserve a continuous bypass and reserve local protection in each housing sector. |
| PD-044 | Open | Close the pressure layout around bearing, trunks, collars and locks. Prove separate access to the refuge without entering cargo handling. |
| PD-045 | Open | Show all moving and deployed envelopes including solar wings, Halo, antennae and visiting craft before accepting outer dimensions. |
| PD-046 | Proposed | Use demountable truss joints, hull repair patches and accessible spare interfaces to express incremental construction. Keep dates and build order open. |

## Shuttle Bay recovery • before 7F

[Evidence](ORION__RECOVERY__MCP_SHUTTLE_BAY__v1.0__2026-12-13.md) · [Previous register](ORION__REGISTER__PHYSICAL_DESIGN__v1.6__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| PD-047 | Owner-confirmed function | Include L1-EMB-MCP-SHUTTLE-BAY as a physical controlled admission, inspection and quarantine facility for incoming software and tools. The 7E room schedule omitted it. |
| PD-048 | Candidate region | Annotate the stationary docking complex adjacent to primary shuttle access. Show the adjacency as unresolved. No numbered bay, room, geometry, ship assignment or extra port follows. Do not absorb it into passenger reception, freight handling or the tug rack. |

## 7E supplement • Shuttle complex

[Study](ORION__REPORT__SHUTTLE_COMPLEX__v1.0__2026-12-13.md) · [Drawing](ORION__DIAGRAM__SHUTTLE_COMPLEX__v1.0__2026-12-13.svg) · [Previous register](ORION__REGISTER__PHYSICAL_DESIGN__v1.7__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| PD-049 | Archive | Preserve the station hangar, the Archimedes ceremony, Delta Scout standby, Engineering Ring Bay 3 and Lacewing home berth Bay 7 as evidence with differing authority. Neither ring rotation nor hangar atmosphere is resolved. |
| PD-050 | Proposed | Test a fixed service ring around the x = −40 m node. Reserve one shared, isolatable maintenance enclosure at a primary face and two removable exterior cradles. Include crew access to a sheltered work area. No additional primary or auxiliary port assumed. |
| PD-051 | Proposed | Compare an adjacent admission suite with an isolated annex. Keep it out of freight, passenger and refuge circulation. The 75 m³ test allowance is unplaced. |
| PD-052 | Open | Reconcile named bays and collar orientation with all twelve interfaces, cradle supports, service platforms, drone cell and tug movement before approving any simultaneous use. |

## 7E • Revised basis for the physical model

[Analysis](ORION__REPORT__VOLUME_BUDGET__v1.0__2026-12-13.md) · [Previous register](ORION__REGISTER__PHYSICAL_DESIGN__v1.8__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| CL-008 | Pilot direction | Treat the readout sizing figures as early specifications. Preserve their provenance and compare new geometry against them. Earlier references to a fixed 18,500 m³ ceiling are superseded for design work. |
| PD-053 | Proposed | Model a 56-cabin wheel initially. Reserve the axial option to widen it symmetrically from 8 to 16 or 24 m. Recheck bearings, docking and balance before expanding. |
| PD-054 | Proposed | Carry a separate 20 m refuge passage, two isolation lobbies, sheltered assembly room and enclosed drone shop as unplaced solids. Keep shuttle intake vestibules separate. |
| PD-055 | Derived | Mark nested geometry and pressure states. Subtract gallery and intersecting tube segments from arena volume before summing. Keep truss clearances, thermal areas and vehicle envelopes outside the room total. |

## 7F • Parametric station

[Review notes](ORION__REPORT__STATION_3D__v1.0__2026-12-13.md) · [Offline model](ORION__MODEL__STATION_3D__v1.0__2026-12-13.html) · [Prior register](ORION__REGISTER__PHYSICAL_DESIGN__v1.9__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| PD-056 | Proposed | Keep the wheel and fixed hub as separate assemblies. Inspect bearing, spoke attachment, sector closures and forward tube collars in section before allocating structural depth. |
| PD-057 | Derived | At 3 m working margin the reference 225° position causes two envelope overlaps. Test the smaller Helios envelope there. Preserve named home berths as unresolved constraints on both orders. |
| PD-058 | Open | Reserve independent geometry for the MCP suite, drone cell, assembly room and unplaced services before treating the 7E room program as packed. Visibility controls cannot remove an interface from the design. |

## 7G • Structure and service interfaces

[Review](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md) · [Model](ORION__MODEL__STATION_3D__v1.1__2026-12-13.html) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.0__2026-12-13.md)

| ID | Standing | Physical consequence |
|---|---|---|
| PD-059 | Proposed | Use a four-chord fixed backbone. Tie the arena latitude ring to the stationary trunk and keep the rotating wheel off that load path. |
| PD-060 | Derived | The bypass corner intercepts the old hub. Test an 8.5 m rotor bore and a separate fixed sleeve. Reserve transfer locks outside the swept bearing faces. |
| PD-061 | Proposed | Carry 56.6 m clear hangar length at the reference margin while both Archimedes records remain open. Split exterior closures serve a vacuum enclosure. |
| PD-062 | Open | Keep two trial solar wings, communications web, branch cooling lines and adjustable shield disk identifiable separately. Check shielding and appendage sweeps together before freezing the aft layout. |

## 7H • Computing and observation

[Study](ORION__REPORT__STATION_3D__v1.2__2026-12-13.md) · [Model](ORION__MODEL__STATION_3D__v1.2__2026-12-13.html) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.1__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| PD-063 | Proposed | Fit two ten-position rows inside the fixed 15 × 8 × 3 m Core room. Maintain access at both ends, a central service aisle and overhead paths. No new floor space is assumed. |
| PD-064 | Open | Locate separate data vaults, security operations, Noor Chamber, power conversion and independent cooling equipment. Do not compress every named Deck B function into the compute room. |
| PD-065 | Proposed | Keep an occupied central instrument gallery inside the 120 m envelope. Trial local directional panels and paired presentation routes. Preserve tube views and remove obstructions before claiming optical coverage. |
| PD-066 | Open | Reconcile two immersion chambers, three research nodes and the quantum-symbolic description. No duplicate main sphere, processor count or gravity mechanism follows. |

## 7I • Computational scale

[Study](ORION__REPORT__COMPUTATIONAL_SCALE__v1.0__2026-12-13.md) · [Model](ORION__MODEL__STATION_3D__v1.3__2026-12-13.html) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.2__2026-12-13.md)

| ID | Standing | Consequence |
|---|---|---|
| PD-067 | Conditional | The billion-entity, 1% detailed, 180-day trial requires six additional storage positions on 7H assumptions. Both Core rows are full. Study a separate vault before expanding the compute floor. |
| PD-068 | Open | Separate the live working set, authoritative history, independent recovery copies and disposable display caches. Provide a physically independent route to a recovery store before crediting a second site. |

## 7J · Continuity · 14 December 2026

[Study](ORION__REPORT__CONTINUITY__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.3__2026-12-13.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-069 | Candidate | Reserve two separate stationary archive rooms, each 9 × 4 × 3 m clear. Draw five cabinet positions, both aisles and a removal path in each. Leave the four vacated Core positions unallocated. |
| PD-070 | Open | Trace each room’s power, coolant, fiber and maintenance access to independent isolation points. A shared vulnerable trunk defeats separation. Protect Observatory sightlines, cargo clearances and bypass routes. |

## 7K · Archive integration · 14 December 2026

[Study](ORION__REPORT__ARCHIVE_INTEGRATION__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.4__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-071 | Candidate | Two stationary pods centered at (−23,10,4) and (−13.5,−10,4) m. Preserve 2 × 2 m shafts from opposite deck lanes. Reserve pressure closures clear of through traffic. |
| PD-072 | Open | Trace independent service centerlines through the shared stationary trunk. Resolve pipe returns, insulation, fire separation, supports, hatch turns and shielding before assigning availability. |

## 7L · Observatory autonomy · 14 December 2026

[Study](ORION__REPORT__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.5__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-073 | Candidate | Keep a separate service route along each of the two gallery tubes at y ±3 m. Reserve two internal bays centered at (90, ±4, 3) m. Keep access openings, dais and viewing volume clear. |
| PD-074 | Trial | Use one vacated B-row rack position at (16.7, −1.9, 1) m for a pending journal. Leave three positions open. Show a clear local indication of historical review even when remote links go dark. |

## 7M · Inhabited Observatory · 14 December 2026

[Study](ORION__REPORT__INHABITED_OBSERVATORY__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.6__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-075 | Candidate | Three restrained work positions face the same dais. Reserve a fourth position for relief outside both through routes. Keep local controls inside each position envelope. |
| PD-076 | Revised | Route upper withdrawal via x 86.2 and lower via x 93.8 then y −3. Keep the rear strip at z −5 free of parked hardware. Both routes still need usable releases at each post. |

## 7N · Observatory physics · 14 December 2026

[Study](ORION__REPORT__OBSERVATORY_PHYSICS__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.7__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-077 | Retain | Keep the recorded 120 m spherical boundary and central Command Dais. Show gallery glazing, blocked sightlines, active optical surfaces and pressure boundaries separately in section. |
| PD-078 | Comparison only | A 6 m wide rotating band at 50.30 m floor radius fits the 4 rpm trial. Show it only in the physics comparison. Leave clearance for competing optical concepts. No transfer, bearings or mass allowance established. |

## 7O · Technology frontier · 14 December 2026

[Study](ORION__REPORT__TECHNOLOGY_FRONTIER__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.8__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-079 | Open | Draw separate plant and occupied heat paths before sizing the aft silhouette. A 600 K plant rejection trial adds 6,885 m² emitting surface at 40% conversion under stated assumptions. No installation credited. |
| PD-080 | Conflict | Preserve the 67 m wheel as an early trial. Compare 3.46 rpm at the same radius against a 201 m radius at 2 rpm before fixing bearings, transfer geometry or deck gravity. |
| PD-081 | Candidate | Extend recorded tactile guidance to the gallery threshold for fit tests. Keep kinetic surfaces, pressure boundaries and optical hardware distinct. |

## 7P · Helios-9 · 14 December 2026

[Study](ORION__REPORT__HELIOS_9__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v2.9__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-082 | Trial | Reserve two 20 × 7.2 m cylindrical module envelopes inside the earlier aft plant. Maintain two axial withdrawal corridors and a clear remote transfer volume beyond the cold structure. Resolve the Deck H bay location before assigning interfaces. |
| PD-083 | Trial | Three cold banks extend to 155 m radius. Three separate hot banks span 50 × 28 m each aft of the cores. Show service roots, independent isolation and possible heat exchange between faces. |
| PD-084 | Open | 17 m shield radius passes one outline only. Reserve local reactor shielding, remote maintenance and a shielded transfer interface separately. No radiation credit follows from the drawing. |

## 7Q · Station energy demand · 14 December 2026

[Study](ORION__REPORT__ENERGY_DEMAND__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.0__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-085 | Open | Trace separate power and heat paths for render equipment, gallery instruments, the field boundary and any future floor actuators. Identify where energy actually dissipates. |
| PD-086 | Conditional | Locate the legacy 12.8 MWh reserve, its independent feeders, converters and isolation boundaries before assigning outage coverage. No fleet charging or interfacility export terminals assumed. |

## 7R · Physics boundary · 14 December 2026

[Study](ORION__REPORT__PHYSICS_BOUNDARY__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.1__2026-12-14.md)

| ID | Status | Drawing requirement |
|---|---|---|
| PD-087 | Keep open | Retain the 120 m boundary and fixed central work area in the baseline. Identify the local frame and any moving floor separately. Leave the ring and any gravity-generating shell in comparison views only. |
| PD-088 | Proposed test | Reserve a clear sightline to a calibrated release point, floor reference and independent attitude marker. Record position relative to the axis. A timer alone poorly separates the two 0.9 g cases. |

## 7S · Field hypothesis · 14 December 2026

[Study](ORION__REPORT__BOUND_FIELD__v1.0__2026-12-14.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.2__2026-12-14.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-089 | Conditional | Draw the 10 m uniform sphere and outer taper separately. Show the polar reversal zones and shell clearance on section drawings. |
| PD-090 | Conditional | Keep both offset tubes in the load model. Evaluate a midplane transfer route and restraints before assuming a walkable approach. |
| PD-091 | Open | Locate source supports, heat removal and service clearance before treating any part of the boundary as installed hardware. |

## 7T · Full-volume voyages · 15 December 2026

[Study](ORION__REPORT__IMMERSIVE_VOLUME__v1.0__2026-12-15.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.3__2026-12-14.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-092 | Pilot direction | Reserve the complete spherical interior for shared spatial representation, including below the dais and behind observers. Supersedes the unassigned volume in 7N. |
| PD-093 | Trial | Stow the 7M shared panel during immersion. Model the floor, tube skins, service bays, fellow observers and restraints as physical occluders. |
| PD-094 | Proposal | Draw optical apertures and return cooling at the boundary with service access from outside. Keep opaque field machinery out of open sightlines. Verify radial allowance before fixing shell diameter. |

## 7U · Bridge and walking floor · 15 December 2026

[Section model](ORION__MODEL__OBSERVATORY_SECTION__v1.0__2026-12-15.html) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.4__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-095 | Pilot direction | Remove the central screen entirely, including retractable and stowed versions. Supersedes PD-093. Command faces an open volume with low flanking consoles and an aft accessway. |
| PD-096 | Trial | Draw a 16 × 12 m bridge at local (−42, 0, 0), with the command position central on the deck. Retain a geometric-core comparison pending resolution of the dossier wording. Replaces PD-065, 073, 075 and 077 gallery assumptions for this drawing. |
| PD-097 | Trial | Draw a 44 m diameter solid-mode Nullplane 6 m above the pole and a separate lower threshold. Show underside service margin, occupied edge and sightlines from the bow. |
| PD-098 | Open | Reserve external circulation and emergency alternatives for both entries. Show the actual pressure boundary before enclosing any observer in a new volume. |

## 7V · Chamber habitability · 15 December 2026

[Study](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.5__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-099 | Trial | Reserve the sphere as a distinct pressure zone. Route loads from both decks into dedicated frames and collar rings. Keep optical tiles removable without disturbing the gas barrier. |
| PD-100 | Trial | Draw two aft bridge exits at z ±3.5 m and opposing floor exits. Separate external refuge and circulation paths remain to be located. No redundant egress credit yet. |
| PD-101 | Trial | Carry the 8 m rise into machinery packaging with the 6 m rise as comparator. Keep a 2 m passive perimeter and a flush stationary surface for shared walking. |
| PD-102 | Rejected for installation | Do not place crew or optical hardware in an assumed harmless field gap. The ideal double shell imposes reversed acceleration at the poles. |

## 7W · Rotation and group traversal · 15 December 2026

[Study](ORION__REPORT__ROTATION_AND_VOYAGES__v1.0__2026-12-15.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.6__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-103 | Retain | The open bridge and fixed walking disk remain the working layout. Preserve the 2 m perimeter reserve. Extend visible terrain past it while keeping edge cues perceptible. |
| PD-104 | Comparison only | Draw a 45 m radius cylindrical band at x +26 m only as an alternative. Its occupied volume conflicts with full immersion. No rotating pressure shell or installed band assumed. |
| PD-105 | Proposed | Test a continuous circular walk on stationary terrain before allocating independent floor drives. Keep mapped distances, turns and real boundaries verifiable. |

## 7X · Group travel and rotating access · 15 December 2026

[Study](ORION__REPORT__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.7__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-106 | Retain | Keep fixed bridge, direct floor entries and locked walking surface for the reference layout. Map body clearance along the entire route and keep physical edge cues visible. |
| PD-107 | Conditional | A rotating inner sphere needs a polar interface, cabin envelope, co-rotating transfer route and refuge on the moving side. A parked walkway needs a clear swept volume, indexed stop and positive lock. |
| PD-108 | Alternative | A meridian carriage outside the visual liner avoids a central spoke but consumes shell depth and must cross optical, service and pressure layers. A separate track needs a separate layout. |

## 7Y · Holophotonic Observatory · 15 December 2026

[Study](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.8__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-109 | Derived for trial | Preserve the direct ray from (16.575, −52, 0) through the arch to the forward rail. An opaque passive Nullplane interrupts this path. |
| PD-110 | Proposed | Integrate directional optical apertures into a load-bearing, stationary walking surface. Test seam wear, blocked tiles, thermal drift and accessible edge cues. |
| PD-111 | Proposed | Reserve independently serviceable optical sectors, calibration references, light containment and cooling on the interior side of the pressure barrier. No central panel or mandatory wearer equipment. |

## 7Z · Integrated layout · 15 December 2026

[Decision record](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md) · [3D model](ORION__MODEL__STATION_3D__v3.0__2026-12-15.html) · [Previous](ORION__REGISTER__PHYSICAL_DESIGN__v3.9__2026-12-15.md)

| ID | Status | Physical consequence |
|---|---|---|
| PD-112 | Selected for review | Stationary sphere centred at station x +90 m, equatorial command deck centred at x +48 m, direct floor portals at y −52 m. The 44 m diameter disk replaces the 6 m rise trial with an 8 m rise. Retire the central gallery, its two tubes, any shared display and the rotating Observatory from the reference drawing. |
| PD-113 | Working geometry | One 8 m wheel band at x 0 and 67.07 m floor radius. Only the habitat spins. Keep the central trunk, archive, cold and hot banks, aft fusion plant and docking complex fixed. Exterior extent includes the 0.35 m meridian offset. |
| PD-114 | Required drawing revision | Close the four portal collars, refuge continuation and pressure boundaries. Place external Halo rings and docking arms only after reconciling their functions, clearance and interfaces. The present six structural hoops carry no Halo identity. |
| PD-115 | Open | Establish a thickness stack for optical apertures, service access, gas barrier and impact shielding. A nominal 60 m radius is used for both optical and structural studies. Their physical surfaces cannot coincide. |
