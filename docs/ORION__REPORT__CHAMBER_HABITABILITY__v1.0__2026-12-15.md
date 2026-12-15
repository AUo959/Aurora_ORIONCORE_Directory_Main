# Orion 7V | Can both levels be occupied?

15 December 2026 · Offline design study on [7U](ORION__REPORT__BRIDGE_AND_FLOOR__v1.0__2026-12-15.md) revision 76dfc0d8cc5fac3ff76797bfd4a9db06fea8f1c9

**Keep the equatorial bridge, open volume and separate walking floor as the design brief. No tested combination qualifies for occupancy.** Retain the 6 m floor rise for comparison. Start machinery packaging at 8 m, gaining 1.85 m of radial underside clearance while retaining the 44 m disk and 52 m of elevation. Keep command centred on the bridge as a trial pending the dossier decision. No central screen.

[Interactive section](ORION__MODEL__OBSERVATORY_SECTION__v1.1__2026-12-15.html) · [Data](../catalog/ORION__RESULTS__CHAMBER_HABITABILITY__v1.0__2026-12-15.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v3.6__2026-12-15.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.6__2026-12-15.md)

## 1 · Give both levels the same down direction

The [early readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L29-L44) includes zero-g core facilities. The [structure trial](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md) puts the aft junction at station x = 24 m, 66 m from chamber centre. Use that as a compatibility probe. The records do not place a particular zero-g facility at that point.

Replace the [7S](ORION__REPORT__BOUND_FIELD__v1.0__2026-12-14.md) interior with Φ = A y, A = 0.9 × 9.80665 m/s². Both levels, the gas and a released object experience the same downward acceleration. Shell sources with signed coupling are fictional. For a harmonic vacuum exterior that decays at infinity, matching potential at R = 60 m gives Φ = A y (R/r)³. At the equatorial junction the residual is 0.676 g downward. That fails a zero-g interface target.

Try a second ideal source sheet at b. In the gap multiply A y by f = [(b/r)³ − 1]/[(b/R)³ − 1]. Outside b set the potential to zero. Potential stays continuous. The normal derivative jumps at each sheet. At a pole immediately outside R, vertical acceleration in g is −0.9(f + r f′).

| Outer radius | Upward acceleration at inner pole on gap side | Extension aft beyond junction |
|---:|---:|---:|
| 66 m | 9.96 g | 0 m |
| 72 m | 5.51 g | 6 m |
| 90 m | 2.94 g | 24 m |

The equatorial bridge approach avoids the axial component on the exact midplane. Lower exits are near the poles. At y = −54 m, the entrance sits at 90% of the shell radius vertically. On the gap side of the 66 m trial the vertical component is −0.9[1 − 3(66/60)³(54/60)² / ((66/60)³ − 1)] ≈ +7.89 g. Neither paired exits nor pressure locks cure that transition. A finite source, penetrations and gradual switching would change these results. No energy rating or shielding is established. Next solve for fields along actual access corridors before sizing emitters. Reject all three envelopes for occupied crossings as drawn.

## 2 · Commissioning the atmosphere

Use the early 101.3 kPa at the equator and 22 ± 2 °C. Approximate the mixture by dry air, Rgas = 287.05 J/(kg K). Integrate p(y) = p₀ exp(−Ay/RgasT) over 2,000 spherical slices. This is an isothermal static inventory. It excludes humidity, fans, free-volume displacement, makeup storage and external connections.

| Temperature | Full sphere gas | Equivalent 45 t lots | Minimum 12 t transfers |
|---:|---:|---:|---:|
| 20 °C | 1,089.2 t | 25 | 91 |
| 22 °C | 1,081.8 t | 25 | 91 |
| 24 °C | 1,074.5 t | 24 | 90 |

At 22 °C the 7U floor reaches 101.87 kPa. The gas contributes 9.55 MN of downward load to the enclosure with an opposing reaction at the field sources. Do not count this internal exchange as thrust. At a hypothetical loss of 0.1% of inventory per year, annual makeup is 1.08 t before airlock losses. Initial fill and replacement belong in different manifests.

The [cargo study](ORION__REPORT__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.md) permits a mass comparison only. At 12–24 hours per cycle, 91 dedicated movements take 45.5–91 days even with no packaging penalty. A 45 t lot split into four separate movements cannot borrow spare capacity across dates. The two ceilings are independent. No gas tanker, cryogenic unloading service or historical source is established. Logistics should recover the commissioning manifest and reconcile nitrogen separately from oxygen. Oxygen cultivation alone cannot close the inventory.

For comparison, a 4 m enclosed height above the disk plus a 16 × 12 × 4 m bridge box gives about 6,850 m³, roughly 8.2 t at reference density. A flat lid above the disk against vacuum would carry about 154 MN. A transparent enclosure also introduces seams, reflections and limitations on approaching the simulated environment. Carry the open pressure zone as the immersive baseline. A sealed local enclosure remains a contingency requiring its own optics and structure.

## 3 · A pressure hull around an instrument

The uniform 101.3 kPa case separates hemispheres with 1.146 GN. For a simple membrane comparison use the maximum static bottom pressure everywhere, differential to vacuum. Apply the [spherical thin-wall relation](https://mechref.engr.illinois.edu/sol/pressure.html) t = pR/(2σ) and an illustrative density of 2,700 kg/m³.

| Trial membrane stress | Ideal thickness | Skin mass |
|---:|---:|---:|
| 100 MPa | 30.58 mm | 3,735 t |
| 200 MPa | 15.29 mm | 1,868 t |
| 300 MPa | 10.19 mm | 1,245 t |

These are sensitivity points, not material allowables or an installed mass estimate. Resolve which earlier shell allowance this replaces. Do not add a second shell by default. The calculation omits seams, openings, fatigue, reinforcement, damage tolerance, acceleration loads and external pressure cases. Preserve a gas barrier behind independently replaceable optical modules. Route bridge bending into aft frames and meridians, floor reactions into a lower ring and shell stays into the trunk. Instrument the optical mounts against frame distortion. The 7U assumed 10 kN at command still produces 180 kN m about the aft skin. No tested member capacity follows.

Propose separated supply and return paths at the deck and floor with remote high-volume returns. Test smoke transport, stratification, optical turbulence and stagnant pockets before selecting flow rates. Provide pressure isolation at the sphere perimeter and independent local breathing reserves outside each passage. Large inventory alone does not establish endurance.

## 4 · Four portals, two occupied levels

Replace the single aft bridge opening in a new trial with two parallel aft approaches at z ±3.5 m. From the command reference move laterally 3.5 m and then aft to the skin. From floor centre move along ±x to opposing portals. Lines end at the ideal pressure boundary. The interactive section retains the 7U single entry drawing for comparison. The lower controls calculate this new routing independently.

| Starting reference | Nearest portal | After losing one per level | After both on that level close |
|---|---:|---:|---|
| Command | 21.40 m | 21.40 m | No route |
| Floor centre, 6 m rise | 26.15 m | 26.15 m | No route |
| Floor centre, 8 m rise | 29.93 m | 29.93 m | No route |

The symmetry masks common risks. Both bridge paths share the aft frame. Both floor exits cross the same field boundary. These distances exclude seats, turning, doors, crowding, smoke, exterior links and destination pressure. Verify separated refuge compartments, power, assisted passage and a usable route from an off-centre casualty. If the chamber depressurizes, two open routes into the same failed space provide no refuge.

## 5 · The Nullplane

For a group expedition keep the 44 m disk mechanically locked, reserve a 2 m passive perimeter and use the inner 40 m for shared terrain. A common translating belt can cancel only one velocity vector at a time. Two observers walking in opposite directions cannot both remain centred. Try a separate flush kinetic patch for one consenting walker with a fixed bypass. Its proposed drive must return moving elements below the standing surface. Check seam loads, debris, power loss, local sensing without identity retention and the transfer to stationary flooring. The extra 1.85 m at the 8 m rise is packaging margin, not proof of fit.

For surface speed v, control delay d and constant braking magnitude a, surface travel after the request is vd + v²/(2a). At 1.2 m/s, 0.25 s and 1 m/s² it is 1.02 m. At 2 m/s it is 2.50 m, exceeding the entire perimeter reserve. Even a shorter surface runout does not establish a safe human stop. Loaded dynamics, body momentum, edge approach and fall risk remain unmodeled. Keep kinetic operation out of the shared baseline.

On visual loss preserve physical light and tactile references. On a motion fault inhibit new motion and verify the surface has stopped before a transfer. On field loss the atmosphere and loose equipment also respond. Require a coupled transient and an independent route before approving a procedure.

## Reproduction

    python tools/ORION__ANALYSIS__CHAMBER_HABITABILITY__v1.0__2026-12-15.py
    ORION_7V_BROWSER=/path/to/chromium python tests/ORION__TEST__CHAMBER_HABITABILITY__v1.0__2026-12-15.py

The first command regenerates results and the embedded engineering cases. The browser test needs Playwright. Static calculations and geometric fixtures only. No crew actors, live L2 operations, pressure qualification or deployment.
