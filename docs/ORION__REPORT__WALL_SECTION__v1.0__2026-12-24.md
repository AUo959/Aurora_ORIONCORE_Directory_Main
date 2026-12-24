# Orion 10L | A serviceable observatory wall

L1 engineering proposal • 24 December 2026 • [Interactive section](ORION__MODEL__WALL_SECTION__v1.0__2026-12-24.html) • [Results](../catalog/ORION__RESULTS__WALL_SECTION__v1.0__2026-12-24.json)

**Keep the calibrated exit surface in place during rear service. Mask its field before pulling either paired source assembly.** A passive face preserves alignment but cannot replace light. Treat an exchange during a voyage as a change in available observations. If a required view crosses the mask, pause that use. Never synthesize missing research evidence.

## Where this fits

The [10K parent](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/401) at 63844632e2cd236a727ec89c438a8f4b15837a11 supplies the review baseline. The [10G section](ORION__REPORT__OBSERVATORY_SERVICE__v1.0__2026-12-23.md) retains the 60 m optical radius, elevated command deck and separate walking disk. The bay is local to the wall. Its dimensions do not establish an occupied annulus or a floor load path. The common clock must include the floor because a single bridge view can use both surfaces. The whole chamber remains the instrument.

## What the technician finds

Positive depth runs outward from the chamber. Split the [10H package](ORION__REPORT__CASSETTE_BAY__v1.0__2026-12-23.md) at 20 mm. Only the front remains on three surveyed frame references. Rear equipment comes away in one captive assembly. All dimensions are trial allocations.

| Depth | Proposed hardware | Critical interface |
|---|---|---|
| 0–20 mm | Curved protection, pupil relay and final directional exits | Fixed optical datum, 24 mm joint, rounded 14 mm edge reach and separate 6 mm radius junction emitter |
| 20–60 mm | Two independently driven RGB source banks, beam steering and relay inputs | Couple into matched directional channels. Each bank must be able to supply calibrated full output alone |
| 60–140 mm | Two driver boards, timestamped local buffers, clock comparison and separate dark cutoffs | Receive approved scene samples, apply local angular calibration, reject stale frame IDs |
| 140–180 mm | Carrier, cold plate, leak pickup, rear latches | Retracting power and data blocks, supply and return shutoffs, captive pull points |
| 180–300 mm | Fixed utility supports outside the withdrawal path | Route headers behind ribs. No assumption that a 16 mm rib contains valves |
| 300–2,000 mm | Handling track, receiving cradle, reserved passage and independent pressure structure at the far limit | Pressure boundary stays closed. No cassette carries cabin pressure |

The fixed edge optics depend on their associated source banks. The junction emitter requires its own cutoff and service path. A failed front optic needs a separate shutdown and replacement method. Its chamber-side protection, coupling repeatability, lateral support, focus and scattering are unresolved. The two banks share an exit and cold plate. They cover an individual driver failure only if the survivor has power, cooling, correct samples and optical headroom.

## Geometry that changes the design

Replaying [10J](ORION__REPORT__OPTICAL_JUNCTION__v1.0__2026-12-24.md) gives 52,920 paths for one landmark. For a straight air gap of depth d the transverse offset is d × tan(angle). At 8 mm it reaches 13.06 mm. At 10 mm every sample exceeds 14 mm. At 20 mm the maximum is 32.65 mm. If only 14 mm of lateral travel is available, the corresponding maximum straight gap is 8.57 mm. The seam reach is a comparison length, not a measured aperture stop. This is neither a clipping count nor a lens prescription. Test a guided transfer through the face with final steering near the exit, against a thinner air gap. Measure off-axis transmission, focus and crosstalk.

A passive face with both banks withdrawn leaves 15,435 missing paths even with the independent centre. A hypothetical independent 750 mm output restores this sample but ends 238 mm short of the far face edge along each positive axis. No such backup is credited. [10I](ORION__REPORT__OPTICAL_SEAMS__v1.0__2026-12-23.md) also requires a spatial scan. Map the union of affected paths for all viewers and scan beyond the single landmark.

## Fit and transfer

Use 1 m pitch, 984 mm opening and 976 mm carrier. With 60 K growth, 1 mm offset and 0.05° yaw, the narrow side retains 1.90 mm. At 0.2° it retains 0.624 mm. A 1 mm protrusion per side changes that to −0.376 mm. Specify recessed fittings for the prototype and verify retraction before motion. Width uses 10H's in-plane square rotation. Yaw and fitting controls change the clearance readout, not the drawing scale.

The 160 mm rear package starts at 20 mm. Conservatively retain the original 180 mm swept envelope for the calculation. Withdraw 460 mm, then translate 1,100 mm within the 3.4 m bay. With 100 mm handling allowance the aisle has about 410 mm beyond its reserved 850 mm. The inherited simple beam estimate gives 0.015 mm flex at 100 N and 0.068 mm bow at 1 K gradient. Neither demonstrates optical registration or restraint under actual loads. Measure mount drift, hoses, connector travel, rescue access and rail stiffness before accepting the bay.

## Electrical, thermal and timing budgets

Run A and B from separately isolatable candidate feeders with independent protective disconnects. Keep the junction separately switchable. A 48 V bench supply at 300 W carries 6.25 A before losses, or 3.125 A each at equal sharing. Size each path for the full trial load plus measured transients. This voltage is a fixture assumption. At 600 W a single path carries 12.5 A.

Use paired isolation valves around each branch, dry disconnects and a contained drain. At 300 W heat, 4,000 J/kg/K and 5 K rise, flow is 0.015 kg/s. Half flow doubles the rise. Zero flow has no steady solution. Stop both banks on loss of shared cooling. Pump head, thermal inertia and leak migration need measurement. The 100–600 W loads stress one bay and cannot be assigned continuously across the shell.

With [10K](ORION__REPORT__OPTICAL_RECOVERY__v1.0__2026-12-24.md) assumptions, 16 W/m² total including a hypothetical 1 W/m² overhead leaves about 17.7 kW under the proposed 18 MW allocation. Duplicated synthesis, cooling pumps and real driver losses remain unpriced. At 90°/s, 150 microseconds skew gives 0.81 arcminute and 200 gives 1.08. Compare optical output at the panel, edge, centre and floor against a common timestamp. A shared bad timestamp can fool both boards. Use an independent timing witness. The prior 3 ms shared-load case still loses 13.5% of a worst eye-frame. No invisible transition is assumed.

## Fault and service decisions

| Condition | Proposed response |
|---|---|
| One bank silent | Verify surviving bank against output, timing and thermal limits before relying on it. Mask on uncertainty |
| Stuck bright | Independent optical pickup requests a hardware power cut upstream of both drivers and relevant relay. Verify darkness independently. If uncontrolled, suspend affected chamber use and access until contained |
| Common clock or bad shared scene data | Invalidate the affected time interval and hold dependent views. Redundant copies may agree on the same error |
| Shared coolant leak or common feeder loss | Isolate the affected branch, expand the exclusion to connected equipment and hold extraction until containment is established |
| Adjacent outages or lost centre | Recompute combined mask including seam dependencies. Preserve physical route cues and suspend any use whose boundary cannot be verified |
| Jam or missing capture confirmation | Stop travel, maintain restraint and recover with the carriage. Never pull on the fixed face |

The optical pickup samples equipment output only. No observer tracking. No safe exposure limit or hardware cutoff time has been demonstrated.

1. Engineering scopes the work and verifies the exclusion. Science decides whether the remaining calibrated views are sufficient. Shepard controls routine roster release. Preserve both access routes and independent route lighting. Unknown boundaries stop concurrent observation.
2. Record a calibration baseline, mask the affected field, capture the carriage, isolate both banks and fluid branches, verify darkness, residual energy, drainage, connector retraction and actual fit. Keep powered neighbors outside the work envelope.
3. Pull, traverse, latch in the cradle and exchange. Reverse with restraints engaged. A jam leaves the region masked.
4. After seating and controlled reconnection require mechanical registration, coolant integrity, power/data timing, thermal stability and binocular optical agreement. Include fixed exits, seam and centre. Only then present the sector for human release review.

The [10E equipment review](ORION__REPORT__ROBOTIC_WORKFORCE__v1.0__2026-12-22.md) supports considering Gamma for authorized exterior inspection of accessible mounts, strain or thermal anomalies. Confirm an available unit, compatible attachment, task scope, Oppy coordination, Janus proximity review and human recall. A 0.90 × 0.60 × 0.40 m body and 1.2 m reach establish neither handling capacity nor internal permission. No transit through the pressure boundary, internal flight, cassette lift or roster savings assumed. A captive carriage handles the proposed load.

## Reproduce and challenge

Run python tools/ORION__ANALYSIS__WALL_SECTION__v1.0__2026-12-24.py followed by python tests/ORION__TEST__WALL_SECTION__v1.0__2026-12-24.py. The decision predicates screen separate stages. A possible pull assumes Engineering release and says nothing about concurrent science. Return review uses post-seat capture, verified boundary and five checks. These are synthetic cases, never operating interlocks.

**10M recommendation.** Compare a fixed guided face and a removable face on a four-corner fixture. Measure alignment after repeated hot exchanges, attainable directions, per-eye output and common-mode cutoff under load. Reject either arrangement if the fixed hardware traps a carrier or a failed driver cannot be independently darkened. Record actual wattage before budgeting a complete shell.
