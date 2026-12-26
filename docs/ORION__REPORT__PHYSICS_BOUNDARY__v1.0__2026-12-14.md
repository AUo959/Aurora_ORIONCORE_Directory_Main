# Orion 7R | The thrown-ball test

14 December 2026 · Offline L1 design comparison · Base 2fe65ff52020ab6799bb8c00a2155295f123d5d5

**Keep the central gallery fixed and the 120 m envelope open.** Existing evidence does not require one breakthrough to explain the chamber, 0.9 g and 1.2 GW. Ordinary rotation can meet a peripheral gravity target within the envelope. That is a conditional dimensional fit. Sustained free fall at the fixed dais remains unexplained. The power rating supplies no independent evidence of such an effect.

[Station model v2.1](ORION__MODEL__STATION_3D__v2.1__2026-12-14.html) · [54 cases and physical bounds](../catalog/ORION__RESULTS__PHYSICS_BOUNDARY__v1.0__2026-12-14.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v3.2__2026-12-14.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.2__2026-12-14.md)

## What the records actually constrain

The [master dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L145-L164) locates the dais at the core and specifies variable gravity in a 120 m chamber. The [Cycle 01 account](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md#L68-L84) describes solid footing and vibration. Its [appendix](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md#L454-L467) reports 0.9 g for comfort. It supplies no coordinates, independent accelerometer trace or dropped-object trajectory. The [register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L296-L335) gives variable or reduced axial gravity and twin-core capacity. There is no simultaneous electrical reading in the event.

The stationary central gallery is a 7C–7M design choice. The observed gravity level is evidence. Uniform coverage at the center and full-power operation during that event are additional hypotheses. Treating all three as established would manufacture a harder physics problem than the records specify.

## A release experiment

Open Physics. Start with a 1 m release at rest and 4 rpm. Change launch speed to −1 and +1 m/s. A positive value follows rotation. Choose Fixed gallery to remove the ring. The mint curve is a hypothetical uniform acceleration, the amber curve is motion in the rotating room, and blue shows drift in the fixed frame. The blue point stays at the release location for a release at rest. Selecting a non-fitting radius retains the mathematical comparison and flags the geometric failure.

| Local release speed | Rotating time | Rotating landing arc | Uniform time | Uniform landing distance |
|---:|---:|---:|---:|---:|
| −1 m/s | 0.508 s | −65.4 cm | 0.476 s | −47.6 cm |
| 0 | 0.483 s | −13.6 cm | 0.476 s | 0 |
| +1 m/s | 0.461 s | +33.5 cm | 0.476 s | +47.6 cm |

The fixed frame with contact forces only gives no floor contact in the ideal model. A released ball shares the station’s orbital motion. This trial ignores drag, local ventilation, tidal acceleration, spin of the ball and vibration. No person or station sensor supplied data. Centimetre-scale measurement of lateral displacement would be more useful here than timing alone. Repeat at 0.5, 1 and 2 m. Compare dissimilar materials and both launch directions. Measure room acceleration and rotation independently. A translating floor can mimic local gravity during a short drop.

**Calculation.** For target a = 8.825985 m/s², [7N](ORION__REPORT__OBSERVATORY_PHYSICS__v1.0__2026-12-14.md) gives R = a/ω². The release radius is b = R − h and inertial speed is v = ωb + u. In inertial coordinates the ball travels along (b, vt). The time to the circle is √(R² − b²)/|v|. The landing distance relative to the floor marker is R[atan2(vt,b) − ωt]. The uniform comparison uses t = √(2h/a) and x = ut. The tests independently reconstruct both Cartesian impact coordinates. See [NASA on rotational gravity](https://ntrs.nasa.gov/citations/20070001008).

## Can one mechanism carry all three facts?

| Candidate | Chamber scale | 0.9 g | Connection to 1.2 GW | Disposition |
|---|---|---|---|---|
| Rotating room, fixed dais | At 4 rpm a 50.30 m radius fits. Minimum trial diameter 108.78 m. | Peripheral only | Stored kinetic energy and losses, no established continuous draw | Keep as a comparison |
| Contact loading with optical scene | Can use the 7M work area | Boot forces and tactile cues only | Actuator power unmeasured | Partial explanation only |
| Light pressure from the optical system | Shell could emit light | Single-pass force far too small for a 75 kg observer | Even ideal use of the entire rating falls short | Reject that mechanism |
| Ordinary gravity from chamber mass | Shell shape matters | Uniform shell cancels. A biased shell is mathematically possible. | Required mass dominates regardless of bus power | Reject for this station |
| Accelerating gallery | Consumes available travel | Local effect for seconds | Requires motion, counterforce and reset | Short test confounder |
| Hypothetical universal field | Boundary remains unspecified | Could reproduce the assumed motion by construction | No measured energy law or actuator | Retain only as a falsifiable hypothesis |
| Independent systems or incompatible specifications | Retains the recorded sphere | Preserves unresolved event location | Capacity can exceed dispatch | Preferred working interpretation |

No occurrence probabilities follow from this table. These are feasibility and identifiability tests. There is no measured distribution of mechanism choices, source errors or event-level energy use. No extra physical law is forced by the peripheral interpretation. The tests do not demonstrate a working rotating room, simultaneous full immersion, or why exactly 120 m was selected.

### Physical limits

- **Rotation.** At 4 rpm a thin 1,000 t comparison ring at the floor radius stores about 222 MJ or 61.7 kWh. At 1.2 GW that is just 0.185 seconds of ideal energy input. This ratio is no spin-up prescription. Torque, structural loading, the counter-rotating mass or station momentum exchange and access govern feasibility. Constant speed does not require replenishing that energy each second.
- **Translation.** Starting from rest, 0.9 g consumes the full 60 m center-to-wall travel in 3.69 seconds before braking. Hardware and stopping distance reduce that time. Whole-station acceleration would instead require external momentum exchange and a compatible trajectory.
- **Radiation pressure.** For one normally incident reflection from a perfect mirror the [pressure law](https://openstax.org/books/university-physics-volume-2/pages/16-key-equations) gives F = 2P/c. At 1.2 GW the limit is 8.01 N. A 75 kg observer needs 661.95 N, requiring about 99.22 GW of incident optical power. This bound is specific to single-pass reflection. A resonator would require stored optical energy, mirror reaction, loss accounting and material coupling. A light field does not naturally apply equal acceleration to arbitrary released objects.
- **Mass gravity.** The [shell theorem](https://mathworld.wolfram.com/NewtonsShellTheorem.html) gives zero field inside a uniform spherical shell. Even aligning every inward contribution at the center requires at least aR²/G = 4.76 × 10¹⁴ kg at radius 60 m. To test the strongest simple alternative, distribute surface density proportional to 1 + cos θ. The constant term cancels and the dipole contributes GM/(3R²) along the axis. This needs 1.43 × 10¹⁵ kg. Midpoint integration of 10,000 equal-solid-angle strips reproduces 0.9 g at −30, 0 and +30 m within 0.000002 m/s². This ideal fixed mass distribution ignores structural support. It exceeds the early 84,000 t comparator by roughly 17 million times. [CODATA constants](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf).
- **Heat.** Reusing the [7Q dispatch model](ORION__REPORT__ENERGY_DEMAND__v1.0__2026-12-14.md), one full-rated minute of local dissipation requires 22.65 MWh cold and 26.47 MWh hot buffering. At 40% conversion with two bank pairs the steady incremental local limit is 189 kW. A 1.2 GW *rating* is consistent with partial dispatch. A full-rated field continuously dissipating that power locally fails this design.

## Minimum speculative extension, only if required

Suppose a future ruling requires sustained common acceleration of free objects beside a stationary dais, independent of composition, while independent markers show no matching translation or rotation. The smallest useful simulation contract is a **relative acceleration between free matter and the supported chamber**. It needs a physical source or support reaction. Calling it gravity would not establish the mechanism. Adding the same acceleration to the entire station and all contents would give no relative fall.

1. Specify a bounded potential Φ with acceleration −∇Φ, the support reaction on the source and a measurable transition region. A static uniform interior can use Φ = az with z upward. The radial boundary cannot simply turn gravity off with no corresponding gradients.
2. Lifting 75 kg by 1 m costs about 662 J. A closed route that lowers it inside and returns it outside must repay that energy at the boundary or from field storage. Changes in time require their own source-work ledger. Reject a free-energy cycle.
3. Track source recoil and momentum carried by any external exchange. Changes crossing 120 m take at least 0.400 microseconds at light speed. A time-coordinated command still needs a causal setup path.
4. Specify response to loss of power, the energy store, dissipation and recovery. Keep this a paper requirement until there is a coupling law that predicts those quantities. No new field is wired into L1. GUMAS supplies approved scene information only and cannot provide force, energy or authority.

Even that extension would address only the local acceleration. It predicts neither the chamber diameter nor the generator rating. Linking all three requires independent evidence for range and electrical coupling. Fitting an arbitrary constant to each would explain nothing.

## Next evidence to seek

Prioritize records showing an observer's position relative to the dais, an untethered object and a synchronized plant reading during one chamber mode change. A peripheral observation with the calculated signed drift favors rotation. Contact-only behavior preserves tactile immersion but leaves the literal gravity report open. Sustained central free fall warrants a separate decision by the project owner after excluding acceleration, local forces and source inconsistencies. Until then, do not rewrite the event or install a field generator.

[Analysis](../tools/ORION__ANALYSIS__PHYSICS_BOUNDARY__v1.0__2026-12-14.py) · [Tests](../tests/ORION__TEST__PHYSICS_BOUNDARY__v1.0__2026-12-14.py). Run from the repository root with Python and Node. Set ORION_7R_BROWSER to Chromium with Python Playwright for interactive checks. The standalone HTML embeds the equations and uses the existing 7N sphere and ring controls.

```sh
python tools/ORION__ANALYSIS__PHYSICS_BOUNDARY__v1.0__2026-12-14.py
python tests/ORION__TEST__PHYSICS_BOUNDARY__v1.0__2026-12-14.py
```
