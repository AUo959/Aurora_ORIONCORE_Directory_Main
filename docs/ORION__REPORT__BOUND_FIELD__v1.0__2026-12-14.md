# Orion 7S | How much room does 0.9 g need?

**Exploratory L1 design, 14 December 2026.** Keep the fixed gallery as a candidate. A broad transition reduces sideways loads in the access tubes, but creates regions where loose objects fall toward the shell. Keep those regions outside routine circulation until a loaded model closes. No canon, installation, simulation runtime or observer changes.

[Interactive section](ORION__MODEL__STATION_3D__v2.2__2026-12-14.html) · [Physical design](ORION__REGISTER__PHYSICAL_DESIGN__v3.3__2026-12-14.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.3__2026-12-14.md)

## Evidence and departure

The [register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L616) and [event](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md#L454-L467) leave the location of 0.9 g unresolved. Place it at the dais for this experiment. Use the [7M geometry](ORION__REPORT__INHABITED_OBSERVATORY__v1.0__2026-12-14.md) and [7R release test](ORION__REPORT__PHYSICS_BOUNDARY__v1.0__2026-12-14.md).

Invent one capability. Chamber-mounted sources can impose a bounded, conservative mass-specific potential on all matter, including the structure. There is no known implementation. In a local section x is station axial position minus 90 m and z is station vertical y. Use full spherical distance r in three dimensions. Let A = 0.9 × 9.80665 m/s² and b be outer radius in metres.

    u = clamp((r − 10)/(b − 10), 0, 1)
    f = 1 − 3u² + 2u³
    Φ = s A z f
    acceleration = −∇Φ

Here s is amplitude from zero to one. The staff cylinder fits within 9.434 m of centre. At full amplitude a one metre drop there takes 0.476 s with zero sideways displacement. The 7R four rpm case gives −13.6 cm. This distinguishes those two trials. A straight drop alone cannot identify the source.

## Where the design becomes visible

Along the upper pole Φ rises from zero and must return to zero. Its slope changes sign. The downward force therefore reverses somewhere for any smooth compact taper of this form. The lower pole also experiences upward acceleration in that band. At z = 0 only the downward component survives.

| Outer radius, m | Peak upward g | Peak axial magnitude in tube, g | Holding kW |
|---:|---:|---:|---:|
|15|3.054|0.786|4.23|
|20|1.774|0.397|4.65|
|30|1.169|0.200|8.16|
|40|0.977|0.134|14.34|
|50|0.884|0.101|23.59|
|60|0.829|0.081|36.45|

Tube scan uses `max(abs(sample(−i/100,3,b)[1])/9.80665)` for integer i from 500 through 6000, station axial 30–85 m at ±3 m elevation. At station 60 m the upper tube pulls toward the entrance at 0.761 m/s² and the lower toward the gallery by the same amount for b = 60. Vertical acceleration is −5.605 m/s² in both. A midplane approach removes the axial load but still crosses changing weight. The upper polar peak lies 45.975 m from centre. The 60 m trial consumes the entire shell radius with no construction margin. Carry 50 m and 60 m forward as brackets. Neither establishes a required diameter.

## Energy and reaction

For an empty field postulate U = D ∫|∇Φ/A|² dV. At full strength integration by parts gives D (4π/3) ∫r⁴ f′² dr. Let loss be U/τ. The table uses D = 100 J/m³ and τ = 600 s. These values are arbitrary. The 54 trials vary each independently by two orders of magnitude either side for D and one for τ. Holding power scales as D/τ. No observed rating calibrates this law.

At 60 m, 21.870 MJ stored and 36.45 kW dissipated fit the [7Q](ORION__REPORT__ENERGY_DEMAND__v1.0__2026-12-14.md) two-pair incremental local thermal allowance of 189.37 kW in steady operation. The 18 MW allocation has only 6 kW unassigned at 17.994 MW. An additional load requires reallocation or additional supply. This offers no basis for inferring a 1.2 GW demand.

Allow at least 2b/c for coordination across the diameter (0.4003 μs at 60 m), then preprogram local sources. A linear 60 s ramp requires U(1 + 60/(3τ)) = 22.599 MJ and peaks at 2U/60 + U/τ = 765.46 kW electrical. Stored energy is distinct from heat. With drive lost in an empty chamber s decays as exp(−t/(2τ)), reaching half after 832 s. Loaded shutdown needs the material term Σm ∂Φ/∂t and a destination for recovered energy. This quasistatic prescription supplies no propagation dynamics or failure guarantee.

A 75 kg parcel descending one metre gains 661.949 J. Move out at zero height, lift outside and return at one metre. Re-entry costs the same within 0.00008 J numerical integration error. During the ramp a constrained 75 kg mass receives 19.86 kN s downward from the field and an opposing support impulse. Require equal reverse reaction on sources accounting for field momentum and torque. The paired impulses are imposed bookkeeping. Distributed stresses and source viability remain untested.

## Fleet cross-check

Use [six fleet records](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet) with numerical inputs. Assume total thrust at dry mass and simultaneous ratings.

| Vessel | F/m in g | Listed g |
|---|---:|---:|
|Constancy|0.0703|0.8|
|Helios|1.2625|1.2|
|Liora|0.0546|0.6|
|Archimedes|0.0314|0.3|
|Pioneer|0.0382|0.4|
|Lacewing|0.0429|0.35|

Only Helios clears this necessary test. In a forward burn the field could accelerate occupants forward at actual ship acceleration, transferring seat load to the source. Internal forces cancel for the complete craft. Fleet maintainers need to resolve per-engine versus total thrust, boost modes and mass conditions. Leave transit times unchanged.

## Reproduction

From repository root with adjacent aurora-cloudbank-symbolic checkout containing the pinned commit, run

    python tools/ORION__ANALYSIS__BOUND_FIELD__v1.0__2026-12-14.py
    ORION_7O_SOURCES=1 ORION_7S_BROWSER=/path/to/chromium python tests/ORION__TEST__BOUND_FIELD__v1.0__2026-12-14.py

[Results](../catalog/ORION__RESULTS__BOUND_FIELD__v1.0__2026-12-14.json) include all cases. Tests use Python, Node and optionally Playwright with Chromium. This is an offline mathematical fixture. No crew actors or GUMAS processes participate. Next compare support loads and service clearance using actual mass distribution before choosing a radius.
