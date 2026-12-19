# Orion 9U | Recovering an occupied Meridian capsule

[9T baseline #317](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/317) at fc9820862fb942d64247742886a7744a097dda4a · [Interactive comparison](ORION__MODEL__MERIDIAN_RECOVERY__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__MERIDIAN_RECOVERY__v1.0__2026-12-19.py) · [Trials](../catalog/ORION__RESULTS__MERIDIAN_RECOVERY__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__MERIDIAN_RECOVERY__v1.0__2026-12-19.py)

**Advance the empty recovery carrier for an intact, arrested capsule on a jammed guide.** Preserve rim haul for an unobstructed guide. None of the three cross-guide mechanisms exists in the verified baseline. An empty carrier cannot evacuate a damaged hull. Preserve separate crew rescue planning for that case.

## Compare the interfaces

| Method | What moves | Required change | Principal unresolved condition |
|---|---|---|---|
| Side collar | People | Paired side openings through both capture frames, retractable sealed connection across 1.906 m between shells | Seats, structure and pressure boundary compete for the same space. |
| Axial cradle | People | Sealed transverse gallery beyond the end faces, two connections to proposed 1.3 m end hatches | Passage turns and litter clearance. A trial 1.3 m gallery plus 0.2 m structure reaches 3.8–4.4 m from the midplane on the more displaced side. |
| Empty saddle | Whole occupied vessel | Removable exterior restraints, two captive rails, receiver and independent services | Clear 5.106 m translation through both frames, proof of load transfer and a recoverable jam. |

The [9F cabin](ORION__REPORT__MERIDIAN_CAPSULE__v1.0__2026-12-17.md) provides the 3.2 m shell and axial opening proposal. [9J](ORION__REPORT__MODULAR_MERIDIAN__v1.0__2026-12-18.md) provides the precedent for changing carriers with passengers restrained. Neither establishes that the enclosing frame can open sideways. A continuous hoop or guide in the swept path defeats the proposal. Both people-transfer clocks use the same reference duration because no comparative boarding data exist.

## Proposed carrier

Send a remotely controlled empty saddle from the rotating rim on the [parallel rescue guide](ORION__REPORT__SPOKE_RESCUE__v1.0__2026-12-19.md). Carry a local drive, independent arrest, stored energy, position sensing and a mechanical hold on each travelling support. Keep emergency battery, air circulation, CO₂ removal, communications and thermal storage attached to the pressure vessel. Verify that disconnecting external services leaves them functional. No rescue crew ride in the empty saddle.

1. Prove both guide supports, hull integrity, relative arrest and swept clearance. Resolve ring interference first. Extend two captive transverse rails near the axial ends into dedicated guide-side load sockets independent of the failed drive.
2. Engage both vessel support bands. Preload the travelling shoes, prove both load paths and prove passive retention before opening the original frame. Preserve a continuous restraint against outward loading. A stuck original latch leaves both systems engaged.
3. Translate the complete vessel at a trial 0.05 m/s without rolling the cabin. Keep both shoes synchronized. At loss of travel, mechanically retain the load on the bridge. The design still needs independently operable recovery from this stopped state.
4. Prove the receiving restraints before unloading the bridge. Require positive clearance of both rails before returning outward. Leave the failed guide isolated. Confirm a compatible rim berth before counting handover.

The model records the required holder at each checkpoint. A hold is a requirement for real hardware, not evidence that it can sustain the load. An unconfirmed original release requires both restraints to remain commanded. Resolve actual latch state before motion. The seal check for a people-transfer tunnel does not apply to an unopened vessel. Its own integrity always applies.

## Loads and hub clearance

For a transverse bridge of span L at rotating coordinate y, take the outward component per tonne as 1,000 ω² y. A simply supported equivalent beam sees maximum point-load bending F L / 4 at midpoint. At the rim this gives 2.89 kN and 3.69 kN·m per tonne. These are combined static reference loads. Do not assume equal sharing between rails. Vessel mass, inertia, offset centre of mass, torsion, drive loads, Coriolis forces, asymmetric arrest, connector strength, local hull stress and fatigue remain unpriced.

The centre radius falls from √(y² + z²) to y during translation. Retaining the 2.2 m swept radius against the 15.2 m outer ring sweep requires y above 17.4 m, equivalent to about 17.59 m guide radius. The last 18 of 201 uniformly sampled positions need ring control. Positive timing interlocks cannot remove fixed rail hardware. Even outside the band, cross-bracing and locks need section checks. At the 13 m endpoint the midpoint still clears the ideal 10 m bearing by about 0.55 m. No credit for connectors or deflection.

## Two separate clocks

Reuse the [9E fixture](ORION__REPORT__MERIDIAN_RESCUE__v1.0__2026-12-17.md) through 9T for six passengers, failed primary pull, 300 s preparation, 0.5 m/s each way, 120 s capture and 90 s rim handover. Replace the 240 s passenger exchange by 60 s bridge deployment, 30 s load proof and release, 103 s translation, 60 s receiver proof and 60 s stowage. All proposed durations need verification.

| Full 53.08 m approach | Time to rim | Margin against 1,800 s |
|---|---:|---:|
| Either people-transfer fixture | 964 s | +836 s |
| Whole capsule | 1,037 s | +763 s |
| Whole capsule, additional 900 s delay | 1,937 s | −137 s |

Separately apply the elevated 9F inventory model to six aboard the sealed vessel or eight aboard a rescue cabin. Conservatively charge full occupancy for the entire event. The six-person model gives 4,285.7 s limited by heat. The eight-person comparison gives 3,529.4 s. These are hypothetical starting inventories. Prior consumption, damage, added motor heat, ventilation and actual reserve status are unknown. Neither clock establishes survivability.

## Next gate

Build a common section through vessel bands, opened carrier, rails, locks, receiver, guide supports and fixed ring. Establish whether the 9S rim can retract and store the bridge without blocking the bypass. Demonstrate an independently recoverable midspan stop under asymmetric load before selecting this as the rescue design. If that fails, retain the axial gallery for comparison.

Run `python tools/ORION__ANALYSIS__MERIDIAN_RECOVERY__v1.0__2026-12-19.py` and `python tests/ORION__TEST__MERIDIAN_RECOVERY__v1.0__2026-12-19.py`. All 603 method-position combinations assume positive proofs for timing. Separate trials withhold each required proof. No live dispatch, actor behavior, canon change or deployment.
