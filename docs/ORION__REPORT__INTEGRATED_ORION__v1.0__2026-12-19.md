# Orion 9X | Station integration, revision 3.2

[9W baseline #320](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/320) at 0ef9fd6d48c7f27f83c33371a3c352f261387be2 · L1-9W handoff · [Interactive station](ORION__MODEL__STATION_3D__v3.2__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__INTEGRATED_ORION__v1.0__2026-12-19.py) · [Ledger](../catalog/ORION__RESULTS__INTEGRATED_ORION__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__INTEGRATED_ORION__v1.0__2026-12-19.py)

**Keep the 12 m residential rim with opposing 14 m terminal sections as the working layout.** It preserves the private cabin program without widening every sector for machinery needed in only two places. The 120 m immersive Observatory remains the forward focus. No pressure, structural, transport or occupancy approval follows.

## Review walk

1. Open Overview, then District. The approximately 485 m axial assembly runs from the aft thermal banks through the plant, industrial spine and docking district to the wheel and forward sphere. The rotating element is the habitat. The immersive chamber, dais, walking floor and fixed command spaces do not rotate.
2. In Wheel and Homes inspect the 112 door identifiers, facing 4.5 m rows, 2 m passages and alternating service sectors. Terminal shows one of two 14.8 m arrival bays, offset paired carriage pockets, two vestibules, private hygiene, environmental machinery, water cells and a shelter. The close-ups reset rotational phase. Use Wheel to see the opposite terminal.
3. In Crossing move the car slider to the hub. The amber and blue guide reservations share the bearing with two proposed utility faces. The four car boxes are synchronized position probes, not actual dispatches. The 9W insert is a clearance reservation only. Its parked frame has 41 mm nominal margin. Deployment at the lip exceeds the earlier cylinder by about 85 mm. Eighteen of 201 positions require ring control even before that deployment. No independent rescue path is credited.
4. In Access inspect the two trunk levels and candidate protected drops. Decks shows station command, Medical, Engineering and the Core threshold. Core isolates compute hardware. The Bridge preset shows the elevated Observatory command deck. Docks retains the MCP work cell and five vessel envelopes. Docking positions remain illustrative. Administration and two fixed environmental plant rooms lack verified footprints.
5. Junction compares the rejected straight rail with the 30° offset. Approach shows the unresolved exterior landing, shell and entry. Arena opens the chamber. Floor and Bridge inspect the two occupied levels. The optical reference is a research fixture. There is no central display.

## Correction to the lower entrance record

The [9L report](ORION__REPORT__STATION_INTEGRATION__v1.0__2026-12-18.md) correctly calculated the floor-edge distance but overlooked the lower entry boxes inherited from [7Z](ORION__MODEL__STATION_3D__v3.0__2026-12-15.html). At y = −52 m the aft shell is at x = 60.067 m. The disk starts at x = 68 m. The existing 3 m wide, 0.3 m thick slab runs to x = 69 m, covering the 7.93 m interval and overlapping the disk by 1 m. Both ends have the same proposed detail. Retain one walkway per end. Resolve the overlap joint, exterior 6 m radial connection, pressure collar, support and gravity transition. The lower route still receives no evacuation credit.

## Coupled screens

| Question | Result | Limit |
|---|---|---|
| Does the wider terminal reach the sphere or hangar? | 23 m and 21.8 m axial separation respectively | Gross bounding planes only. Neither checks the full flight corridor. |
| Does the offset avoid the lower stay? | At least 3.24 m to stay axes after carriage allowance | No thickness, deflection or hardware credit. |
| How much radiator remains? | 2,037.43 m² after two 14.8 m interruptions | Subtract 153.92 m² from the 9Q effective band. Actual masks and views are unknown. |
| Can one transfer close? | Closing 0 leaves all 112 cabins linked to 4. Closing 0 and 2 disconnects sector 1. Closing both transfers leaves zero linked. | Topology only. No walking or queue times. |
| Can the central service lane close? | Engineering and Core threshold lose modeled access. | The violet alternative drops remain conditional. |
| Can W4 cover W0? | At 60 on the wheel it has no spare places. At 72 the 30-day oxygen shortfall is 295.2 kg. | Both cases total 102 occupants. Installed plant performance remains unknown. |

### Cooling after the terminal cutouts

Use [9Q](ORION__REPORT__ROTATING_UTILITIES__v1.0__2026-12-19.md) at 500 kW, 96% transfer, 300 K, 60 wheel occupants. Preserve the original effective 5.2 m strip. Take no credit for additional rim width. Treat both openings as lost area on top of the original generic allowance. If that allowance already covered them, this sensitivity overstates the loss.

| Absorbed heat | Panels intact | Half area |
|---|---:|---:|
|80 W/m²|+161.6 kW|−178.0 kW|
|180 W/m²|−42.1 kW|−279.9 kW|

The break-even absorbed flux is approximately 159.3 W/m². The 9Q reference bus has just 43.6 kW remaining. A heat deficit cannot be exchanged directly for electrical headroom. The 7Z optical and radiator controls retain their earlier budget independently. There is no new mass estimate, thermal lift allowance or orbit-resolved illumination model.

## Design register and next decision

Carry the paired guides, two terminal bulges, 112 private rooms, four shelter reservations, two wheel processing rooms, opposed utility faces and protected open chamber into the next drawing. The 9R partial room volume is about 17,998 m³ outside the sphere. It excludes later pockets and unplaced rooms. The viewer keeps the earlier mass proxy explicitly separate. Box and line representations indicate reservations. The older 9S and 9V detailed mechanical viewers govern local shapes.

Prioritize a full-turn view and shadow study of the habitat, Observatory, shuttle envelopes and solar wings. Check minimum panel visibility, rejected heat from neighbouring surfaces and required coolant lift before allocating more housing width or removing occupied space. Preserve separate access and recovery holds.

Run `python tools/ORION__ANALYSIS__INTEGRATED_ORION__v1.0__2026-12-19.py` and `python tests/ORION__TEST__INTEGRATED_ORION__v1.0__2026-12-19.py`. Offline engineering fixtures only. No new crew decisions, L2 modification, deployment or canon promotion.
