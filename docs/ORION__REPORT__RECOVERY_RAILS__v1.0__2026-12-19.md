# Orion 9W | Recovery rail decision

[9V baseline #319](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/319) at 7d63a0948d439b58e6d363529c0e34524b7ec6ca · [Interactive rig](ORION__MODEL__RECOVERY_RAILS__v1.0__2026-12-19.html) · [Data](../catalog/ORION__RESULTS__RECOVERY_RAILS__v1.0__2026-12-19.json) · [Generator](../tools/ORION__ANALYSIS__RECOVERY_RAILS__v1.0__2026-12-19.py) · [Tests](../tests/ORION__TEST__RECOVERY_RAILS__v1.0__2026-12-19.py)

**Carry a one-piece gap insert into the station layout as a provisional reservation. Keep the recovery route unavailable.** A rigid rail covering the entire stroke fails local storage. A continuous member across just the unsupported gap avoids the central joint while retaining the original carriers. This is a packaging and control study. No installation, proof test or successful physical reversal is claimed.

## One design at both capsule ends

Each of the two 9V end planes has a 5.106 m stroke including two 1.65 m fixed approaches. A 1.806 m opening remains. Test 0.30 m engagement per seat, a dimension chosen for comparison without a strength rating.

| Concept | Rigid piece to stow | Governing issue |
|---|---:|---|
| Full pull-through | At least 5.106 m | Exceeds the 3.062 m straight chord, before end seats |
| One-piece gap insert | 2.406 m | Must translate from the rescue side, lift and seat at both lips |
| Overlapping leaves | 1.503 m each | Each leaf reaches 0.30 m past centre and retains 0.30 m at its root. The 0.60 m lap spans peak bending. |

For each insert reserve a transverse cassette 1.34–1.58 m below the guide centre. This leaves 60 mm below the 9V shoe in the vertical projection. At depth 1.58 m the 2.2 m envelope gives 3.062 m gross chord. Centre the parked piece under its carrier. Slide it beneath the gap, raise into stepped seats and lock against withdrawal, uplift and twist. The lift must leave a flush, continuous running surface for the captive shoe. Socket cuts, key actuation, side guides, stowed drive, bypass around restraints and proof of deployment remain unmodeled. Never raise an insert beneath a crossing shoe. Use independent seat confirmation at both ends of both inserts.

For a central point load on the 9V equivalent span, bending at the fixed lips is 64.6% of the midpoint value. The ends of the overlapping central lap see 88.2% and its middle sees 100%. This comparison is for the midpoint load only. As the load passes over the lip, local bending can reach approximately 87.5% of the global peak under the same simple-support idealization. The viewer plots the moving-load envelope. Check shear, local contact, fatigue and one-end load transfer separately.

## Carrier and travel reservations

Chamfer both upper and lower corners between transverse/vertical magnitudes (1.90, 1.00) and (1.76, 1.25) m. Trim the adjacent rail and tie ends to follow the same contour. Retain the 1.74 m inboard post face. This leaves only 20 mm of projected post material at the tip. Strength must be re-established. The bounding corner radius falls from 2.274 to 2.159 m, leaving 41 mm parked margin before runout and tolerance. The old 9V drawing remains unchanged.

At the original lip, sliding underneath at 1.58 m depth projects 84.5 mm beyond the moving cylinder. That is one transient check, not the full deployment envelope. Keep both vehicles arrested, the intervening space clear and the 9U hub exclusion in force. Do not translate the carriers until inserts are seated in storage and verified clear. A shorter two-piece system still needs a checked deployment path.

## Midpoint fault fixtures

Assume positive rail and retention checks only in the fixtures. Design for normally applied independent shoe brakes with passive mechanical engagement and a separate drive disconnect. Require a retained-load test at each end, including loss of common power. If one drive seizes, the other may continue for v × delay + v²/(2a). At 0.10 s detection and 0.25 m/s² deceleration, the former 50 mm/s trial yields 10 mm skew. At 25 mm/s it yields 3.75 mm. The 8 mm comparison limit is a provisional test input. Real allowable skew depends on guide compliance, shell stress and restraint clearances.

* Loss of main power assumes matched brake response. Remain on the bridge without independent power. If matching fails, apply the differential stopping check.
* Seized drive A or B requires both brakes, isolation of the failed transmission and verified realignment under independent restraint. Keep the bridge loaded until the selected carrier proves capture. A missing or ambiguous proof prevents handback.
* A jammed shoe, lost structural support or unverified brake receives no powered recovery credit. Brake engagement alone cannot remove a physical obstruction.
* After positive checks, the auxiliary drive takes load before releasing the brakes. The 10 mm/s, 0.05 m/s² symmetric start/stop trial takes about 256 s back to original or 255 s forward to rescue from the assumed realigned position. These times exclude detection, release, alignment, final latch checks and any second rescue attempt. Returning to a disabled carrier leaves its occupants awaiting another route.

The [9U clock](ORION__REPORT__MERIDIAN_RECOVERY__v1.0__2026-12-19.md) rises from 1,037 to 1,139 s at 25 mm/s for the full distance. This preserves old deployment allowances solely for comparison. A conservative extra 256 s travel charge leaves 405 s of the 1,800 s trial budget before other delays. It cannot establish rescue completion, breathable time or reserve sufficiency.

## Return to station integration

Carry the 14 m terminal section, 14.8 m bay, shifted paired landing and 9T parallel guide spacing as gross reservations. Keep the narrower inhabited rim comparison alive. Preserve the alternative axial gallery, original-guide haul and independent local refuge. Do not add operational capacity for lateral recovery. Record the transfer test as an outstanding mechanical qualification item. Next update the integrated station model with the residential rim, utility faces, paired spokes, terminal bulges, cooling interruptions and Observatory approach in one coordinate frame.

Run `python tools/ORION__ANALYSIS__RECOVERY_RAILS__v1.0__2026-12-19.py` and `python tests/ORION__TEST__RECOVERY_RAILS__v1.0__2026-12-19.py`. The 144 midpoint fixtures use explicit proof assumptions. No independent crew, live changes or canon promotion.
