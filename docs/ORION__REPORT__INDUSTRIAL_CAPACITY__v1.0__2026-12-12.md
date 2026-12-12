# Orion 6B • What has to be built before Orion?

**Keep two industrial histories for Phase 6C.** Earth can supply the full structure inside this mass model. A lunar industry can reduce Earth launch requirements considerably if it also supplies propellant. A mine dependent on imported propellant loses that advantage in the baseline. No run establishes a need for another inhabited facility.

## Earliest industrial milestone by annual Earth launch allocation

Each launch represents 100 t placed in Earth parking orbit, including transfer hardware and propellant. Years mark delivery and installation of 84,000 retained tonnes plus two years for commissioning. Every dated result also funds five subsequent years of modeled upkeep. These dates leave computing, actual crew return capability, safety and institutional approval open.

| Annual allocation | Earth supply | 60% lunar, imported propellant | 60% lunar, local propellant |
|---:|---:|---:|---:|
| 60 | 2103 | Review incomplete by 2120 | 2076 |
| 120 | 2071 | 2078 | 2058 |
| 240 | 2057 | 2060 | 2058 |

The fast Earth case overtakes the local option because the latter must deliver a plant, start production and process a fixed lunar share. Allowing variable sourcing could improve either hybrid. All alternatives assume a functioning receiving yard from 2041. Establishing that yard remains an upstream dependency.

### Minimum annual allocations found for Phase 5C milestones

Exhaustive integer sweep from 1 through 300 dedicated launches per study year. A dash means no success in that range. No likelihood is assigned to the availability of this lift.

| Deadline | Earth | Lunar with imported fuel | Lunar with local fuel |
|---:|---:|---:|---:|
| 2056 | 241 | — | — |
| 2060 | 187 | 234 | 104 |
| 2073 | 110 | 136 | 65 |
| 2103 | 60 | 73 | 39 |

## The price of the 2058 case

At 120 annual launches, the locally fueled chain reaches peak annual requirements of 25,000 t of ore at 20% yield and a separate 46,143 t of volatile feed at 10% recovery. The second stream supplies 4,614 t of usable propellant. No surveyed deposit, water source, compatible propellant chemistry or production facility is established. At assumed processing intensities of 2 and 4 kWh/kg respectively, those streams alone require 27.1 MW averaged across the busiest 360-day year. Excavation, storage losses, outages, heat rejection and habitation would need separate budgets.

The yard needs about 353 full-time equivalents at peak at 80 labor hours per retained tonne and 1,600 hours per worker-year. This is a work requirement shared in principle across automation, remote operators and local labor. It cannot be converted directly into residents. The assumed 8,000 t/year installation limit represents 400 equivalents. OMC-7's documented equipment manufacturing and parts service provide no rated heavy assembly capacity. Model the yard separately until the Pilot resolves its identity.

Single changes at 120 launches move the local case from 2058 to 2069 at 10% ore yield, 2068 with 200 t instead of 500 t of usable propellant storage cycled 12 times annually, and 2063 after an eight-year startup instead of three. Reducing direct transfer cost from 4.8 to 4 km/s advances Earth supply to 2066. Doubling station spares to 1% delays it to 2073.

## Material accounting

[Scenario inputs](../catalog/ORION__SCENARIOS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.json) are design probes. Phase 5C supplies the target and Phase 3 separates sources at 95% retention. The 2041 date is Phase 5C's mean yard readiness. Phase 2 supplies the ideal rocket equation. Assume 450 s specific impulse and expendable dry hardware at 15% of delivered cargo. Direct service uses 4.8 km/s as a representative stress value. Plant landing and lunar departure use 6 and 2.6 km/s as hypothetical budgets. No site-specific trajectories or propulsion assignments follow. Phase 6A's urgent courier budgets do not apply to bulk freight.

Each annual step prioritizes upkeep, then Earth delivery of the 1,500 t lunar plant where applicable. Allow three full years after landing before output. Charge the Earth stream for landing lunar departure hardware and any imported lunar propellant, including the landing stage and its own propellant. Process lunar material first within the annual yard limit and spend remaining lift on direct freight. No credit for return hardware, recovered scrap or unscheduled spare lift. Flows are divisible and can be used within the same year. The 500 t tank and 12 turns impose a throughput ceiling without a daily inventory model.

The Phase 4 watch manifest for 48 residents with overlap contributes 19.5144 t per two 180-day cycles for food, makeup water and titanium. Phase 4B reconciles 12 projected identities and three support entries. Reserve an illustrative 2 t of additional spares per entry per year, including grouped assets as single entries. Add 0.5% of opening installed mass annually for other station replacements. These proxies exclude entire hull replacement, plant upkeep, operating fuel and passenger service. No capacity is borrowed from the projected fleet.

At full mass the sum is 469.5 t delivered annually, requiring roughly 1,602 t at parking orbit or 17 whole launches at baseline. The two routine 45 t shipments alone would fall short under these assumptions. An Earth launch outage in 2073 breaks the 120-launch Earth case during the post-build check because no reserve stock is credited. This is an unmet allocation, not a prediction of harm.

## Review and replay

Phase 6C should compare a remote yard with an inhabited yard and a distributed supplier network. Test whether local staffing, transit lead times, plant support and inventory justify an additional habitat. Seek evidence for propellant supply and real assembly productivity before ranking locations. The Pilot owns any installation or historical decision. No deployed systems, actor sessions or canon changes.

Run from ORIONCORE with CANONREC pointing to CanonRec at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK pointing to aurora-cloudbank-symbolic at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08.

    python tools/ORION__ANALYSIS__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.py
    python tests/ORION__TEST__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.py

Rows give annual launches, strategy, status, milestone or cutoff, peak worker equivalents, ore tonnes, lunar departure propellant tonnes, volatile feed tonnes, mean MW in peak year and cumulative parking-orbit tonnes through review. Sensitivities and deadline sweeps follow. Tests cover source scope, mass conservation, launch and yard ceilings, outage, missing local fuel and reversal of ordering.
