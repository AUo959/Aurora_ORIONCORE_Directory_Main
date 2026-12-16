# Orion 7Z | A physical baseline for the Observatory watch

15 December 2026 · Review draft based on 7Y d853353df397c8fd1beb05301daf027d2bb95dfa

[Open the complete 3D model locally](ORION__MODEL__STATION_3D__v3.0__2026-12-15.html) · [Numerical cases](../catalog/ORION__RESULTS__STATION_SYNTHESIS__v1.0__2026-12-15.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v4.0__2026-12-15.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v4.0__2026-12-15.md)

**Carry one stationary Observatory and one rotating habitat into Phase 8.** Select the elevated command deck, independent lower entrance and optical walking floor. Model the consequences of a service being unavailable. There is no demonstrated gravity system, complete pressure vessel, evacuation route or balanced industrial supply chain. The drawing supports a simulation of decisions under constraints. It cannot certify habitation.

## How to review the model

Download the HTML and open it locally. Start at Overview. Run the wheel and switch to Arena, Bridge, Floor and Section. The chamber stays fixed. In Section turn off the floor patch. The line from the forward rail to the arch disappears. This is an optical path check. It does not stop the engine. In Docks open the maintenance doors. Use Bearing to inspect the fixed sleeve. Compare one and two radiator pairs, then increase the optical load. The energy and supply controls operate on the same geometry. Reset restores the reference. Earlier dated viewers retain superseded alternatives.

## Selected spatial arrangement

Distances are metres along station x, increasing toward the Observatory. The habitat centre is zero. Station x equals chamber x + 90. Transverse y is up at the bridge. The drawing spans x −335 to +150.35 including the outer hoop offset. That is 485.35 m of drawn solids, excluding flight clearances, full solar sweep and unplaced appendages.

| Zone | Working placement | Reason and limit |
|---|---|---|
| Heat rejection and plant | Hot banks −335 to −285, twin plant envelopes −275 to −245, 17 m outline shield, cold banks −245 to −95 | Isolate heavy service from the observation end. Three pairs installed in the trial, two operating. Projected shadow clearance 0.47 m gives no dose protection credit. |
| Power and communications | Solar wings at −82, open communications web at −63 | Preserve separate solar and heat surfaces. No solar credit in the watch budget. |
| Logistics | Fixed service node −40. Five shuttle hull envelopes and one shared 56.6 × 22.4 × 15.2 m vacuum work cell | Keep passenger reception separate from Core freight. The 15 envelope pairs clear in the reference drawing. This does not assign six certified berths. |
| Residential wheel | 67.07 m walking radius, 8 m band, 2 rpm, 56 cabin pitches | About 0.30 g at the walking surface. Two spokes share one hub. The 8.5 m bore gives the bypass outline 0.38 m clearance. No verified seal or independent exit. |
| Stationary trunk | −45 to +30, dual lanes, separated vaults, Core room +5 to +20 | Keep committed simulation work running independently of observer presentation. Acknowledged continuity and authority require the existing operational interfaces. |
| Observatory | Fixed 120 m sphere, nominal +30 to +150, four trial stays and six structural hoops | The structural hoops are drawing proposals. The six named Halo rings require their own location and function decision. |
| Command deck | +42 to +54, 16 m across at y 0, aft approaches at z ±3.5 | Dais at +48, low flanking consoles, open bow. No shared screen or stowage mechanism. |
| Expedition | Disk at y −52, diameter 44, active diameter 40, opposed entries at x ≈60.07 and 119.93 | Walkers enter at terrain height. Underside radial margin 2.62 m in the ideal sphere. Aft and forward continuation beyond the shell is unplaced. |

A candidate watch route starts in the wheel, transfers at the matched hub and reaches the Deck A lobby by the crew lane. The two bridge approach centre lines terminate at the skin. A terminal collar must still join the lobby to these lines. Their z offsets lie beyond some lobby boundaries. Do not route people through the sphere wall by coordinate coincidence. Lower entries likewise have no verified link to a separate refuge. The trunk meets the nominal sphere at one tangent point. An actual pressure joint and the 0.35 m rib allowance need local cutouts. The prior two-tube handoff and battery trials are retired for this drawing.

## Reconciled ledgers

### Space and mass

Start with the [7K room program](ORION__REPORT__ARCHIVE_INTEGRATION__v1.0__2026-12-14.md). Remove the retired gallery and both tubes, π(8² × 10 + 2 × 1.5² × 55) = 2,788.16 m³. The remaining 16,512.37 m³ is a partial program outside the chamber. New external routes and lock volumes still need pricing. The early 18,500 m³ cannot describe all connected gas space in this design. The 904,779 m³ sphere includes the bridge and walking surface. Do not add those rooms again. At the [7V](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md) dry-air trial of 101.3 kPa and 22 °C the chamber alone needs about 1,082 t before displacement. This is a conditional common-atmosphere case.

| Partial mass at middle proxies | Tonnes |
|---|---:|
| Pressure packages outside arena and archive enclosures | 1,584.8 |
| Arena skin and ribs allowance | 2,940.5 |
| Chamber air | 1,081.8 |
| Aft lattice and shield disk | 590.9 |
| Radiators and solar wings | 1,540.9 |
| Hangar and wheel services | 1,046.1 |
| Compute, vault equipment and distribution | 48.8 |
| **Partial subtotal using unrounded rows** | **8,833.9** |

The [structural model](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md) is rebuilt at the selected bank and shield dimensions. Remove the separate gallery pressure package, tube shells, twelve old display modules and their render packages. The 7V 200 MPa sensitivity puts 1,867.6 t of ideal membrane inside the 2,940.5 t arena proxy. The 1,072.9 t difference has to cover still-unverified structural demands. It is not proven capacity. The pressure membrane and the optical aperture currently use the same nominal radius, so the next mechanical drawing needs a thickness stack.

The gap to the early 84,000 t comparator is **75,166.1 t unassigned**. The subtotal omits major machinery, deployed hardware, active optics, bridge and floor structures, bearings, continued passages, much shielding, other fluids and stores. Retain installed, docked and visiting masses separately. The early total is neither a target to fill nor a payload allowance.

### Energy, cooling and consumption

Use the [7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) intermediate trial for comparison, with 6,000 equivalent views at 90 Hz, 1 arcminute, 1 nJ/sample and 15 W/m². This is a sensitivity point with no demonstrated coverage. Replace 840 kW of old rendering and gallery demand once with 701.39 kW of boundary demand and 80.20 kW of synthesis. The resulting bus is 17.9356 MW. Against the early 18 MW allocation only 64.4 kW remain for all unpriced additions. Pressure circulation, gravity, acoustic actuators and control losses have no new allowance unless shown to fit existing lines.

At 40% conversion, 44.839 MW thermal input becomes 20.626 MW cold-side and 24.213 MW hot-side rejection when all useful output ultimately dissipates locally. The [7Q model](ORION__REPORT__ENERGY_DEMAND__v1.0__2026-12-14.md) retains the 7P geometry and conversion-loss split.

| Case | Bus MW | Cold margin MW | Hot margin MW | Disposition |
|---|---:|---:|---:|---|
| Reference, two pairs | 17.936 | +0.285 | +7.777 | Conditional pass |
| Same, one pair left | 17.936 | −10.170 | −8.218 | Cannot sustain watch |
| Same, three pairs | 17.936 | +10.740 | +23.773 | Thermal margin with no idle pair |
| 25 W/m², two pairs | 18.403 | −0.253 | +7.146 | Allocation and cold path fail |
| 6 million views, three pairs | 98.051 | −81.393 | −84.383 | Both paths fail |

The nine combinations in the viewer have two conditional passes. No untested load shedding or instantaneous standby takeover is assumed. Even the 17.154 MW remaining if the entire optical allowance vanished exceeds the one-pair case. Preserve the distinction between available rating, conversion and demand. No evidence reconciles the 1.2 GW figure with sustained generation or an onboard consumer. A hypothetical [Helios-9](ORION__REPORT__HELIOS_9__v1.0__2026-12-14.md) D–He3 trial consumes 1.50 kg D and 2.25 kg He3 in 340 days at the reference point under perfect burn. This does not establish a reactor, fuel stock or supply source.

### Deliveries and human continuity

The [180-day service study](ORION__REPORT__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.md) supplies a 48-resident scenario with relief overlap, two typical 45 t lots per 360 days, 19.5144 t routine demand and a separate 30 t fleet spares assumption. Use the full 84,000 t comparator only to reproduce replacement sensitivity. Applying the rate to the partial mass would underprice demand. Count dry-air makeup as incremental only if absent from existing stores.

| Trial per 360 days | Result |
|---|---:|
| 0.5% replacements and 0.1% chamber air loss | 470.596 t demand, 380.596 t shortfall |
| 0.04% replacements and same air loss | 84.196 t demand, 5.804 t remaining |
| 0.04% replacements and 1% air loss | 93.933 t demand, 3.933 t shortfall |

With 0.1% makeup the break-even imported station replacement fraction is 0.0469% before omitted demands. This conditional arithmetic does not prove local fabrication. Confirm actual delivered items, reclamation yields, commissioning cargo and other suppliers. Initial chamber fill alone represents at least 25 typical lots or 91 theoretical 12 t movements. Preserve the Earth–Logistics Alpha–Pioneer handoffs. Do not count possible constellation facilities or an 8,200 t loading entry as a receipt.

The inherited daily replay receives usable goods on day 163 normally, day 223 after delay or day 340 after a missed receipt. Food first runs short on day 210 in both disrupted cases. This replay uses different opening stocks from the annual supply calculation. The 87% self-sufficiency and 180-day reserve claims still need item definitions. Keep passenger movements separate. A proposed carrier, a free cabin pitch or a physical shuttle envelope grants no seat, rescue capacity or relief officer.

## Decisions for the Pilot and system owners

The two registers retain historical IDs and evidence. The following resolutions take precedence for the 7Z fixture only.

| Question | Working resolution | Decision before promotion |
|---|---|---|
| Purpose, placement and appearance | Preserve the full-volume Observatory, Node 7, Orion Core, open starship bridge and separate walk-in Nullplane. | Pilot resolves whether [“at core”](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L145-L164) permits the dais central on the offset deck. Keep the station command function distinct. |
| Geography and chronology | Leave the Lagrange pair, exact point, neighbouring installations and history conditional. | Project historian and flight planning reconcile geography, predecessor dates and actual transfer opportunities. No extrapolated site becomes a supplier. |
| Decks and occupancy | A–H are functional references. The aft plant may be serviced from engineering without placing its cores on a spinning deck. | Architecture resolves numbered levels, Deck H, the 150-person early capacity and full pressure plan. Fifty-six pitches do not demonstrate emergency occupancy. |
| External interfaces | Show fixed docking and one shared long-hull cell. Retain MCP bay records without assigning all names to physical doors. | Fleet owner reconciles four primary bays, eight auxiliary ports, two arms, six Halo rings, numbered hull locations, full manifests, thrust discrepancies and swept clearances. No equality between counts assumed. |
| Gravity | Separate 0.30 g wheel from the 0.9 g Observatory event. Rotation of the chamber is excluded. | Physics owner must explain a released object, atmosphere and entry transitions without reversed loads at doors. No accepted field mechanism. |
| Compute and reality | One authorized time, scale and revision per group. Allow replay and missing data. A display fault cannot fabricate or roll back L2 history. | Core and archive owners verify independence, restoration and delivery across faults. Prior measured engine costs do not price universal detailed simulation. |
| Optics and human experience | Floor and shell cooperate. Keep solid mode for groups and the physical edge visible. | Optical and crew leads validate multi-view focus, real occlusion, coverage, latency and the twelve Sentari assignments. No control authority follows from an L3 name. |
| Life safety | Retain refuge, shielding and isolation reservations. | Station engineering demonstrates real paths, containment, rotating transfer, power, heat, dose and rescue endurance. No operational approval follows from the model. |

## Minimum technology assumptions

Only one explicit departure from known mechanics is carried **if the 0.9 g event requires freely falling objects in this fixed chamber**. A controlled mass coupling must produce the observed local force while closing energy, reaction, torque and finite-time transitions. Neither a rotating habitat nor a boot restraint explains that observation. The 7S and 7V source laws do not qualify. Leave the mechanism unspecified.

The remaining demands are engineering hypotheses. Wide-angle wavefront synthesis over moving groups, calibrated floor apertures, computation close to the optical surfaces, high-duty power conversion and maintainable heat rejection need evidence. Fusion is a conditional plant model. Neither exotic propulsion, independent omnidirectional treadmills, unlimited computation nor fabricated L2 detail is required by this layout.

## Phase 8 entry

Begin offline with the ordinary watch and a relief arriving from the habitat. Require a real handover and allow waiting or refusal. Keep missing passage interfaces closed unless explicitly enabled as fixtures. Independently remove the bridge floor ray, one radiator pair and a scheduled receipt. Record who can still observe, whether heat balance can be restored, what continues in Core and when usable supplies arrive. Recompute actual load before crediting continued service. Occupancy and field operation must remain conditional. No new L1 duties or surveillance follow from this trial.

## Reproduction

    python tools/ORION__ANALYSIS__STATION_SYNTHESIS__v1.0__2026-12-15.py
    ORION_7Z_BROWSER=/path/to/chromium python tests/ORION__TEST__STATION_SYNTHESIS__v1.0__2026-12-15.py

[Analysis](../tools/ORION__ANALYSIS__STATION_SYNTHESIS__v1.0__2026-12-15.py) rebuilds the results and embedded ledger. [Checks](../tests/ORION__TEST__STATION_SYNTHESIS__v1.0__2026-12-15.py) exercise mass, geometry, accounting, delivery limits and the optional Playwright browser run. Static hull checks cover six boxes only. Prior phase data are reused, with no new live crew, GUMAS, radiation transport, propulsion or structural qualification run in the synthesis itself. No canon edits or deployment.
