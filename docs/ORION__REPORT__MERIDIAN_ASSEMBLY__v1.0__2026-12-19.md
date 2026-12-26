# Orion 9V | Can the vessel leave the carriage sideways?

[9U baseline #318](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/318) at 9edea3940f14ff5add61288891b4a7a9a8ac3258 · [Orbit the rig](ORION__MODEL__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py) · [Fixtures](../catalog/ORION__RESULTS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py)

**Yes in the open-frame bench geometry. Hold integration with Meridian.** The vessel has an unobstructed lateral path through the selected end-frame arrangement when both rails are continuous. A conventional inboard post obstructs the shell after only 10 mm. The proposed open frame exceeds the previous moving envelope, and the midspan jam places the load directly on two unqualified joints.

## Inspect the model

Select End face and play Complete. The blue carrier retains the occupied vessel until the gold rails meet and the load proof is assumed. The upper restraints withdraw before the violet shoes move. The teal carrier secures the vessel before the rails retract. Select Midspan jam and Last step, hide the vessel and rotate to view both shoe positions. Select Closed frame to see the rejected red inboard posts. The Spoke and ring view shows the 9T parallel alignment schematically with the 9H swept annulus. The position slider changes the load case independently of bench playback. No movement is authorized by a positive screen.

## Mechanical section

Use two mirror-image open-sided carriers on the 9T guides, 5.106 m apart. Transfer along the transverse chord. The two end assemblies sit along the station axis. Outward apparent gravity acts toward the bottom in End face. Guide beams are outside the carriages. The stand-in shell uses the 9F 1.6 m radius. The assumed 3.8 m external length leaves just 0.2 m beyond the 3.6 m interior for both end closures together. End fittings must still be detailed.

| Feature | Proposed trial dimension | Consequence |
|---|---:|---|
| Rail centre planes | ±2.06 m axial | 0.20 m wide rails clear the end faces by 60 mm |
| Captive shoe outer face | ±2.22 m | 80 mm inside the 9G axial allowance |
| End access | 1.3 m square | 150 mm nominal vertical separation to the attachment lugs |
| Outboard posts | 1.74 m nearest face | 140 mm minimum clearance to the bare shell |
| Inboard rail lips | 1.65 m from each guide centre | Each extension must cover 0.903 m to the centre joint |
| Moving frame corner | 2.274 m radius | Exceeds 9T by 74 mm before motion tolerance |

Keep the carrier open toward its neighbour. Transfer shoe loads into external vessel bands with a verified load path past the door frame. Use two independent end drives, direct position comparison, passive arrest and mechanical retention. The viewer shows contact blocks and the external translation envelope. Band attachments, drive internals, rail nesting, mating keys, rollers, bearing fits and redundant brakes require design. A common support loss invalidates the path.

The radial bound comes from the outboard post corner at 1.90 m transverse and 1.25 m radial. The cylindrical exclusion is conservative. Its diameter still fits the single 9S angular slot by about 164 mm gross, but this does not validate the wider moving guide or the 9Q coupler. The existing ring sweeps to radius 15.2 m. With the revised moving radius, 18 of 201 stations still need ring control. The full-spoke drawing omits the small common axial guide ramp and individual ring vehicles. The 9U chord calculation supplies the ring screen.

## What the checks prove

Each end has a continuous track only after both extensions reach the centre. The model checks the 460 mm shoe footprint against the home rail or joined path, verifies source and receiver restraints cannot stay engaged away from their home positions, and samples 104 translation increments. Between increments the open-side clearance is a piecewise linear function minimized at the endpoints. Axial separation from the end tracks remains constant. This is an analytical clearance and sequencing check, not general contact simulation. Load proof, latch and brake confirmations are fixture inputs. No independent crew actors are involved.

| Interruption | Required condition |
|---|---|
| One rail unlocked or no load proof | Remain on the original carrier |
| Original latch stuck | Hold original and bridge together |
| Jam halfway | Engage both shoe arrests with the full bridge deployed |
| Receiver uncertain | Remain supported by the bridge |
| Retraction blocked | Hold on the receiver and inhibit departure |
| Common support lost | No reliable support credited |

For the equivalent simply supported span, the two carrier reactions are F(1−s) and Fs at stroke fraction s. At the rim, the midpoint requires about 1.44 kN per carrier per moving tonne, with 3.69 kN·m peak combined static bending. The slider shows the equivalent reactions even at the home positions. Do not divide these values equally between the two rails without a torsion and load-sharing analysis.

## Mechanical decision

A midway interruption is the worst place to rely on a simple butt joint. The two extensions meet exactly where the equivalent bending demand peaks. The animation stops there. It does not demonstrate a physical arrest or restart. Do not claim the previous 9U clock as measured performance.

Next compare a locked overlap sleeve with a continuous pull-through rail supported at both ends. Require a positive moment path, independent arrest at any stroke position, one-end drive seizure, power removal and controlled return to either carrier. Resolve excess corner radius and the fixed-ring obstruction before reserving a production envelope. Retain rim haul and the axial gallery fallback.

Run `python tools/ORION__ANALYSIS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py` and `python tests/ORION__TEST__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py` from repository root. No canon promotion, live dispatch or deployment.
