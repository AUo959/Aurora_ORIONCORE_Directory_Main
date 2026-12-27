# Orion L1 | Light-field presence, engineering review 0.2

**Disposition — proceed to bench planning. Hold fabrication, purchase and installation.**
The first useful object is a small, seated-scale character with convincing lateral perspective.
An invitation from beside the coffee table is a better first test than a standing figure across a room.
Keep the LF-1 human-scale alcove as a separate research objective. No hardware, location, avatar,
permission, staffing assignment or budget is added to station facts here.

## What Orion can contribute

Evidence frozen at [CanonRec 8e850e0](https://github.com/AUo959/CanonRec/tree/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station).
The two references below guide design. The operational library's Systems Bible v1.1 is a staging
scaffold. Resolve discrepancies with the Pilot before treating reference values as installed facts.

| Reference | Use | Unresolved |
|---|---|---|
| [Technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md), manufacturing, ARCHY, power and thermal sections | Request ARCHY structural and thermal analysis via Archimedes. Print a carbon-titanium carrier and alignment jig after material qualification. Use clean room for control-board assembly where supported. | Printer envelope in each axis, tolerances, electrical isolation, component stocks, thermal interfaces and access to ARCHY need confirmation. No assumption of wafer, lens or GPU production. |
| [Life infrastructure](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md), recreation and supply chain | Candidate Deck 4 Observation Lounge. Survey an opaque interior partition facing two seats. Logistics Alpha and Pioneer are candidate delivery routes for technology upgrades. | Confirm route, inventory, lead time, allowable cargo, doorway clearances, maintenance access and glare. No allocation reserved. |
| [Powered Watch](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/POWERED_WATCH_AND_GROUND_SEGMENT.md) | Treat rendering as interruptible habitation work. | No entitlement to Orion Core, science instruments or a live station control interface. |

The [Bridge description](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/simulation/ORION_STATION_ARCHITECTURE.md)
does not identify reusable optical parts or a grant. Leave Bridge hardware, the Dome ceiling movie projector,
windows and existing seating alone. Do not require microgravity materials processing or quantum computation.

## Bench article and spares

1. Obtain **one** sealed, factory-aligned horizontal multiview cartridge with its serial-specific
   calibration, offline driver and interface specification. Require a spare before long-term service.
   The [Looking Glass 27-inch light field](https://checkout.lookingglassfactory.com/products/27-lightfield-display)
   is an Earth benchmark for 5K, up to 100 views and a 53° cone. Availability, internal construction,
   radiation tolerance and station qualification are unknown. An ordinary flat panel needs matched
   optics and calibration. A decorative depth effect cannot substitute for measured distinct views.
2. Specify a bonded slanted lenticular array or equivalent directional optic. Each lens routes
   interleaved subpixels toward different horizontal angles. Use the measured angle map for each
   color and tile region. Composite off-axis virtual cameras with parallel axes and a common
   zero-disparity plane. Interlace locally using the matched controller. Keep a dark surround and
   a removable matte hood outside the light paths. No moving optics, open beams or fog.
3. Fit a local renderer with offline asset storage, native digital panel link, watchdog, independent
   blanking input, temperature and fan telemetry. Use a separate swappable power converter, filtered
   forced-air path, captive fasteners, strain relief and a three-point carrier with compliant thermal
   expansion relief. Service the entire optical cartridge without separating its lenses. Reject a
   replacement if its calibration is absent or mismatched. Keep a spare fan and controller.
4. Qualify restrained mass and inertia under transport, handling and station load cases. The ring's
   roughly 0.3 g reduces static weight only. Mount to surveyed interior hardpoints, never glazing
   or pressure shell by inference. Check alignment under rotation, vibration and thermal soak.
   Check materials, smoke, EMI, radiation upset recovery, accessible temperatures and optical
   exposure against applicable station limits. Engineering must supply those limits before testing.

## Optical envelope and the first failure case

Assume a 27-inch 16:9 active rectangle, 598 × 336 mm. Start with a 240 mm tall avatar,
centered, with all salient features within ±40 mm of the surface. Keep hands, props and gestures
inside the aperture. Limit excursions toward the viewer to avoid cropping by the frame.
No claim of accurate accommodation, vertical motion parallax, physical occlusion of real objects
outside the aperture or walk-around visibility.

For a trial 20° usable half-angle at every point of the panel, two eye-box centers at ±320 mm
and ±100 mm eye travel per seat, the remaining horizontal margin is
distance × tan(half-angle) − half width − seat offset − travel.
At 2.1 m this leaves **45 mm**. At 1.8 m the margin is **−64 mm**. Even 2.1 m fails if
the measured half-angle drops to 18°. The 100 mm allowance includes both eyes and head motion.
Do not equate a vendor cone with this full-aperture assumption. Map each viewing lobe at the actual
seat heights. If a seat fails, narrow the certified area or relocate the proposed unit. No tracking.

With 96 evenly spaced directions over 53°, a 40 mm depth gives about 0.39 mm center-view
shift per step. That is a first-order sampling estimate. Verify edge angles separately.
Outside the usable zone, a lenticular display can repeat or reverse views. Measure these lobes,
test fixed side masks and reject distracting reversals. **Never promise invisibility outside the box.**
The room display is public anywhere light can escape.

## Compute, power and heat

The sizing script is adjacent in the root tools directory. Run both commands from the repository root.

    python3 tools/ORION__ANALYSIS__LIGHT_FIELD_BUDGET__v0.1__2026-12-11.py
    python3 tools/ORION__ANALYSIS__LIGHT_FIELD_BUDGET__v0.1__2026-12-11.py --test

| Trial assumption | Consequence |
|---|---|
| 96 renders at 512 × 288, 60 Hz | 0.849 billion rendered samples/s before shading, overdraw and interlacing. Measure performance on the chosen GPU. |
| 5120 × 2880 panel, RGB8, 60 Hz | 21.23 Gbit/s active payload. Require verified native mode including transport overhead. A single frame has 14.75 million pixels shared across directions. |
| 80 W cartridge, 180 W renderer, 20 W ancillary, 90% conversion | 311 W input, 0.622 kWh for two hours. These are procurement ceilings to test, not device ratings. |
| Proposed 350 W continuous branch envelope | At 1.2 kg/m³ and 1005 J/kg/K, a 10 K rise requires 29 L/s ideal air volume flow at full load. Recalculate at actual cabin conditions and filter pressure drop. |

The listed allocations total 18 MW, equal to nominal reactor power. Supplemental generation and
battery figures do not establish spare capacity. Obtain separate signed local electrical and heat
rejection allocations, including transient load and fault isolation. Fans merely move heat into
the cabin. Without sufficient cabin removal or acceptable acoustic performance, stop and redesign.
Loss of either allocation blanks the image and releases the endpoint. Validate cooldown independently.

The earlier 860 Gbit/s estimate describes a human-scale directional sample stream. Achieving those
independent views simultaneously would require roughly 398 million RGB samples per frame.
A 5K carrier cannot do that. A second or angled panel also cannot by itself solve seams, depth or
vertical parallax. Reopen LF-1 only after demonstrating a matched pair across its seam with a
new pixel, power, thermal and transport budget. Do not extrapolate the 27-inch results directly.

## Acceptance sequence and authority

| Gate and proposed owner | Evidence required to advance |
|---|---|
| 0 • Engineering and logistics | Record actual part numbers, inventory or delivery path, offline operation, calibration data, approved test supply and bench heat sink. Otherwise remain on paper. |
| 1 • Optics bench | In an empty test space scan left/right coded targets with a removable photometer on a jig. Sample both eye boxes, three seated heights and a grid of panel points. Measure black-subtracted wrong-view / intended-view luminance at view centers. Trial threshold ≤5%. Sweep transitions for reversal and clipping. Record usable volume, stray lobes and contrast under simulated window glare. |
| 2 • Engineering | Run worst-case motion for two hours. Verify native 60 Hz output, at least 99% of frames ready within 16.7 ms, steady thermal margin, measured input within allocation, and blanking on stale frames, power withdrawal or controller fault. Repeat with cartridge swap. |
| 3 • Habitat and privacy reviewers | Check glare, reflections, sightlines, noise, egress, seat heights and maintenance access. Voluntary two-person test with neutral geometric objects must preserve correct left/right ordering throughout the certified region. Stop on discomfort. Remove test instrumentation before occupancy. |
| 4 • Pilot and L1 runtime owner | Separately approve site, installation and permission for Liora. A rendering request requires a current grant and device acknowledgement of actual scanout. On timeout blank locally. No automatic rerouting, audio, audience sensing, private content or attendance logging. |

[Draft #198](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/198) models a rectangular visibility fixture.
For a future adapter, provide a conservative certified subset of the measured eye boxes, bind it to
the cartridge calibration revision and invalidate it on replacement. Treat visibility outside it as
unverified. A successful scanout does not establish that anyone saw or accepted an invitation.
This design neither imports the draft nor changes the observer.
