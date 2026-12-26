# Phase 6D-5 • Fission for Earth–Orion transport

**Carry nuclear thermal propulsion into a larger transfer-stage study.** Keep fission electric propulsion as a separate freight hypothesis. The passenger schedule demands high arrival thrust. Neither concept establishes a flight-ready reactor or resolves legacy fusion records.

## Four paired circuits per study year

| Propulsion case | Earth refill t | Orion refill t | Combined t |
|---|---:|---:|---:|
| Phase 6D-4 chemical reference | 1,894 | 5,260 | 7,155 |
| Thermal, 900 s, 30 t added per hull, 16% tank factor | 806 | 1,497 | 2,304 |
| Thermal, 800 s, 60 t added per hull, 24% tank factor | 1,279 | 2,457 | 3,736 |

Totals rounded independently. [Phase 6D-4](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/223) supplies the high capture orbit, 4.3 and 4.4 km/s leg budgets, four isolated banks, loss of access to one bank at arrival, and reuse of residual fuel. The same assumptions apply to both ships. The thermal case heats hydrogen directly. Refill is propellant delivered to the ship. Reactor fuel is separate.

The 18-case sweep crosses 800 and 900 seconds with 0, 30 or 60 t of incremental equipment per hull and tank mass at 8%, 16% or 24% of maximum loaded propellant. Zero incremental mass is an optimistic control. Scaling uses the linearity of the previous tank closure in fixed mass. Equipment allowances cover hypothetical changes in engines, reactor isolation, cooling and shielding. No physical package has been demonstrated.

The middle case reduces refill mass by about 68%. The earlier 5,000 t/year lunar production scenario has no verified hydrogen fraction. If 1,497 t of hydrogen comes solely from water, the ideal 9:1 mass approximation requires roughly 13,500 t of water before losses, with oxygen coproduct. Reprice extraction, liquefaction, refrigeration, boil-off, delivery and competing users. No financial savings or spare lunar supply follows from tonnes alone.

## Where the savings run out

At 70.8 kg/m³, the passenger craft's 186.7 t maximum hydrogen load occupies about 2,637 m³. The escort requires 2,838 m³. A 36 m by 10 m cylindrical comparison envelope contains only 2,827 m³. The three 11 m by 3.6 m clear cabin cylinders alone add 336 m³. In this comparison even bare hydrogen and passenger cabins exceed the envelope before insulation, plumbing, structure, crew space or propulsion. Preserve the independent refuges. Evaluate a longer uncrewed propulsion and tank section with a separable passenger section. Measure the effect on rescue access, acceleration, docking and shielding before selecting it.

The proposed passenger craft is 196 t retained and 383 t at departure from Orion. With one bank unavailable, three remaining channels must each deliver about 456 kN at the 4 m/s² braking point. Ideal directed jet power is 6.03 GW, rising to 6.49 GW on the escort. Thermal input must be greater in a lossy system. No credit for the fleet's listed auxiliary electric ratings. Independent tank availability does not establish independent reactor operation or rapid restart. A common heat source could defeat the assumed redundancy.

At 20 MW electrical input, 65% conversion to directed exhaust power, 3,000 s specific impulse and 200 t instantaneous mass, an illustrative electric vehicle develops 884 N or 0.00442 m/s². Matching the same 4 m/s² would require about 18.1 GW electrical at that mass. A slow freight trajectory needs its own time, power-system mass and radiator study.

## Development gates

1. Compare an enlarged through vehicle with a transfer stage that stays clear of occupied ports. Close volume, separation and rescue geometry at full and depleted tank states.
2. Validate power, restart, heat rejection after shutdown, decay heat and single-fault independence across the full flight. Repeat finite capture with measured thrust limits.
3. Require time-integrated crew dose by route and worst occupied position while attached, detached and during rescue. Include reactor contributions, natural radiation, changing tank fill, and an unpowered refuge. No shielding effectiveness is credited to consumable hydrogen. No station shielding result qualifies a vehicle.
4. Re-run Tobias Qin's relief and return with transfer time, ground recovery, port restrictions and a real supply allocation. Retain dispatch hold.

## Basis and replay

[NASA thermal stage study](https://ntrs.nasa.gov/citations/20180006818) gives a 900 s concept. [NASA propulsion update](https://www.nasa.gov/wp-content/uploads/2015/03/nac_april_2019_mitchell_ntp.pdf) supplies the thrust and power context. [NASA thermal workshop](https://tfaws.nasa.gov/wp-content/uploads/TFAWS18-AT-12.pdf) gives liquid hydrogen density. These are reference inputs for fictional hardware.

Use the Phase 6D-4 environment and pins, CANONREC at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Grid columns are specific impulse, incremental tonnes, tank fraction, annual Earth and Orion tonnes, and passenger hydrogen volume in cubic metres. Offline sensitivity only.

    python tools/ORION__ANALYSIS__FISSION_TRANSPORT__v1.0__2026-12-12.py
    python tests/ORION__TEST__FISSION_TRANSPORT__v1.0__2026-12-12.py
