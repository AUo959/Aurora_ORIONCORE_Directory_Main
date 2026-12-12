# Orion P3 | How much of the station had to exist already?

**Construction origin and site remain unresolved.** A dated expansion supports an earlier inhabited facility. The surviving mass and shipping references constrain throughput much better than they identify a builder.

## What survives in the record

The companion register adds ten line-level entries to P0, with hashes, source families and limits. Treat the recovered fleet timelines as historical leads. CloudBank's config/l1_fleet_authority_receipt.json explicitly excludes archived missions from current operational authority.

- The 2023 fleet-engineering career entry and 2023–24 Gamma production run imply supporting institutions. The addendum associates Northrop-Shimizu with the L5 facility OMC-7, titanium powder fusion, vacuum coating, electronics and integration. It supplies neither a founding date nor a heavy module production rate. A background in Gateway work establishes personnel experience only.
- The Helios archive dates keel laying to August 15, 2024 during station construction. The Archimedes archive describes an October 22 hangar ceremony and October 29 integration of Module Bay Alpha as the first new habitat expansion. The module name supplies no evidence that Logistics Alpha carried it.
- Pioneer’s archived November 12 first supply run follows that integration by 14 days. A March 17 Pioneer incident in the addendum predates November commissioning. Keep both leads open. A build-stage event, name reuse or dating error would need separate evidence.
- The February 2025 solar expansion entry suggests continuing work. Its power and population claims cannot be reconciled directly with the November readout. The 200 kg truss request and six-month titanium sourcing note illustrate specialized imports without specifying construction tonnage.
- The physical-space record suggests a core and docking spine followed by bearings and a segmented ring, thermal systems, ports and life support. Use that as an assembly hypothesis only. No source provides stage masses.

**Logistics Alpha.** P0 identifies Hassan, a 15,000 t capacity, 8,200 t loading entry, 127 t delivery and Bay 2 receiving activity. None establishes an original construction charter, yard, commissioning date, industrial route or direct offload rate. A retained construction carrier, a regional warehouse and a later transport can all fit. A 45 t load uses 0.3% of the listed capacity if carried alone. Capacity units and co-loading matter.

## Separate origins from transfer legs

The unit of accounting is retained mass. Count an Earth-origin module once even if it later rides Alpha. Orbital sourcing means mass supplied by an orbital yard, leaving its upstream feedstock open. A local factory cannot make mass appear. Under ideal retention and recurring lots treated as full except the last, the following scenarios cover a final 84,000 t.

| Illustration | Present at start | Direct Earth t | Orbital yard t | 45 t lots | 15,000 t lots |
|---|---:|---:|---:|---:|---:|
| Earth modules | 0 | 84,000 | 0 | 1,867 | 0 |
| Orbital modules | 0 | 0 | 84,000 | 0 | 6 |
| Staged Earth | 63,000 | 21,000 | 0 | 467 | 0 |
| Staged hybrid | 63,000 | 5,250 | 15,750 | 117 | 2 |

The 75% starting mass and 25% direct Earth share in the hybrid are illustrative. Today's typical shipment every 180 days would span 335,880 days from first to last launch for Earth modules alone. That rejects extrapolating routine provisioning to a short build. Larger launchers, parallel launches and prepositioning remain possible. Six bulk loads require 14,000 t average for full construction. At 8,200 t each it takes eleven. Neither count demonstrates that Alpha existed then.

## Bulk transfer stress test

Take October 29, 2024 to November 18, 2025 as a 385-day test window. Neither endpoint establishes an actual build boundary. Zero starting mass is a counterfactual throughput control. Assume lots already available upstream, one serial receiving line and seven days of handling before credit. No processing-rate or launch feasibility is inferred.

CloudBank samples one campaign-wide load factor (uniform 50–100%), retention (90–100%) and first arrival (45–70 days borrowed from Earth transit as a sensitivity range only). All three inputs are independent assumptions. Later arrivals follow a fixed cadence. Vary only cadence and existing share with paired seed 42, 10,000 draws per cell. Fractions show sufficient delivered mass by cutoff. They are not probabilities of a history. Assembly time, upstream production, displaced ordinary cargo and propulsion of the bulk carrier are unmodeled.

| Arrival interval | Start 0% | Start 25% | Start 50% | Start 75% |
|---|---:|---:|---:|---:|
| 45 days | 46.90% | 85.74% | 100% | 100% |
| 90 days | 0% | 0% | 52.96% | 100% |
| 180 days | 0% | 0% | 0% | 52.96% |

At 90 days exactly four arrivals clear handling. Even perfect full loads leave at least 24,000 t to explain by earlier construction or another channel. At 180 days two clear, leaving at least 54,000 t. The identical 52.96% cells each require 10,500 retained tonnes per lot. A faster 45-day line clears seven or eight lots and removes the hard lower bound. This is why a dated unloading ledger matters more than another capacity estimate.

## Five-site check

Apply P2's median 57.5-day controlled arc and illustrative 450 s specific impulse to the direct Earth portion only. Rounded ideal propellant floors exclude launch, dry mass, depot delivery and orbital fabrication inputs. The final column repeats P2's 72-hour dispatch screen for a hypothetical Earth–Moon L5 factory, in its rotating frame.

| Site | Earth-only propellant t | Factory displacement rate km/s |
|---|---:|---:|
| Earth–Moon L4 | 157,675 | 2.57 |
| Earth–Moon L5 | 155,663 | 0 at shared reference point |
| Earth–Moon L2 | 174,877 | 1.62 |
| Sun–Earth L1 | 123,898 | 4.27–7.24 |
| Sun–Earth L2 | 123,320 | 4.31–7.28 |

The alternative Sun–Earth L5 factory requires over 570 km/s in the same direct-dispatch screen for every candidate. The service contract concerns priority parts. Do not apply that clock to bulk freight. No evidence ties a particular arrival cadence to a site, so the common bulk sweep is evaluated once. Orbital sourcing leaves an unpriced leg, not free transport. No location ranking follows.

## Next evidence and replay

Seek the first habitat module bill of lading, the pre-expansion mass survey, Alpha's yard and conversion records, bulk port logs and OMC-7 origin and fulfillment records. For P4 keep imported feedstock, finished modules, transfers, stores and losses in separate accounts. Do not carry the illustrative 75% starting mass into canon.

Run from ORIONCORE on P2 commit 87866571e8bb4afe459d7ffdba35d107ae71f3a4 plus this change. Use the pinned siblings in the register and the P2 Python environment.

    python3 tools/ORION__ANALYSIS__INDUSTRIAL_HISTORY__v1.0__2026-12-12.py ../canon ../aurora-cloudbank-symbolic
    CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic python3 tests/ORION__TEST__INDUSTRIAL_HISTORY__v1.0__2026-12-12.py

The JSON includes results, parent register digest and source pins. Use --seed and --draws for sensitivity. P2 and the P1 engine integrity check run before the P3 sweep. No files in those sibling repositories are changed.
