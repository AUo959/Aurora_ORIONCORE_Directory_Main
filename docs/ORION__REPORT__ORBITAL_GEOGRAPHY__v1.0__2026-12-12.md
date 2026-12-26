# Orion P2 | Which observations would distinguish the five sites?

**No site selected.** All five idealized regions admit controlled paths within the published transit interval under the assumptions below. This establishes a geometric possibility only. Propulsion hardware, flight operations and the factory's primary pair remain unverified. No station state or canon writes.

## Results without the communications proxy

EM means Earth–Moon and SE means Sun–Earth. L numbers here denote orbital regions. Distances use Earth center. Velocity budgets are medians across 12 evenly spaced relative phases at each sampled duration, in km/s. Each column is a different family member. No probability distribution over sites is implied.

| Site | Range km | Earth diameter | 45 d | 57.5 d | 70 d | Local instability e-fold |
|---|---:|---:|---:|---:|---:|---:|
| EM-L4 | 384,400 | 1.90° | 4.15 | 4.66 | 4.73 | linearly stable |
| EM-L5 | 384,400 | 1.90° | 4.38 | 4.63 | 5.00 | linearly stable |
| EM-L2 | 448,915 | 1.63° hidden | 4.68 | 4.97 | 4.98 | 2.0 d |
| SE-L1 | 1,491,551 | 0.49° | 3.82 | 4.00 | 4.20 | 23.0 d |
| SE-L2 | 1,501,532 | 0.49° | 3.81 | 3.99 | 4.19 | 23.4 d |

**The apparent advantage of the more distant sites is sensitive to routing.** Holding the reference delivery duration forces several highly eccentric parking-orbit returns in these lunar examples. An exploratory eight-day flight yields 4.08, 4.40 and 4.29 km/s for EM-L4, L5 and L2 respectively. This control falls outside the stated journey window and incurs no holding cost. Find departure, injection and receipt timestamps before choosing how to model the interval. Faster direct departure, delayed dispatch, other transfer branches and ballistic capture remain untested.

## Transport assumptions and physical cost

Start from a circular Earth orbit of radius 6,678 km with freely selected in-plane departure longitude. Use a prograde ellipse. Solve Kepler's equation for the semimajor axis that reaches the reference point on the inbound crossing at the specified time. Start at the largest possible whole revolution count. If every phase approaches within 20,000 km of lunar center on the sampled grid, try one fewer turn. This is a numerical exclusion threshold, not clearance certification. All 15 retained cases have 12 phases each. The JSON records discarded branches.

An impulsive injection starts the arc. A hypothetical continuously steerable engine cancels the Moon and Sun differential accelerations relative to Earth along it. Integrate the magnitude over eccentric anomaly and add an impulsive velocity match to the rotating endpoint. Earth gravity itself drives the ellipse. This inverse calculation constructs a controlled trajectory without demonstrating that a real vehicle can follow it. Peak sampled correction accelerations reach about 0.004 m/s². A 100 t instantaneous vehicle would need about 400 N at that acceleration. Electrical supply, thrust duration, thermal limits, finite burns, atmosphere, J2, eccentric primaries, orbit insertion around an offset point, weather and contingencies are excluded. Phases vary the other primary independently, not via dated launch windows.

For 45 t of delivered freight use the ideal single-stage mass ratio exp(1000 Δv / (9.80665 Isp)). With zero dry mass this gives conditional propellant floors in tonnes at 57.5 d. The assumed exhaust performance applies to every maneuver. Neither specific impulse has been assigned to a station vehicle.

| Site | 350 s | 450 s |
|---|---:|---:|
| EM-L4 | 130.1 | 84.5 |
| EM-L5 | 128.2 | 83.4 |
| EM-L2 | 146.3 | 93.7 |
| SE-L1 | 99.3 | 66.4 |
| SE-L2 | 98.8 | 66.1 |

Scale by (45 + dry tonnes) / 45 for retained hardware. These are not minimum possible fuel loads across all trajectories or Earth launch costs.

## The OMC-7 test

The 72 h is a priority parts service commitment. Assume a fresh direct dispatch using the full allowance. Divide endpoint separation in an Earth-origin frame rotating with the factory's primary line by 72 h. This is a minimum average path speed in that frame, **not** an inertial speed or a velocity budget. Same-system sites are stationary in this model. Across systems the triangle bounds span unknown phase.

| OMC-7 assumption | EM-L4 | EM-L5 | EM-L2 | SE-L1 | SE-L2 |
|---|---:|---:|---:|---:|---:|
| Earth–Moon L5, km/s | 2.57 | 0 | 1.62 | 4.27–7.24 | 4.31–7.28 |
| Sun–Earth L5, km/s | 576–579 | 576–579 | 575–579 | 574 | 580 |

Zero indicates a shared ideal reference location. Local handling still takes time. The second row would demand extraordinary transport capability. Regional depots, stock already aboard or a different service clock could explain the commitment. Seek factory coordinates and a dispatch receipt before treating it as flight evidence.

## Station operations and the next observation

The planar circular restricted three-body model gives collinear growth times from the positive real eigenvalue of the rotating-frame linearization. These indicate sensitivity to error. They cannot determine annual station-keeping propellant without an orbit, disturbances, control law and navigation errors. Triangular stability also needs verification under solar forcing. EM-L2 would need relay coverage or an offset orbit for direct Earth contact. At exact alignment the nearer Moon subtends about 3.09°, covering Earth's disk.

At 2 RPM a fixed equatorial sightline sweeps 12°/s. A central sweep across Earth would take 0.158 s at EM-L4/L5 and about 0.041 s at SE-L1/L2. This is a sightline crossing, not total visibility through the lounge windows. Attitude, exposure, glare, lighting and glazing are unknown. A calibrated Earth angular diameter with timestamp and camera attitude could separate distance families. Earth–Sun separation would then distinguish the sunward and antisunward configurations. Lunar bearing relative to orbital motion could distinguish EM-L4 and L5. No such observations were supplied.

## Held-out check

Only after computing the table, compare nominal range / c to the five-second assumption. Absolute residuals are 3.72, 3.72, 3.50, 0.025 and 0.009 seconds in table order. Both solar candidates fit this approximation. Their small difference has no evidentiary weight. Changing the proxy does not alter the trajectories. Posterior remains unresolved.

## Reproduction and provenance

Stacked on ORIONCORE #200 at f8ca621aff9cf854ab983cd08094b7454c7e6343. Use its pinned CanonRec and CloudBank checkouts. The command verifies P0 file hashes and reuses the P1 run for candidates and provenance. The orbital grid is deterministic and independent of the shuttle random draws. The ring rate is also checked at technical readout line 43. Tested with NumPy 2.3.5 and SciPy 1.17.0. Requires NumPy 2 or newer.

    python3 tools/ORION__ANALYSIS__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py ../canon ../aurora-cloudbank-symbolic
    python3 tests/ORION__TEST__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py

The tests compare 8,192 and 16,384 integration intervals, check terminal radius and flight time, and exercise the rocket equation, delivery frame and proxy isolation. Convergence checks numerical integration within this model, not fidelity to real flight. Adopted ideal scales are 384,400 km and 1 au. See [JPL gravitational parameters](https://ssd.jpl.nasa.gov/astro_par.html), [Earth radius](https://ssd.jpl.nasa.gov/planets/phys_par.html), [satellite radii](https://ssd.jpl.nasa.gov/sats/phys_par/), [NASA Lagrange geometry](https://science.nasa.gov/solar-system/resources/faq/what-are-lagrange-points/) and [ideal rocket equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/ideal-rocket-equation/).
