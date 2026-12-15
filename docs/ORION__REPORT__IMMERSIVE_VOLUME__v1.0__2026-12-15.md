# Orion 7T | Voyages through the Observatory

15 December 2026 · Design study on 7S commit 04506df44aa5ff2a89ae08a8e8e87884f9f3d2df

**Reserve the whole sphere for the simulation.** The Pilot specifies that senior staff can select and experience any represented aspect of the determinative simulation. The [master dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L145-L164) supplies Deck A's 120 m arena, molecular through cosmic scales, Nullplane, Sentari and Triplex. This supersedes the unused space assumption in 7N and the 7M shared panel as primary visual reference. The 7M staffed area defines where people work. The full sphere defines where represented objects can appear. Neither implies a person can walk unsupported through the air.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v3.4__2026-12-15.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.4__2026-12-15.md) · [Measured cases](../catalog/ORION__RESULTS__IMMERSIVE_VOLUME__v1.0__2026-12-15.json)

## How a voyage works

1. Senior staff select a subject, epoch and frame through the Command Dais. Preserve Triplex and the Tri-Integrity Stack. Proposed reader input consists of a permitted immutable revision, simulation tick, units, object identities, coordinate frames and available detail. A viewing operation has no write path to GUMAS. A live watch can advance across committed ticks. Replaying a tick holds the view while station time and the running simulation continue.
2. Reconstruct a shared spatial scene around a chosen anchor. For each position X use chamber centre C plus s R (X − anchor), where R rotates into station axes and s converts lengths. Subtract the anchor before converting to lower precision. Transport the frame along a selected trajectory or follow an object by identity. The apparent journey arises from motion of this frame. An operator stepping sideways still changes their own perspective.
3. As a worked example, select two fixed points 1 km apart. At 1:100 they appear 10 m apart. At 1:10 they span 100 m. At 0.12 m per source metre they reach opposite poles. Beyond that they pass out of the local volume. Retain out-of-volume context as labeled bearings if requested. To board a vessel visually, follow its hull frame, approach its surface and request the interior state. If the simulation has only a hull and aggregate manifest, stop at that resolution. A cutaway must be marked. Missing rooms, conversations and microscopic histories stay unknown.
4. Keep a shared time and scale during group travel. Show compression, replay, interpolation and missing samples on a persistent station reference. A stale feed holds the last identified tick with an explicit warning. An observer requesting another view cannot silently move the group. Keep actual crew, handholds, hatch outlines and stop controls perceptible in L1.
5. Sentari cues follow the same tick and frame. Reconstruct sound only from available signals or label analytical sonification. A pressure wave in simulated gas, a translated instrument signal and silence in vacuum have different meanings. Bound floor motion locally and let sustained apparent travel use visual motion. No direct mapping of simulated collisions or accelerations into the occupied chamber. The twelve channel assignments and kinetic floor limits still need specifications.

## A shared optical volume

One candidate is a tiled, phase-calibrated optical boundary producing the rays that would have arrived from the selected three-dimensional scene. A point in front of observers can be formed by converging light from farther apertures and letting it diverge toward them. For a point behind the observers use the opposite side. Different directions at one aperture must carry different information. Near surfaces must hide distant features along each individual ray. Full parallax and focus cues require sufficient angular and spatial bandwidth ([display research](https://pmc.ncbi.nlm.nih.gov/articles/PMC10910649/)). A panoramic texture fails this test.

At the 7M post coordinates, a point at (90, 1.3, 5) m has bearings +15.02°, 0° and −15.02° relative to station +z at A, B and C. They should be able to point at the same location. No tracking of individuals is required for a continuously populated viewing region. Its bandwidth is a major unresolved cost. For example, sampling a 16 m wide observer region every 10 mm in two axes takes 2.56 million directions per spatial sample for an illustrative square grid. At 60 m a 10 mm step subtends about 167 microradians. This is a scale warning, not a resolution prescription. Explore locally synthesized wavefronts from shared geometry before assuming an independently transmitted image for each direction. Demonstrate focus, diffraction, brightness, exposure limits and speckle control on a sector first.

A proposed cross section runs from the optical aperture through a replaceable modulator, metrology references, thermal backplate and outboard service space. Segment the feeds so a failed tile can go dark. Keep heat and vibration sources mechanically separated from phase references. Measure optical path changes while the floor moves and while gravity ramps. If 120 m is outside diameter, each metre of inward hardware reduces clear diameter by two metres. The ideal sphere encloses 904,779 m³ and presents 45,239 m² of boundary. Even 1 W/m² average electrical dissipation over that area costs 45.2 kW. Reconcile any existing optical allocation before adding incremental loads.

## The obstruction test

From each [7M](ORION__REPORT__INHABITED_OBSERVATORY__v1.0__2026-12-14.md) post centre cast 20,000 approximately equal-solid-angle rays against the dais, two bays and optional common panel. Compare identical rays. The 40,000-ray repeat differs by less than 0.12 percentage points per entry.

| Post | Fixed panel | Panel stowed |
|---|---:|---:|
| A | 7.330% | 4.880% |
| B | 10.605% | 6.830% |
| C | 7.345% | 4.885% |
| Relief | 4.380% | 3.755% |

The panel blocks B's central bearing. Stow it for immersion and retain tactile controls. Stowage volume is unresolved. The remaining shadows matter because light cannot pass through an opaque dais. Test flush directional emitters on obstructing surfaces, phase registered to the outer array. They would reproduce missing rays for observers while preserving explicit floor and edge cues. This is a proposal. The scan omits tube walls, floor beyond the dais, bodies and cabling. It measures blocked directions to the shell, not completeness of a volumetric image. A full-volume capability requires a follow-up test with near and far targets, including below the floor and observers on opposite sides.

## Where the gravity machinery can go

The [7S potential](ORION__REPORT__BOUND_FIELD__v1.0__2026-12-14.md) conceals a source problem. In three dimensions for vertical coordinate h and radial taper f, the Laplacian of A h f(r) equals A h (f″ + 4f′/r). At the taper midpoint f″ vanishes but f′ does not. The result changes sign across the midplane. A source-free Laplace interior driven only by a shell cannot produce this taper. In fact zero potential on the whole spherical boundary would give zero everywhere inside under that equation.

Two paths remain open. Permit a fictional distributed field response in apparently empty space, with a specified energy and reaction mechanism, or move the transition outside the clear sphere and recompute the surrounding station loads. A uniform interior potential gradient is harmonic and needs nonconstant boundary values. Its exterior field and access routes would change. Favor testing the second path first. Neither path warrants installing unseen hardware in the visualization volume.

For the original upper 55 m tube, the 7S field acting on a supported 75 kg load at 1 m/s requires up to 74.1 N axial restraint at 50 m radius or 59.4 N at 60 m. Peak vertical support is 662 N. Net external work against the field is 1.986 kJ inbound, with opposite sign below. Halving travel speed halves the maximum rate of acceleration change but leaves peak support unchanged. A guided carriage must transfer forces through rails to structure. Keep positive restraints available through field loss. During optical failure retain real independent route lights. During gravity failure stop kinetic cues, secure passengers and use the fixed handrail route. Loaded decay time, failure transients and structural margins remain unknown. A smaller ship cannot inherit this geometry or its force limits by scaling the display.

## Reproduce and challenge

    python tools/ORION__ANALYSIS__IMMERSIVE_VOLUME__v1.0__2026-12-15.py
    python tests/ORION__TEST__IMMERSIVE_VOLUME__v1.0__2026-12-15.py

The offline checks use synthetic positions, identity rotation, point clipping, straight rays and the inherited prescribed field. No live reader, crew actors, real optical reconstruction or coupled hardware test was exercised. The next physical discriminator is a section crossing the actual floor and one tube, with a reference target below the dais viewed simultaneously from A and C. Require agreement in position as both observers move, then interrupt one optical sector and verify the real exit stays identifiable.
