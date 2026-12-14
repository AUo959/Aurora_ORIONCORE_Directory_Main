# Orion 7P | Reconstructing Helios-9

14 December 2026 · Offline L1 design comparison · Base c0804060a6cb35026776c8a84351472d495a6c67

**Carry 1.2 GW as the combined installed generation rating with no firm dispatch credit.** The strongest wording favors an electrical nameplate. It gives no duty cycle, parasitic load or firm export path. Keep 17.994 MW as a separate working bus demand. At that demand the proposed aft plant passes a narrow steady heat test. One-core continuity, shielding and the physical relationship to Deck H remain open.

[Interactive model v1.9](ORION__MODEL__STATION_3D__v1.9__2026-12-14.html) · [Results](../catalog/ORION__RESULTS__HELIOS_9__v1.0__2026-12-14.json) · [7O assumptions](ORION__REPORT__TECHNOLOGY_FRONTIER__v1.0__2026-12-14.md)

Open the downloaded model locally. **Helios** shows the two module volumes, translucent aft withdrawal lanes, shield disk and three hot banks. **Spine** shows both radiator sets. Select 20% cold loss, 24 MW, or a single bank pair to challenge the load. Change cores to one to see the required output per core. This changes the sharing of a fixed load. It does not certify takeover. The 7O ideal-area comparison remains available separately.

## What the sources permit

The [Deck H register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L223-L245) places both cores in the engineering Reactor Bay and lists 1.2 GW total generation capacity. The [power record](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L296-L335) lists solar backup and includes Deck H among the gravity-affected decks. The [status report](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/SIMULATION_STATUS_REPORT.md#L235) explicitly leaves power requirements unmodeled.

This creates a layout conflict. A stationary aft core package does not automatically belong on a rotating Deck H. The drawing tests a split installation with Deck H responsible for the bay and a remote aft plant. This would require a physical connection and source-owner acceptance of a distributed bay. If Deck H requires the actual cores inside the rotating pressure volume, reject this placement and redo the radiation, balance and service study. Do not silently move the canonical bay.

The [legacy readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L17-L28) gives He-3, 18 MW nominal and 24 MW peak. [Constancy](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORF-01_CONSTANCY.json#L42-L48) gives a He-3 micro-reactor. Neither specifies Helios-9 fuel. No retrofit chronology, supplier or separate gigawatt customer has been inferred.

## Rating and duty

| 40% net conversion comparison | Net electric MW | Fusion MW | Heat if all retained MW |
|---|---:|---:|---:|
| Working watch | 17.994 | 44.985 | 44.985 |
| Legacy peak | 24 | 60 | 60 |
| 1.2 GW as fusion input | 480 | 1,200 | 1,200 |
| 1.2 GW as net electric | 1,200 | 3,000 | 3,000 |

Both high cases fail even with all three pairs online. Under equal electrical ratings, each core would be rated 600 MW and run at just 8.997 MW, 1.50% of rating. One survivor would need 3.00%. A rating that large raises a minimum stable output question. Load following at this fraction, modular operation, pulsing and storage are unverified alternatives. Do not count the unused balance as reserve.

## Reaction and conversion choices

**Lead hypothesis: deuterium and helium-3.** The primary reaction yields charged products and about 18.3 MeV, consistent with exploring direct conversion. Deuterium side reactions still create a neutron burden. **Comparator: deuterium and tritium.** About 14.1 of 17.6 MeV leaves in a neutron. That shifts much of the recovery burden to a thermal blanket, adds a tritium inventory problem and weakens a direct-only explanation. D–D removes the external helium-3 assumption but introduces a different reaction network. No confinement scheme or ignition performance is established.

Consider a hybrid system in which an energy-selective converter recovers part of the charged-product energy electrically. Recover a fraction of a separate thermal stream, then deduct recirculating power. A numerical example allocates 70% of fusion energy to direct collection at 75% efficiency and 30% to a thermal path at 35%, with internal power equal to 3% of fusion energy. Net efficiency is 0.70 × 0.75 + 0.30 × 0.35 − 0.03 = 60%. No second credit for direct-path losses. This is a sensitivity, no demonstrated reactor efficiency. The 40% case is the design comparison. All conversion loss stays aboard. No solar or exported energy credit.

[Reaction energies](https://ntrs.nasa.gov/citations/20230003100) · [ITER D–T energy partition](https://www.iter.org/sites/default/files/media/1510/hubbard.pdf#page=3) · [D–D side reaction discussion](https://www.osti.gov/servlets/purl/6169161#page=3) · [Traveling-wave converter experiment](https://www.osti.gov/bridge/servlets/purl/16336-iOvChS/native/16336.pdf#page=154)

## Logistics and interruption

Ideal burn divides integrated fusion energy by 18.3 MeV per reaction and counts one D and one He-3 nucleus. Use 24-hour Earth days to match the [7B logistics interval](ORION__REPORT__STATION_INTERVAL__v1.0__2026-12-13.md). These figures exclude startup inventory, feed circulation, losses, side reactions, reserves, packaging and usable recovery. They are not shipping manifests.

| Days at 17.994 MW | D kg at 40% | He-3 kg at 40% | D kg at 60% | He-3 kg at 60% |
|---|---:|---:|---:|---:|
| 180 | 0.798 | 1.195 | 0.532 | 0.797 |
| 223 | 0.989 | 1.480 | 0.659 | 0.987 |
| 340 | 1.507 | 2.257 | 1.005 | 1.505 |
| 365 | 1.618 | 2.423 | 1.079 | 1.615 |

A 180-day opening reserve misses the two delayed receipt cases by 43 and 160 days. For 340 days add at least 0.710 kg D and 1.062 kg He-3 equivalents over the initial ideal burn. Qualify the supplier and sealed carrier before assigning delivery to an existing route. Track received, usable, circulating, recovered and lost inventory separately. [Historical supply constraints](https://www.gao.gov/assets/gao-11-472.pdf) caution against treating small mass as proof of availability. No lunar extraction assumption.

A synthetic core trip removes 8.997 MW. With 30 seconds of delay and a linear 600-second takeover by the other core, the integrated missing bus energy is 0.824725 MWh. At 90% delivery and 80% usable capacity this would require 1.146 MWh nameplate and a converter delivering at least 8.997 MW. The 7L gallery battery is local and receives no credit. Neither transfer response nor an installed station buffer has been verified. Planned service should prove the survivor at full load before unloading the other module. An unplanned trip without a verified bridge requires the earlier hold and recovery behavior.

## Thermal geometry and results

Keep the previous x axis. With plant distance 275 m the cold bank envelopes span x −245 to −95 m, radii 20 to 155 m. Each of three faces has a physical panel sum of 146 × 132.3 m on each side, allowing for 7G seams. Three 50 × 28 m double-sided hot rectangles span x −335 to −285 m at radii 20 to 48 m. This adds 60 m aft and makes the overall axial envelope 485 m. The largest swept diameter becomes 310 m. Hot bank areas assume continuous active faces. The cold surface grows outward without moving its axial root.

At 40% conversion, 26.991 MW remains after delivering the bus load. Route 10% of losses to the cold loop and 90% to the hot loop. Demand is 20.693 MW cold and 24.292 MW hot. With one bank of each type offline, capacities are 20.911 MW and 31.990 MW respectively.

| Case, other inputs unchanged | Cold margin MW | Hot margin MW |
|---|---:|---:|
| 135 m cold span, 600 K hot | +0.218 | +7.699 |
| Prior 105 m span | −4.597 | +7.704 |
| 24 MW peak | −6.689 | −0.410 |
| 20% loss to cold | −2.481 | +10.398 |
| Only one pair available | −10.238 | −8.297 |
| Hot faces at 800 K | −1.056 | +77.768 |
| 60% net conversion | +1.717 | +21.194 |

The default limits net electrical load to about 18.18 MW with two pairs and 27.28 MW with three under the same split. The peak passes with all three. The cold margin is only about 1% of cold demand. A hotter panel can irradiate the cold bank even as its own rejection improves. The 800 K comparison assumes every source face radiates at that temperature. It is a prescribed-temperature bound rather than a closed thermal equilibrium.

**Method.** Treat each face as diffuse with emissivity 0.9, background absorption 80 W/m² and a further 90% effectiveness factor for non-geometric losses. For adjacent panels at 120°, radial positions r and s have squared transverse separation d² = r² + rs + s². Integrate 0.75rs / [π(d² + Δx²)²] over the two axial lengths analytically and both radial widths by midpoint quadrature. Use the face area normalization and test reciprocity. Each side sees one adjacent azimuth. The other bank is edge-on to its coplanar counterpart. Conservatively charge all incident flux, including from unavailable faces at their reference temperatures. Ignore multiple bounces, partial shielding and other structures. The 32-cell calculation agrees with 96 cells within 0.1% for the tested factors. The [NASA thermal reference](https://www.nasa.gov/wp-content/uploads/2026/05/7-soa-thermal-2026-final.pdf) provides background on radiation balance.

Of 432 equally enumerated stress cases, 52 pass both inequalities. This count has no probability meaning. The model assumes suitable source temperatures, continuous circulation and compatible materials. It does not establish pump work, startup, decay heat rejection, thermal transients or a cold-to-hot heat pump.

## Shielding and maintainability

Keep the 7G source envelope at radius 10 m. The one-band wheel edge projects to 16.528 m at the shield plane. A 17 m radius gives 0.472 m outline margin. Disk area is 907.9 m². Earlier areal mass sensitivities of 100, 500 and 1,500 kg/m² give 90.8, 454 and 1,362 tonnes. These are dimensional comparisons only. No thickness or dose qualification follows. This check does not protect all of the wheel, docking trajectories, external equipment or personnel servicing the aft plant from scattering and penetration streaming.

Require a local blanket and component shielding study independent of the station disk. Before crew credit, establish the neutron and photon source spectra, angular distribution, shutdown activation, penetrations, remote handling exposure and transport to every occupied receptor. The prior space-radiation shielding run has a different source. No reactor transport was run here. [IAEA fusion systems](https://www-pub.iaea.org/MTCD/publications/PDF/TE-2076web.pdf) and [ITER remote handling](https://www.iter.org/machine/supporting-systems/remote-handling) motivate these checks.

Two 20 m long, 7.2 m diameter replaceable envelopes centered 4.6 m either side of axis fit inside the original 30 × 20 m plant cylinder. An extraction radius of 3.9 m leaves 1.5 m at the outer cylinder and 1.4 m between paths. Withdrawal lanes extend aft 30 m through the central opening. Remote tooling, shielded casks, structural loads, access closures, coolant isolation and final transfer to a carrier remain unplaced. These are space reservations. No claim that fusion hardware fits inside them.

Track replaceable modules by accumulated full-power exposure, thermal cycles, insulation degradation and inspection results. Keep an isolated return path for activated units. No credible lifetime in years follows without fluence limits and service data. The 7G middle panel proxy adds 297 t for expanded cold faces, 92.4 t for hot faces and about 51.8 t for the larger disk. This roughly 441 t increase excludes plant machinery, bracing and service equipment.

## Review gate

Prioritize resolution of Deck H placement and measured minimum stable power. Then run a coupled outage with a lost cold bank and one core unavailable, including cooling auxiliaries, passive shutdown loads and observation custody. Keep the drawing provisional until these pass.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v3.0__2026-12-14.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.0__2026-12-14.md) · [Analysis](../tools/ORION__ANALYSIS__HELIOS_9__v1.0__2026-12-14.py) · [Tests](../tests/ORION__TEST__HELIOS_9__v1.0__2026-12-14.py)

Run from repository root with Python and Node. Optional UI checks use Python Playwright and ORION_7P_BROWSER set to Chromium.

```sh
python tools/ORION__ANALYSIS__HELIOS_9__v1.0__2026-12-14.py
python tests/ORION__TEST__HELIOS_9__v1.0__2026-12-14.py
```
