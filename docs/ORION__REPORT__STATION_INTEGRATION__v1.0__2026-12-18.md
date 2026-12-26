# Orion 9L | Station integration review

Open [the standalone model](../docs/ORION__MODEL__STATION_3D__v3.1__2026-12-18.html) locally. Start in Transit, orbit in Junction and toggle Original. Access separates the walking and service lanes. Switch off Decks for unobstructed paths. Wheel, Docks, Core, Bridge and Floor retain the 7Z detail views. Bridge here means the elevated Observatory dais. Station command remains in the trunk. The immersive volume stays open.

## Decision

Reject the straight lower approach as drawn. Carry the offset forward for structural review. Keep pedestrian access in service planning. Neither option earns passenger or emergency capacity.

The 9J straight includes (24, −13, 0), on the lower 7Z stay. Correcting the walking surface alone leaves that intersection intact. The proposed ring stop moves 30 degrees sideways. The approach holds that angle to x = 32 m and eases back to zero using 3t² − 2t³ over the remaining axial distance. The exterior end sits at (57.07, −57.20, 0). A six metre inward radial connection would meet the sphere at y = −52 m, about 29.93 m from the floor centre. The 22 m radius floor still needs approximately 7.93 m of approach across the gap. No through passage is drawn or credited.

| Check | 9J | Trial |
|---|---:|---:|
| Exterior centreline length | 80.91 m | 85.31 m |
| Closest sampled stay axis | <0.001 m | 6.50 m |
| Conservative clearance to stay axes | collision | ≥3.24 m |

Each of 801 vertices is projected onto all eight finite stay segments. Subtract half the longest chord and the 3.183 m vehicle bounding radius from the smallest distance. This bounds the displayed polyline only. Steel, fasteners, running tolerance, deflection, the latitude ring, skin interfaces, utilities, capture motion and curve dynamics need separate checks. The 2 m spoke representation grows to a trial 4.6 × 4.4 m envelope. The car symbols indicate location only. The rotating ring, fixed table and widened passages still need bearing, seal, load and swept-volume studies. Retain the earlier mass budget as a baseline only.

## Loss of the service lane

The 9K graph with service closed leaves Medical and station command reachable from Hub in 25 and 10 seconds. Engineering and the Core threshold are disconnected. The violet drops mark desired independent compartments. They currently overlap the failed lane in plan. Physical separation requires moving the landing or partitioning and widening the trunk. Only a hypothetical protected route earns a graph edge, with 1 m/s over the axial distance plus 3 m descent and 10 seconds allowance. Engineering takes 35.5 seconds and the controlled Core threshold takes 25.5 seconds under those assumptions. Neither opens the other. These estimates omit queues and door cycling. The refuge bypass is local. Gate markers lack pressure qualification. Preserve MCP reception and cargo separation. Administration has no dedicated verified footprint.

## Next review

Structures and transport should resolve the ring handoff and floor approach together. Facilities should section the two landings against the existing room footprints and verify independent isolation before emergency planners use them. Preserve the unmodified 7Z and 9J records. No canon promotion, deployment or actor run.

Rebuild with `python tools/ORION__ANALYSIS__STATION_INTEGRATION__v1.0__2026-12-18.py` and check with `python tests/ORION__TEST__STATION_INTEGRATION__v1.0__2026-12-18.py`. [Numerical results](../catalog/ORION__RESULTS__STATION_INTEGRATION__v1.0__2026-12-18.json) use the 9K dependency chain at e29c4d987869cd1bb2f8780e81f90ebe1107adec.
