# 10H | Behind the optical shell

L1 design review • 23 December 2026 • parent [10G #397](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/397) at c49d8ba511b3ad49f481b1e1c970b70e5dff65a4 • [Offline cutaway](ORION__MODEL__CASSETTE_BAY__v1.0__2026-12-23.html) • [Results](../catalog/ORION__RESULTS__CASSETTE_BAY__v1.0__2026-12-23.json)

**Test a 984 mm opening with a 976 mm exchange unit on a one-metre pitch. Hold optical acceptance.** The wider opening improves extraction but requires a thinner frame. Neither opening resolves the inactive seams. Keep the chamber at its proposed 60 m optical radius. No new canon or live action.

## A local section

The [7Y instrument](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) and [10G service study](ORION__REPORT__OBSERVATORY_SERVICE__v1.0__2026-12-23.md) supply the radius, six sightlines and service window assumptions. All dimensions below are trial values. The cutaway shows a 3 × 3 tangent patch. Local z increases toward the technician. It exaggerates no curvature. The housing is simplified, with the curved optical face sampled separately. The exploded view is illustrative. Temperature and angle change the clearance readout only.

- From the chamber outward, reserve 20 mm for optical protection and exit elements, 40 mm for light generation and steering, 80 mm for drive electronics, data and clock distribution, and 40 mm for a cold plate and carrier. This is a packaging allocation. No adequate emitter, focusing technology or fabrication tolerance is established.
- Shape the front to the common sphere. The central corner is about 3.97 mm behind the tangent plane toward the centre. Use fixed shared frame edges with retractable rear clamps and three surveyed mounting points. Avoid interlocking optical lips that would force neighbor removal. Local squares do not define the global tessellation.
- The 24 mm pitch gap leaves 4.74% of projected area outside the square faces. That area is not a prediction of lost image fidelity. Test a separate edge optic for continuity, stray light and removability. Increasing the opening from 980 to 984 mm reduces the common rib from 20 to 16 mm with no additional optical gap. Revalidate stiffness and utility routing.
- Feed each carrier from isolated power, optical data, timing and valved coolant branches on fixed ribs. Retract the service connectors before pulling. At a test heat load of 300 W, 4,000 J/kg/K heat capacity and 5 K rise, flow is 0.015 kg/s. At 100–600 W it spans 0.005–0.030 kg/s. No pump, connector, leak containment or redundancy sizing is implied.

## Access and removal

Hold a local pressure boundary at z=2 m for this clearance trial only. It stays closed. Keep the surrounding pressure structure mechanically separate. The 3.4 m wide bay reserves the first 0.30 m for structure and utilities. Withdraw 460 mm directly, then translate 1.10 m to a receiving cradle. A 100 mm handling allowance leaves about 1.26 m behind the assembly, 0.41 m beyond the trial 0.85 m aisle. A 1.5 m bay fails this screen. Allow captive restraints, a recovery drive, tool retention and a separate exit. Verify actual technician, suit, reach and rescue envelopes before occupancy. The model checks the bare carrier against planes. It excludes rail deflection during travel, attachments, connector sweep, human motion and surrounding stays.

Gamma's [10E envelope](ORION__REPORT__ROBOTIC_WORKFORCE__v1.0__2026-12-22.md) supports a separate exterior inspection study. The 450 mm port fails. An 800 mm opening clears the rigid end section on paper but cannot pass this cassette edge-on, which requires about 993 mm before fittings. No internal flight, lift rating, service authority or human labor offset is assumed.

## Exchange sequence for review

1. Map affected rays, freeze a calibration baseline and obtain an Engineering release and a Science decision about neighboring use.
2. Mask the affected observations. Secure the handling carriage, isolate energy and fluid branches, check for residual energy and leakage, retract interfaces and release clamps only after capture.
3. Confirm clearance at measured temperature and angle. Pull straight back until clear of utilities. On resistance, stop and keep the module restrained.
4. Translate to the cradle, secure the removed unit and transfer a pretested replacement onto the carriage. A jam leaves the affected area unavailable.
5. Reverse the path. Seat the datums, verify retention, reconnect and test each isolated branch before controlled startup.
6. Require five checks before review for release — mechanical registration, coolant integrity, power/data timing, thermal stability and binocular optical agreement including seams. Compare with the baseline under working load. Failed checks keep the sector masked. The Python predicates screen individual steps only. They are not an interlock controller.

## Sensitivity and evidence limits

At 23 μm/m/K assumed expansion, fixed opening, 1 mm centering error and 0.05° in-plane rotation, the tight side retains 0.350 mm after a 20 K rise. At 60 K it interferes by 0.100 mm. The 984 mm opening leaves 1.900 mm at 60 K. At 0.2° even the 20 K baseline fails in the 980 mm frame. These independent sweeps do not qualify the tolerance stack.

An illustrative simply supported one-metre beam with E=70 GPa and I=2×10⁻⁶ m⁴ deflects 0.015 mm under 100 N. A free 40 mm backing with a 1 K through-depth gradient bows about 0.068 mm. At 500 N and 5 K these become 0.074 and 0.342 mm. The assumed section is not derived from the narrow rib. Optical acceptance needs measured phase, focus, drift, brightness and alignment over moving eyes.

The square mask on walker B's source removes both B rays and preserves walker A and bridge samples. Neighboring work can continue only when Science verifies every required viewpoint and physical isolation. Leave missing evidence unavailable. Separate floor removal and moving groups remain untested.

With [10F](ORION__REPORT__MONTHLY_MAINTENANCE__v1.0__2026-12-22.md) windows and 10G's hypothetical 47 exchanges, 45, 60 and 90 minutes per exchange leave 7, 17 and 27 pending. Four exchanges per window still fall short. Five per window require at most 36 minutes each after overhead. The day-three scheduling conflict remains.

Next test an instrumented seam and carrier pair under heat, load and repeated reseating before replicating a bay. Reproduce with the 10G environment and Python.

    python tools/ORION__ANALYSIS__CASSETTE_BAY__v1.0__2026-12-23.py
    python tests/ORION__TEST__CASSETTE_BAY__v1.0__2026-12-23.py
