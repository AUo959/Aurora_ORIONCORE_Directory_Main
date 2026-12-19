# Orion 9Q | Rotating utility interface

[9P baseline #313](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/313) at 2ddbdc2024a7caa7bc9f9fa1522c7578cd0de264 · [Interactive screen](ORION__MODEL__ROTATING_UTILITIES__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__ROTATING_UTILITIES__v1.0__2026-12-19.py) · [Data](../catalog/ORION__RESULTS__ROTATING_UTILITIES__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__ROTATING_UTILITIES__v1.0__2026-12-19.py)

**Keep routine water, air and coolant loops on the rotor.** Carry electrical energy and information across two end faces. Move replacement material through Meridian in sealed loads. Advance a segmented rotating radiator to a view and clearance study. Preserve fixed-side heat rejection capacity pending that review. The common bearing and external power supply still limit independence.

## Section reservations

Station coordinate x runs along the fixed spine. Use the [9G](ORION__REPORT__MERIDIAN_HUB__v1.0__2026-12-17.md) bore radius 8.5 m and outer radius 10 m. The [9L](ORION__REPORT__STATION_INTEGRATION__v1.0__2026-12-18.md) capture envelope starts at radius 10.8 m. Leave the 0.8 m radial gap and 0.6 m axial table margin untouched. Neither represents a service aisle.

| Interface | Proposed placement | Maintenance and fault boundary |
|---|---|---|
| Load support | Retain the two bearing stations near x = ±4 m. Reserve radial guidance and axial thrust restraint with thermal expansion accommodation. | Structural supports carry loads independently of utility cartridges. Verify a secondary restraint and bearing replacement method before maintenance credit. |
| Power A and B | Study opposing annular faces just outboard of x = ±5 m, radii 8.7–9.8 m. Each gross face offers 63.93 m² before mounting structure. | Place converters on each side of each gap. Feed separately protected wheel buses with a normally isolated tie. Remove stator segments from the fixed side. Rotor service requires restrained motion and isolation. |
| Data | Separate shielded optical tracks with overlapping heads and independent clocks on both faces. | Validate handover every revolution. On loss of both paths stop new transfers, retain local control and buffer operational telemetry. Do not route life support through simulation compute. |
| Thermal | Route two isolated pumped loops around the exterior band with alternating panel sectors and sectional valves. | Each room needs access to both loops through isolated heat exchangers. A shared header is tested as a failure, not credited redundancy. |
| Material | Local clean and dirty stores beside W0 and W4, with independent sector feeds. | Move sealed water packs, cartridges and consumables through checked freight windows. Return waste separately. Keep the rescue path available. |

The face envelope is a reservation only. Actual hub extensions, flange, fasteners, runout, electromagnetic clearance, data apertures, containment and removal paths need a common section. Do not treat the gross area as winding area. NASA's [rotary transformer study](https://ntrs.nasa.gov/api/citations/19740075854/downloads/19740075854.pdf#page=117) motivates noncontact coupling and charging conversion losses. No source establishes these ratings on Orion.

## Rotation and transport

At 2 rpm one revolution takes 30 seconds. Relative speed at the 9.25 m mean face is 1.94 m/s. The 67.07 m rim travels at 14.05 m/s. Each tonne concentrated at the rim adds 98.7 kJ of spin energy. A single uncompensated tonne adds a rotating 2.94 kN force amplitude. Pair tank withdrawals and monitor imbalance. Bearing loads require the complete mass tensor, dynamic displacement and fault torque.

Reserve segmented motor drives and independent speed pickups. Trim spin against drag and Meridian exchange torque. Track equal and opposite angular momentum on the station and resolve attitude compensation before crediting start or stop. A transfer hold does not command a wheel stop. A bearing fault invalidates both coupling clearances in this conservative trial.

Retain the [9C release checks](ORION__REPORT__STATION_CIRCULATION__v1.0__2026-12-17.md) and [9K reservation](ORION__REPORT__MERIDIAN_NETWORK__v1.0__2026-12-18.md). The trial assumes clamp, alignment, pressure and opposite door confirmed, synchronization unavailable on bearing fault. Require data, adequate power and cooling before requesting a checked one-hour provisions slot with both lanes available. A booking confers no payload rating, crew motion or rescue success. The 60-person wheel needs 864 L of routine makeup and 1,116 kg dry food over 30 days under 9P assumptions. Preposition supplies before isolation. Full electrolysis feed, dirty holding and reserve requirements remain separate under [9O](ORION__REPORT__WATER_AND_FOOD__v1.0__2026-12-19.md).

## Power and heat ledger

Model 250, 500 and 1,000 kW as hypothetical wheel loads **already included** in the 7Z reference. Each proposed path delivers up to 600 kW. Input equals delivered power divided by efficiency. Add only conversion loss to the two-pair watch and conservatively retain the full fixed rejection calculation without subtracting local rejection. Do not sum the two independent capacity screens into a station heat total. Loss is divided equally between rotor and stator for local sizing. At 500 kW and 96% the station adds 20.83 kW and retains 43.58 kW allocation margin. Any additional pump, converter standby or heat pump load must fit separately.

Use the 7P emissivity and Stefan–Boltzmann constant via 9P. Take 65% of the cylindrical 8 m band as exposed emitting area. Test net flux 0.9σT⁴ less 80 or 180 W/m² absorbed. Thermal demand includes the full selected electrical load, half the actual conversion loss and 7.2 kW from 60 people. Net radiating area is 2,191 m². The 300 K trial needs a heat source warmer than the radiator. The 22 °C cabin alone cannot supply that gradient. Separate low-temperature loops or powered lift need their own analysis. Higher temperatures are sensitivity cases.

| Condition at 96%, 300 K, 80 W/m² unless stated | Finding |
|---|---|
| 500 kW, either path removed | Surviving feed carries demand. 1,553 m² required and 213 kW local heat margin. |
| 500 kW, half area | 152 kW rejection deficit. |
| 500 kW, all panels, 180 W/m² | About 6 kW deficit. |
| 250 kW, one feed and half area | About 103 kW local margin. An essential-load manifest is required before relying on this reduction. |
| 1,000 kW, one path | 400 kW electrical deficit before heat limits. |
| Both feeds lost at 500 kW | Two hours requires 1,389 kWh nameplate at 80% usable fraction and 90% delivery efficiency. No installed battery credit. |
| Both data links lost | Power can remain available. New transfers are held. |

The combined check requires transfer eligibility, the 9P process and equal-store water checks for 60 wheel and 42 fixed occupants, and the watch screen. A single room fault removes W0. Power paths here can cross-feed both rooms, a proposal distinct from the 9P branch fault. Data is counted per energized path. Battery sizing assumes continued cooling and excludes battery losses from heat balance. A missing link or held journey cannot establish loss of habitat. No failure frequencies, transient ride-through, autonomous endurance or operational approval follow.

## Next test

Map the band against shielding, docking, hot surfaces and solar incidence over a full rotation. Resolve coolant temperatures and pump or lift demand, then measure the actual essential electrical load. Section the hub through both end faces with shaft motion and cartridge withdrawal envelopes. Keep rotating radiator panels out of the certified thermal budget until those checks close.

Run `python tools/ORION__ANALYSIS__ROTATING_UTILITIES__v1.0__2026-12-19.py` and `python tests/ORION__TEST__ROTATING_UTILITIES__v1.0__2026-12-19.py`. Offline fixtures only. No canon promotion, deployment or actor decisions.
