# Orion 6A • Which sites can receive an urgent part?

**Carry Earth–Moon L1, L2 and L4 into industrial modeling with OMC-7 at Earth–Moon L5.** Keep local L5 as a separate unresolved case. Retain Sun–Earth L1 and L2 as controls for faster propulsion or a different fulfillment policy. These are working alternatives for the Pilot. No orbital assignment follows.

The [equipment record](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L148-L187) gives OMC-7 at L5 and a 72-hour priority commitment for parts. Neither the primary pair nor start and stop events are specified. Test fresh dispatch to a moving receiver. A local replacement followed by slower replenishment would change the inference and needs separate evidence.

## What fits

For an Earth–Moon L5 supplier, each cell shows median total velocity change in km/s and how many of 24 sampled orientations fit a hypothetical 10 km/s one-way budget. Handling consumes the balance of 72 hours. The columns hold flight duration fixed. A dispatcher may choose a shorter flight when the deadline permits.

| Orion region | 72 h flight | 60 h flight | 48 h flight |
|---|---:|---:|---:|
| Earth–Moon L1 | 4.74 · 24 | 4.85 · 24 | 5.29 · 24 |
| Earth–Moon L2 | 5.99 · 24 | 5.39 · 24 | 5.96 · 24 |
| Earth–Moon L4 | 7.72 · 24 | 9.23 · 24 | 10.32 · 0 |
| Sun–Earth L1 | 12.26 · 7 | 14.58 · 0 | 18.08 · 0 |
| Sun–Earth L2 | 12.33 · 7 | 14.67 · 0 | 18.19 · 0 |

At 60 h a tighter 5 km/s budget retains only Earth–Moon L1 across all samples. At 15 km/s the Sun–Earth targets each fit 13 of 24. Even the best alignment cannot establish on-demand service across all alignments. These counts measure geometric coverage under chosen assumptions. They carry no frequency or site probability.

Reversing the geography matters. From Sun–Earth L5 every retained trial exceeds 1,150 km/s across the tested destinations and durations. Some Earth–Moon approaches fail the proximity screen entirely. This rejects the tested courier design for that supplier location. It leaves other sites, caches and supply arrangements open. Two facilities sharing Earth–Moon L5 require actual relative orbits before estimating a local trip. No zero-cost trip is credited.

## Method and limitations

Reuse [Phase 2](ORION__REPORT__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.md) constants, equilibrium radii and planar circular motion. Add the inner lunar balance root at 326,381 km from Earth. The candidate set extends the five Phase 2 sites by one. L3 regions and distant solar triangular destinations remain outside this screen. See [NASA terminology](https://science.nasa.gov/universe/glossary/).

Set the Moon at longitude zero and vary the Sun every 15 degrees at dispatch. Place the supplier 60 degrees behind the Moon or 60 degrees positive from the Earth-to-Sun line for solar L5. Advance the receiver to arrival. In Earth-centered nonrotating axes follow the chord plus a perpendicular offset 4u(1−u) times a signed bend, with elapsed fraction u. Try zero, ±0.25 and ±0.5 lunar distances. Match both moving endpoint velocities impulsively. Integrate the magnitude of required acceleration minus modeled gravity along each path, including Earth gravity and differential lunar and solar terms. Add both impulses and keep the cheapest surviving trial. A shorter flight can spend less time countering gravity or end at a better alignment.

Exclude sampled Earth and Moon center distances under 30,000 and 20,000 km respectively. Uniform sampling missed close approaches on long solar crossings during development. The final solar grid concentrates points near arrival. Doubling 512 intervals to 1,024 reproduces all 33 aggregate rows to displayed precision. This checks numerical consistency within the chosen family. Continuous clearance, optimal trajectories, real ephemerides, finite thrust, station keeping, dry mass and return fuel remain unverified. No projected fleet member receives these capabilities.

## Implications for subsequent phases

Phase 2's Earth cargo paths cover the original five sites. Earth–Moon L1 still needs that comparison. Before selecting an industrial site, measure assembly throughput, actual supplier dispatch and receipt times, and vehicle capability. Carry the same geometry into the 2056, 2060, 2073 and 2103 commissioning scenarios. Circular phase sampling cannot distinguish those years. Neither the nine network roles nor the date of Project Reflex supplies an orbital coordinate.

Crew journeys require a separate Earth departure, life support, relief overlap and independently available return route. Do not use the parts deadline as a passenger duration. No inhabited transfer facility, passenger seats or duty assignments were added.

Run from ORIONCORE with NumPy and SciPy.

    python tools/ORION__ANALYSIS__ORBITAL_SERVICE_WINDOWS__v1.0__2026-12-12.py
    python tests/ORION__TEST__ORBITAL_SERVICE_WINDOWS__v1.0__2026-12-12.py

Output gives supplier system, target, flight hours, retained orientations, minimum/median/maximum over retained paths and orientation counts at 5/10/15 km/s. The sweep evaluates 792 orientation cases with five path choices each. No live actors, canon edits or deployment.
