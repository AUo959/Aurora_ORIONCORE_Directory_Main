# Orion 6D-7 • Permanent habitation starts at the weak points

**Hold long-stay approval.** Prioritize a two-layer passive barrel with independently replaceable outer sectors and a stocked spare. Require equivalent protection through the access route. Keep the magnetic system as a separately tested addition. No geometry result below grants dose credit or permission to live aboard Orion.

[CanonRec physical space](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/physical_space/DATA__OrionStationPhysicalSpace__v1.0__2026-02-15.md) establishes the rotating habitat and nonrotating core but leaves critical dimensions open. Use one archive cylinder with 3 m inner radius and 8 m clear length. The three occupied positions are fixtures. No station compartment or new equipment is registered.

## What physically fitting the liner changes

For an outward closed cylindrical shell of depth d use the volume difference π[(r+d)²(L+2d) − r²L]. Take a hypothetical uniform material density of 1 t/m³. The archive's nominal surface estimate misses end and edge volume under this interpretation. Real modules could share boundaries or instead lose usable volume. Use the revised mass in the original production, freight, assembly and qualification schedule without converting it to a radiation response.

| Design | Archive t | Revised t | Reference review month | Freight interruption and rework |
|---|---:|---:|---:|---:|
| Fixed | 47.47 | 50.03 | 61 | 64 |
| Keel | 118.67 | 135.17 | 78 | 86 |
| Breakwater | 82.47 | 85.03 | 79 | 88 |
| Hybrid | 111.64 | 120.08 | 84 | 93 |

This changes [6D-6](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/225)'s schedule interpretation. A delayed Keel would miss the month-84 target. At the hybrid's revised mass, a passive-only Keel with its original support allowance gives 44.43 cm and reaches review at month 76. Its protective performance is unknown. These are separate alternatives using a fusion yard and local fission. No whole-ring mass scaling.

## Which positions lose coverage?

Cast 65,536 approximately equal-solid-angle rays per point through the 50 cm Keel. Each table cell is the percentage of directions with zero liner / less than the original 50 g/cm² normal column. No angular flux weighting. All intact positions returned 0 / 0. Coordinates are metres relative to the center along the cylinder's z axis. A zero result refers only to this layer.

| Position | Open 1.2 m end hatch | Missing 30° barrel sector | Outer half of sector missing |
|---|---:|---:|---:|
| Sleep (0,0,0) | 0.44 / 0.55 | 6.27 / 6.52 | 0 / 6.33 |
| Work (2.5,0,0) | 0.23 / 0.39 | 24.56 / 29.77 | 0 / 22.67 |
| Passage (0,0,3.5) | 7.13 / 13.63 | 4.36 / 4.50 | 0 / 4.24 |

The split keeps 25 g/cm² along the outward normal during the illustrated replacement. The remaining layer cannot be credited with the intact response. A straight penetration remains a separate problem. Compare an offset passage and two overlapping closures with actual hinge, seal, utility and sight-line geometry. Check that a closure never removes the last refuge route. Loss of a direction's material is not a percentage change in dose.

A full sector weighs 6.81 t. Its outer half weighs 3.53 t. With a six-month freight halt an unstocked replacement first reaches review after eight months, compared with one month for an on-site spare. Monthly stages consume only previous stock. Neither result includes repair certification, worker exposure, spin balance or installation access. Charge the spare separately and test its mount with the rotating structure.

## Detached Wayfarer

[Phase 6D-4](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/223) budgets 4 t per passenger refuge over 40 m². Place this mass as a central barrel band on one 1.8 m radius, 11 m cabin. At cabin center 29.92% of directions miss the band. At 4.5 m along the axis 93.01% miss it. This arrangement is deliberately explicit so a competing arrangement can be tested. Never borrow host hull, engine shielding or fuel after detachment.

- At the same 4 t, a closed 10 cm shell around a 2 m long retreat fits only 1.12 m³ of gross internal space per emergency occupant at 15 people. No seven-day accommodation claim follows.
- Full 10 cm coverage costs 15.05 t per cabin, adding 33.16 t for three cabins before tank feedback. With the escort unchanged, [the fission case](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/224) rises from 2,304 to 2,525 t of annual paired propellant. No packaging or restart credit.
- One lost module still leaves 30 nominal places. Two losses leave 15. Reachability, geometry and detached qualification are separate gates. No branch issues an operational release.

## Continuous residence and return

A separate replay keeps the original archive dose inputs unchanged. It does **not** apply those credits to the new shell or a damaged panel. Values below are synthetic mSv for comparison, with 360-day service years. The model records one initial and one final travel leg plus 39 days away starting on day index 180 and every 720 days thereafter. Allocate half the reference trip allowance to each leg. Remove station exposure on absent days. Sweep all 24 monthly outage phases. Leave is optional and hypothetical. No family or clinical records enter this calculation.

| Architecture | Peak rolling 730 days, six-year stay with leave | Same if field never qualifies | Six-year total with leave | Twenty-year total with leave |
|---|---:|---:|---:|---:|
| Fixed | 475.21 | 475.21 | 1,394.56 | 4,592.55 |
| Keel | 346.68 | 346.68 | 1,014.57 | 3,325.89 |
| Breakwater | 344.80 | 475.21 | 1,003.33 | 3,288.45 |
| Hybrid | 324.20 | 400.58 | 944.77 | 3,093.24 |

The field-loss sensitivity removes the synthetic magnetic benefit and retains the passive term. It does not simulate magnet quench physics. A rolling result below the archive's illustrative 360 mSv comparison can coexist with continued cumulative exposure. Do not turn that comparison into a renewable residence entitlement. A six- or twenty-year run does not prove indefinite habitation. No time-dependent aging, Earth background or cumulative risk model is supplied.

## Evidence needed before release

The next physical test needs a revisioned thickness and composition map for the real habitat, hatch, work and sleep zones, and separated cabin. Radiation specialists should supply orbit-specific spectra and validate charged-particle and secondary transport against reference cases. See [NASA's OLTARIS workflow](https://ntrs.nasa.gov/citations/20200009615). No HZETRN, medical dose conversion, secondary-neutron calculation or experimental validation was performed here. Engineering should compare water, polymer and local composite samples under equal geometry and mass, and measure refrigeration loss, stray fields, observatory interference and common failures. Operations needs timed access and rescue trials and a protected return after cancellation. The Pilot retains layout and residence decisions.

## Reproduction

Use the exact [6D-6 inputs](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/225), including ORION_SHIELD_ARCHIVE pointing to the original archive, CANONREC at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Three integration tests skip without the archive. From ORIONCORE run

    python tools/ORION__ANALYSIS__HABITATION_SHIELDING__v1.0__2026-12-12.py
    python tests/ORION__TEST__HABITATION_SHIELDING__v1.0__2026-12-12.py

Double the direction count to 131,072 in the test. Both reported percentages agree within 0.02 percentage points on the station grid. Check the axial opening against its analytic solid angle. Outputs are read-only fixtures. No canon, personnel, observer or deployment changes.
