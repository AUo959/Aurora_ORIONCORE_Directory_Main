# Orion 6D-8 | Human radiation resilience

Research proposal stacked on 6D-7 at 99c72b09b6a8d3f747b1ae823c5834d9afde3167. No station changes or occupancy clearance. Carry Keel forward as the passive reference and test staggered replaceable layers around workstations and passage openings. Keep a field-assisted comparator. The archive's intact exposure proxies, the photon calculation and the beam experiment answer different questions and must never be added together.

## What gets through a panel?

Geant4 11.4.1 serial FTFP_BERT_HP, G4NDL4.7.1, default production cuts, seed 42 reset per cell. Each cell fires 1,000 monoenergetic protons perpendicular to the center of a 2 m square homogeneous slab in vacuum. The downstream face is the sole internal boundary at its z coordinate. Count exiting tracks by parentage and particle, with event-level standard errors on counts per primary. One history can produce multiple tracks. Counts below include only three species/categories. No energy weighting or tissue.

| Material | MeV | g/cm² | Primary p | Neutrons | Secondary p |
|---|---:|---:|---:|---:|---:|
| G4_WATER | 200 | 20 | 802 | 63 | 54 |
| G4_WATER | 200 | 50 | 0 | 30 | 0 |
| G4_WATER | 500 | 20 | 825 | 146 | 152 |
| G4_WATER | 500 | 50 | 599 | 230 | 208 |
| G4_POLYETHYLENE | 200 | 20 | 799 | 57 | 46 |
| G4_POLYETHYLENE | 200 | 50 | 0 | 17 | 0 |
| G4_POLYETHYLENE | 500 | 20 | 820 | 123 | 163 |
| G4_POLYETHYLENE | 500 | 50 | 605 | 197 | 221 |
| G4_Al | 200 | 20 | 818 | 155 | 64 |
| G4_Al | 200 | 50 | 0 | 191 | 0 |
| G4_Al | 500 | 20 | 827 | 225 | 142 |
| G4_Al | 500 | 50 | 621 | 542 | 213 |

G4_WATER neutron yield per incident proton 0.230 ± 0.017 (one sampling SE).

G4_POLYETHYLENE neutron yield per incident proton 0.197 ± 0.016 (one sampling SE).

G4_Al neutron yield per incident proton 0.542 ± 0.034 (one sampling SE).

At 200 MeV the water result brackets the roughly 26 g/cm² continuous slowing-down range in [NIST range tables](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir5330.pdf). Zero observed transmitted primaries still leaves secondary neutrons. At 500 MeV the thicker panels show more outgoing neutrons for every material. That alone cannot rank biological protection. Retain aluminum structure where needed and compare water and polyethylene liners under identical structural constraints. No evidence here resolves a small difference between the two liners.

## Where can protection fail?

6D-7 columns, 65,536 directions per point through a 50 cm water shell. Mean uncollided 500 keV photon fraction using [NIST water](https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/water.html), exp(−0.09687 × column in g/cm²). This isolates gaps and ignores scattered photons.

| Point | Closed | Hatch open | Sector gone | Outer half gone |
|---|---:|---:|---:|---:|
| Sleep | .00471 | .00926 | .06762 | .00866 |
| Work | .00223 | .00477 | .25698 | .01308 |
| Passage | .00337 | .08555 | .04707 | .00591 |

Keeping the inner half during replacement cuts the exposed work-point fraction by about 95% versus full removal in this photon example. Test offset joints and a protected alternate route with actual doors, penetrations and evacuation clearances. Do not obstruct egress. No equivalent reduction assigned to charged particles.

## Who pays for readiness?

Use the prior fusion yard and fission station scenario. Each design gets 32 equally enumerated combinations of yard interruption, spare, field outage, recovery availability and medical readiness. These are sensitivity cases with no probability weights. Passage and refuge availability assumed here and separately fault-tested. A spare is extra prepositioned stock outside the opening schedule.

| Design | Installed t | Full spare t | Opening month nominal | On time /32 | Only transport gate missing |
|---|---:|---:|---:|---:|---:|
| Fixed | 50.03 | 2.60 | 61 | 32 | 8 |
| Keel | 135.17 | 6.81 | 78 | 16 | 4 |
| Breakwater | 85.03 | 2.60 | 79 | 16 | 4 |
| Hybrid | 120.08 | 4.80 | 84 | 16 | 4 |

Reserve the largest full sector as the repair capacity bound. Each fits the reference monthly 10 t feedstock, 8 t freight and 7 t assembly allocations. With dedicated capacity, review occurs in month 1 with stock, month 3 without, or month 8 without stock after six months of freight interruption. No allowance for competing demand, inspection failures or stock replenishment. The repair clock is separate from the opening scenario. Sponsor must fund fabrication and replacement stock, carrier must reserve freight and return places, station engineering must maintain independent refuge access and demonstrate repair under loss of power. These are proposed responsibilities without committed funds.

Field loss reverts to the passive case for the inherited six-year rolling scenario with leave. Active performance remains a prior assumption. No field trajectories or dose during a breach modeled. If the liner is unavailable, request relocation review and verify passage, surviving refuge and recovery independently. No automated release in any case.

## Medicine and follow-up

Prioritize exposure avoidance, maintained shielding, fit-for-purpose dosimetry and protected sleep and work. Flight medicine should privately review cumulative exposure across transfers, leave and repeat assignments, arrange follow-up and discuss uncertainty before further travel. The [NASA exposure standard](https://www.nasa.gov/reference/4-0-human-performance/) requires compatible dosimetry before comparison. Do not compare archive proxies directly to career limits.

[FDA countermeasures](https://www.fda.gov/emergency-preparedness-and-response/medical-countermeasure-mcm-issues/radiological-and-nuclear-emergency-preparedness) include filgrastim and pegfilgrastim for hematopoietic acute radiation syndrome. Give no chronic protection credit. Require clinical oversight, appropriate diagnostics, verified storage history, viable inventory through return delays and replacement funding. Quarantine uncertain stock pending pharmacy review. [NASA pharmaceutical care](https://www.nasa.gov/wp-content/uploads/2026/01/ochmo-mtb-012-pharmaceutical-care.pdf) informs the stability question. Keep investigational mitigators outside operational assumptions.

The medical bit represents facility readiness only. No longitudinal records are collected. Before any integration, medical and privacy leads must resolve consent, access, retention, withdrawal and cross-provider transfer. Keep individual histories out of Liora, shared memory, Command and security. The projection accepts only facility booleans. Its rejection tests cover that boundary only.

## Reproduction and release criteria

Use Python 3.12 with NumPy and SciPy and the 6D-7 control archive SHA-256 860d2b55a5279a5c34fdbf590b92fbcd303c781e9f03d45020b176b062603c1f in ORION_SHIELD_ARCHIVE. For beam runs install geant4-pybind==0.1.3 and initialize its standard data on first import.

```sh
python tools/ORION__ANALYSIS__RADIATION_RESILIENCE__v1.0__2026-12-12.py
python tools/ORION__ANALYSIS__RADIATION_RESILIENCE__v1.0__2026-12-12.py --slabs
ORION_GEANT4_TESTS=1 python tests/ORION__TEST__RADIATION_RESILIENCE__v1.0__2026-12-12.py
```

Next require independent measured secondary spectra, multiple seeds and cut sensitivity, route-specific solar events and galactic heavy ions, complete station and vehicle mass geometry, field maps including failure transitions, organ phantoms and a qualified dose conversion with uncertainty. Benchmark against measurements before medical review. No crew actors, private records, operational integration or canon changes.
