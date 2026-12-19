# Orion 9T | Meridian spokes and rescue

[9S baseline #316](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/316) at 08737fff6dce412bfd3f1b5f887615b7a9f70632 · [Move the stopped car](ORION__MODEL__SPOKE_RESCUE__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__SPOKE_RESCUE__v1.0__2026-12-19.py) · [Results](../catalog/ORION__RESULTS__SPOKE_RESCUE__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__SPOKE_RESCUE__v1.0__2026-12-19.py)

**Carry two parallel guides into the next section. Hold rescue approval.** The passenger and retrieval carriages clear one another at every relative position in the straight guide trial. A stopped passenger car still needs a compatible sealed transfer and the inner end still needs an isolated approach past the ring.

## Comparison

Use the two [9S landing](ORION__REPORT__SECTOR_ZERO__v1.0__2026-12-19.md) centres at radius 65.87 m, with 5.2 m pitch measured on the 67.07 m floor. This gives a 5.106 m chord. Both centres start at axial x = −0.6 m. The 9G moving cylinders have 2.2 m radius and 4.6 m axial length. Each straight track interpolates to a point at radius 13 m. Parallel, diverging and service variants return to x = 0. Each must fit its own physical guide, restraint and emergency envelope.

| Arrangement | Hub transverse spacing | Maximum transverse reservation | Stops with sampled approach interference, of 201 |
|---|---:|---:|---:|
| Parallel | 5.106 m | 9.506 m | 0 |
| Diverging, increasing angular separation | 6.2 m | 10.6 m | 0 |
| Axial split to x = ±2.8 m | 0 m | 9.506 m | 147 |
| Parallel plus independent maintenance aisle | 5.106 m | 11.106 m | 0 |
| Fixed-angle radial control | 1.008 m | 9.506 m | 166 |

These counts describe equally spaced positions, not failure probabilities. For each stop the rescue vehicle advances from the rim to the corresponding station. The passenger stays fixed. The axial split needs 10.2 m axial space at the hub and overlaps at intermediate stops even though its final approach to a hub-end casualty clears. This excludes the linear transition only. The radial control reproduces the 56.77 m convergence threshold.

For independently moving cylinders parallel to the station axis, either axial or transverse separation suffices. Take the larger of axial centre difference minus 4.6 m and transverse distance minus 4.4 m. A positive value is a separating margin. Evaluate all 40,401 relative pairs per layout. Subtract half a sample interval of travel on each guide from the minimum to bound unsampled positions. The parallel and diverging bounds exceed 0.44 m. The exact parallel minimum is 0.706 m because the transverse offset is constant. This excludes deflection, supports, braking overrun, rescue tools and extended collars.

## Transfer geometry

The [9F capsule](ORION__REPORT__MERIDIAN_CAPSULE__v1.0__2026-12-17.md) proposes an axial opening. Side-by-side vehicles instead face a **1.906 m shell-to-shell gap** at the closest points of two 3.2 m diameter shells. The 0.706 m gap is between capture envelopes. A deployable collar must also traverse the capture equipment on both sides. The diverging case increases the shell gap to 3.0 m at the hub without improving the minimum clearance. Do not credit a pressure-rated side opening, clear litter turn or actuator stroke.

Reserve a clear docking face in each guide. Isolate propulsion, prove independent arrest, verify capture and pressure integrity, then apply the existing opposite-door gate. On missing confirmation keep the vehicle sealed and retain the unresolved state. Test axial end retrieval as a competing solution before changing the pressure shell. Preserve 9E rim haul where the original guide remains intact.

The [9H ring](ORION__REPORT__ANNULAR_TRANSFER__v1.0__2026-12-17.md) sweeps to 15.2 m. A rescue centre at or below 17.4 m can conflict with another moving cradle in the same plane. The viewer marks that band schematically. Assume neither a clear slot nor structural clearance through the annular rail. The parallel endpoints are about ±11.32° from the spoke midline, requiring distinct receiving positions. No simultaneous passenger and rescue capture is established. The two cases are separate from interference between the selected carriages.

## Spoke and terminal reservations

Propose two independently anchored guide beams with cross-bracing outside the swept cylinders. Carry separately protected electrical feeders from the 9Q interfaces on opposite outer chords with isolated data routes, local brake power and independent position sensing. No routine liquid swivel. Reserve access to isolators from the service side. One common root fracture can still deny both guides. Evaluate load paths into separate rim and hub nodes, fatigue, bending and arrest loads before choosing structural sections.

At 2 rpm the rim-side carriage needs about 2.89 kN radial restraint per moving tonne at rest. A 0.5 m/s transverse-plane journey contributes about 0.209 kN per tonne of Coriolis force. Resolve directions along the actual tracks and include loads from both moving masses, braking and moment transfer. These are scale checks only.

The dedicated variant adds a 1.2 m aisle and two 0.2 m barriers outside the rescue lane. Even ideal recentering leaves about 1.85 m at each end of a 14.8 m floor bay before curvature. The 9S two-metre crossing target fails. Use an independently supported service route on another level or enlarge the terminal mouth. A fixed aisle does not supply a sealed transfer path by itself.

## Conditional recovery clock

The [9E timing fixture](ORION__REPORT__MERIDIAN_RESCUE__v1.0__2026-12-17.md) receives the new 53.08 m full parallel length with failed primary pull. Six synthetic occupants, clear ring, successful unbuilt side interface and 1,800 s comparison reserve are assumed. A rim handover takes 964 s. A retry takes 1,144 s. A 900 s team delay yields 1,864 s, exceeding the comparison by 64 s. An unverified seal or common structural closure leaves all six unresolved. No actual endurance, medical arrival or actor decisions are established.

## Next gate

Compare an axial recovery cradle with a side collar at the midpoint and in the final ring band. Require a real receiving pocket, load transfer, pressure boundary and litter path before selecting either. Include fixed ring hardware, both arriving carriages and the opposite spoke in the swept-volume check.

Run `python tools/ORION__ANALYSIS__SPOKE_RESCUE__v1.0__2026-12-19.py` and `python tests/ORION__TEST__SPOKE_RESCUE__v1.0__2026-12-19.py`. Review only. No deployment or change to canon.
