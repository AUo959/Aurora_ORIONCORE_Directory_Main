# Orion 7Q | Where does the gigawatt go?

14 December 2026 · Offline reconstruction on 7P 0af65a49ee50c75b6ec847ed0b183466d98d71d1

**No documented consumer closes the gap.** The working watch draws 17.994 MW. A deliberately overlapping trial reaches 25.555 MW. The 1.2 GW figure remains an installed rating with its physical basis unresolved. A generator at partial output has no obligation to dispose of the difference between capacity and actual generation. The demanding question is whether the plant can operate at that low a fraction of its rating.

[Interactive station v2.0](ORION__MODEL__STATION_3D__v2.0__2026-12-14.html) · [Numerical results](../catalog/ORION__RESULTS__ENERGY_DEMAND__v1.0__2026-12-14.json) · [7P plant study](ORION__REPORT__HELIOS_9__v1.0__2026-12-14.md)

## Begin at the Observatory

The [station register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L616) establishes sensory synthesis, variable scale and gravity. The [status report](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/SIMULATION_STATUS_REPORT.md#L235) explicitly leaves power requirements unmodeled. Neither document meters the field.

The [7H split](ORION__REPORT__STATION_3D__v1.2__2026-12-13.md) allocates 600 kW for rendering and 240 kW for gallery instruments. Add the 7L standby allowance of 2 kW. That gives 842 kW for the presentation chain or 18.608 MWh per station day at continuous demand. The simulation, storage and crew support enable observation as well. Adding their entire cost to this figure and then again to the station total would count the same loads twice.

[7N](ORION__REPORT__OBSERVATORY_PHYSICS__v1.0__2026-12-14.md) estimates 148.51 million spatial samples for a one-arcminute spherical view versus 50.33 million in the twelve-panel comparison. The shell trial multiplies only the active 840 kW by 2.951 and retains standby once. This adds 1.639 MW. It is a deliberately simple workload proxy. One spherical image and twelve distinct views differ in angular information. Neither emitter efficiency, luminance, depth synthesis nor scene complexity follows from pixel count. No maximum on full immersion can be inferred.

For scale, assigning the entire 1,182.006 MW gap to the shell would imply about 26.1 kW of extra electrical input per square metre across all 45,239 m². Assigning it to computation instead requires over 9,456 additional 125 kW cabinet equivalents before auxiliaries. Neither matches the drawn installation. No separate gravity wattage was recovered. An already rotating mass stores energy. Sustaining it depends on losses and changing its speed depends on inertia and elapsed time. The unknown mechanism at the stationary dais has no defensible wattage available.

## Reference ledger

The [legacy readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L17-L28) supplies the early 18 MW allocation, 24 MW peak and 4.2 MW supplemental solar rating. Its [source tier](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/README.md#L3-L15) is legacy. Use the six non-compute lines as simultaneous reservations and substitute the 7L equipment ledger for the seventh. No solar credit, diversity discount or implicit spare capacity.

| Service | MW | MWh per 22.1 h |
|---|---:|---:|
| Life support | 3.200 | 70.720 |
| Computing, AI and presentation | 4.094 | 90.4774 |
| Manufacturing | 2.400 | 53.040 |
| Communications | 1.900 | 41.990 |
| Maneuvering | 0.800 | 17.680 |
| Research labs | 2.800 | 61.880 |
| Operations | 2.800 | 61.880 |
| **Total** | **17.994** | **397.6674** |

The computing line comprises 1.500 MW across twelve active cabinets, 0.350 MW room services, 0.002 MW journal, 0.400 MW vaults, 1.000 MW other AI and 0.842 MW presentation. Only 6 kW remains under the original 4.1 MW line. This is a reconstructed allocation. No dispatch telemetry or sustained full-load behavior was recovered.

## Test the alternatives without inventing customers

Open the model and change Demand, then switch **Online bank pairs** between two and three. The 7Q panel uses the fixed reference bus and borrows the live 7P efficiency, heat split, temperature, width and bank controls. The 7P rating selector and Core controls remain independent. A thermal pass cannot authorize the trial.

The model uses 240 intervals of 331.5 s. Each stress starts at the first interval. A partial interval divides exactly at event end. It integrates excess heat separately on both loops, allows unused capacity to remove prior accumulated heat and forbids banking cooling before a peak. No installed thermal buffer is assumed. A positive buffer requirement fails uninterrupted operation even if the heat could be removed before day end.

| Trial | Peak MW | Day MWh | Two pairs, peak cold / hot storage required in MWh thermal | Three pairs |
|---|---:|---:|---:|---|
| Ordinary watch | 17.994 | 397.67 | 0 / 0 | Pass |
| Shell proxy, 8 h | 19.633 | 410.78 | 13.33 / 0 | Pass |
| Sixteen cabinets, 8 h | 18.494 | 401.67 | 2.86 / 0 | Pass |
| Manufacturing doubled, 8 h | 20.394 | 416.87 | 20.34 / 0 | Pass |
| All five shuttles charging, 2 h | 21.016 | 403.71 | 1.08 / 0 | Pass |
| 24 MW, 1 h | 24.000 | 403.67 | 6.69 / 0.41 | Pass |
| Four increases overlapping | 25.555 | 440.02 | 41.52 / 5.02 | Pass |
| 1.2 GW locally, 60 s | 1,200 | 417.37 | 22.65 / 26.47 | Fail |

The overlap combines the three eight-hour trials and the first two hours of charging. All increments are additive. Peak exceeds the earlier 24 MW limit by 1.555 MW. The shell and additional cabinet trials also exceed the computing allocation. The combined heat maximum occurs at the end of cold overload and at the end of hot overload respectively. The 60-second pulse alone leaves 17.84 MWh of accumulated cold-side heat after the rest of the day at the two-pair reference setting. The viewer reports peak event deficits. Full-day residuals appear in the single-case results.

### Fleet and the constellation

The [CloudBank fleet records](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet) give backup banks of 720, 1,200, 960, 1,440 and 1,120 kWh respectively for Helios, Liora, Archimedes, Pioneer and Lacewing. The total is 5.44 MWh. Replacing the entire amount over two hours at 90% efficiency takes 3.022 MW at the station bus. All charging losses are assigned to Orion. The fleets’ onboard generators, drones, probes and Constancy are not assumed to draw their rated power from Orion. No all-vessel shore-power service or simultaneous berth assignment is established.

For incremental output X, conversion loss is X(1/η − 1). The cold path receives the local fraction of X plus 10% of conversion loss. The hot path receives the other 90% of loss. With 40% efficiency and two pairs, spare capacity supports **0.189 MW locally, 0.871 MW into a 90% charger, or 1.452 MW into a perfect export link**. These are alternatives. At the charging limit the five-shuttle refill needs at least 6.94 hours. Three pairs permit 9.281 MW locally or 17.551 MW of ideal export. No receiver, cable, beam equipment or export schedule was located in the reviewed station sources. Even lossless export of the full surplus leaves 1,800 MW of plant losses at 40% conversion. The 100% setting is an arithmetic boundary only.

## A useful recovery from the archives

The same readout lists **12.8 MWh at 98% typical charge**. Allow a proposed 20% floor and 90% delivery efficiency. Usable output is 8.9856 MWh, approximately 30 minutes of the reference bus with all generation lost. The 7P trip requires 0.824725 MWh delivered and up to 8.997 MW. If the station reserve can actually deliver that power, its state of charge would fall from 98% to 90.84%. Restoring it at 90% charge efficiency needs 1.018 MWh from the bus, at least 1.17 hours at the two-pair thermal charging limit. That limit ignores the legacy electrical cap. A strict 18 MW cap leaves only 6 kW, extending recharge to about 170 hours unless loads are shifted. No transfer switch, battery qualification, state of health or installed converter is credited.

The same reserve can cover only 27.4 seconds of the 1,182.006 MW gap even with a hypothetical unrestricted discharge rate. Starting at 98% also leaves just 0.256 MWh of charging space. A full minute of excess output supplies 19.700 MWh. Storage alone cannot explain repeated pulses without a much larger store and a destination for discharge. The station reserve and gallery emergency pack may overlap. Do not add their capacities.

## Disposition

1. **Most defensible:** carry 1.2 GW as an unresolved installed rating. The [register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L239-L245) gives capacity. The 7P thermal interpretation would still yield 480 MW electric at 40%. Neither describes measured customer demand.
2. **Possible but unverified:** exceptional operation, a larger historical design, a different plant boundary or alternate specification lineage. No project record reviewed connects an expansion, curtailment event or external facility to this gap. Assign no probabilities without evidence.
3. **Fail under current assumptions:** continuous gigawatt use or export, and a one-minute local full-rated pulse without additional buffers. The calculations do not rule out unknown technology.

**Next test.** Trace one observation interval from the reactor output bus through the storage converter, Core, shell emitters and both coolant returns. Resolve rating units, minimum stable output, actual transient capability and the battery's distribution path. The first useful operations comparison is staggered factory and research demand during a core outage. Keep life support and observation custody fixed. Do not enlarge Orion around an unobserved consumer.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v3.1__2026-12-14.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.1__2026-12-14.md) · [Analysis](../tools/ORION__ANALYSIS__ENERGY_DEMAND__v1.0__2026-12-14.py) · [Tests](../tests/ORION__TEST__ENERGY_DEMAND__v1.0__2026-12-14.py)

Run from the repository root with Python and Node. The offline analysis imports the 7P cooling and interruption functions. Set ORION_7Q_BROWSER to Chromium with Python Playwright to include UI checks. All activity profiles are synthetic fixtures. No live services, crew sessions, control actions or canonical changes.

```sh
python tools/ORION__ANALYSIS__ENERGY_DEMAND__v1.0__2026-12-14.py
python tests/ORION__TEST__ENERGY_DEMAND__v1.0__2026-12-14.py
```
