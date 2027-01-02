# Orion 10U | Dynamic optical allocation

L1 proposal · 2 January 2027 · [Frame viewer](ORION__MODEL__DYNAMIC_ALLOCATION__v1.0__2027-01-02.html) · [Results](../catalog/ORION__RESULTS__DYNAMIC_ALLOCATION__v1.0__2027-01-02.json)

**Prepare known coverage before a voyage. When widening during a session, protect current views first.** This patch can expand without tracking people, but the timing matters. No hardware, canon, live simulation or operating authorization follows.

## Method

The offline dependency is [10T #482](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/482) at 2a0109b63722068c52a7011518b43ac13811155f. Use the inherited 10S crossing, two synthetic walkers on extended paths, two eyes each and 720 exits per eye. Compare 262,080 samples over 91 instants. Preserve 45,360 slots and the trial 626-write cap after preload.

- Begin with a fixed 1.6 m or 2 m strip. The dynamic policies start narrow. Frame 30 requests wider service, independently of observer coordinates. One sensitivity run waits until frame 55. Slot changes occur incrementally. Coverage opens in two discrete stages, 1.8 then 2 m, after all 4,320 writes per stage. Vertical reach remains ±40 mm. This is scheduled growth, not guaranteed continuous coverage in every direction.
- Plan once at preload. Preserve the anchors. From alternating interior slots on each side of each exit and height row, choose two with the smallest RGB second difference plus a 512 penalty for depth edges. Redirect them to ±900 and ±1,000 mm in row order. This anticipates a requested region without predicting the scene. Newly allocated directions receive current RGB and layer values. A retarget counts as one combined write. A slot updated twice incurs both writes.
- Pay attention to changed depth, maximum RGB difference and pending age using 10T priorities. Current-first spends remaining capacity on growth. Reserve keeps 120 writes unavailable to growth but permits current updates to use them. Expansion-first withholds up to 300 from current updates while expanding and can use all leftovers. During a 200-write frame this can starve current updates.
- In disrupted runs the disks advance nine extra motion ticks at frame 42, then continue. Simultaneously cap writes at 200 for frames 42–55. This joint stress test cannot separate the causes. The controller receives current scene data without advance warning.
- Withhold samples outside the strip or using pending slots. The reference checks visible layers independently. A reveal begins at an in-range change to a farther layer. Stop timing at a match, departure, next layer change or trial end. Only a match resolves the reveal. Report mean absolute RGB error on displayed samples only. A fresh nearest slot can still be wrong.

## Disrupted crossing

| Strategy | Full width frame | Missing | Wrong shown | RGB error | Unresolved reveals | Longest resolved delay |
|---|---:|---:|---:|---:|---:|---:|
| Wide at preload | 0 | 1,522 | 2,275 | 7.42 | 15 | 19 frames |
| Expansion first | 59 | 4,617 | 2,025 | 7.16 | 47 | 23 frames |
| Current first | 69 | 1,565 | 2,180 | 7.11 | 18 | 12 frames |
| Reserve 120 | 78 | 1,577 | 2,128 | 6.91 | 17 | 15 frames |
| Current first, late | 82 | 10,230 | 2,006 | 6.70 | 17 | 15 frames |

The first four rows each encounter 724 reveals. Late growth misses 8,640 samples outside coverage and encounters only 696 reveals. Its lower colour error excludes unavailable views. Keeping the narrow field throughout loses 57,600 samples to coverage alone. No outcome was selected using the walkers' positions.

Expansion first clears its backlog permanently at frame 67. Current first and reserve clear by 59, four ticks after the last reduced-cap frame. Current first cuts unavailable samples by 66.1% versus expansion first. Reserve has the fewest missing plus wrong samples among the four comparable rows (3,705) but offers less time before the outermost views are needed. The wide preload uses only 21,413 writes after startup versus 30,096 for current first. No strategy eliminates errors.

In ordinary motion all three dynamic strategies cover both walkers without missing samples. Current first finishes at 51 and reserve at 59. Reserve shows 2,284 wrong surfaces versus 2,417 for wide preload. Expansion first and current first coincide because ordinary demand leaves sufficient capacity. No late-start guarantee is implied.

## Integration and energy

The existing 10P load function prices initial fill plus actual writes at 10 pJ per near update. Disrupted current first gives 17.99225 MW and +0.220 MW cold margin. The 18 MW allocation leaves about 7.75 kW before unpriced overhead. The reserve case gives 17.99225 MW rounded to five decimals. These are average sensitivities. Nominal electrical compliance follows from the imposed write cap. Direction changes, masking, planning, memory and full reference shading are not independently metered. The code evaluates every stored direction each tick and again on retarget frames. No compute or cooling qualification is established.

For physical integration, separate the load-bearing deck, near and bridge channels, timestamped shared scene, local directional tables and independent route cues. The patch tests only local table changes. No simultaneous full-floor and bridge reconstruction was executed. Keep research validity separate from display availability. A stale or unsupported direction cannot establish an L2 observation.

The log columns are cap, current writes, retargets, supported half-width in mm, pending slots, outside samples, all missing samples and wrong displayed surfaces. Run python tools/ORION__ANALYSIS__DYNAMIC_ALLOCATION__v1.0__2027-01-02.py and python tests/ORION__TEST__DYNAMIC_ALLOCATION__v1.0__2027-01-02.py from this draft checkout.

## 10V recommendation

Consolidate the observatory design into one traceable section and resource ledger. Then test a near and bridge channel sharing that section with an unannounced coverage request. Vary motion and power restrictions independently. Require explicit unavailable states and measure first correct recovery against a common timestamp.
