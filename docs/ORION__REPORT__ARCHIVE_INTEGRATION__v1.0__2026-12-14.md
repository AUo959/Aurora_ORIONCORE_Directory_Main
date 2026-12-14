# Orion 7K | Can the Observatory keep working during archive recovery?

14 December 2026 · Offline L1 design study · Based on 7J e5126eb3f46210ea799ce75cac77b0edee5bcbf1

**Local isolation passes the proposed resource and journal tests. Trunk loss interrupts both archives.** Observatory staff still need to establish whether a single durable copy is acceptable during an outage. The study preserves 600 kW for rendering and 240 kW for the gallery presentation and instrumentation. It does not measure actual acquisition or computation throughput.

[Interactive station v1.4](ORION__MODEL__STATION_3D__v1.4__2026-12-14.html) · [Results](../catalog/ORION__RESULTS__ARCHIVE_INTEGRATION__v1.0__2026-12-14.json) · [7J](ORION__REPORT__CONTINUITY__v1.0__2026-12-14.md)

## Physical layout

Open the HTML locally. Vaults shows the Core, access lanes and both sites. Select Overview for station context, Spine for the aft plant and banks, and Core for the four unoccupied positions. Select A or B under Isolation, then trunk. Restore defaults before testing Original 14 or reducing the bank length. The observation budget and geometric clearance checks are separate.

| Reservation | Station coordinates in metres |
|---|---|
| A | x −27.5 to −18, y 8.5 to 11.5, z 2 to 6 |
| B | x −18 to −9, y −11.5 to −8.5, z 2 to 6 |
| Access shafts | Each centered on its vault x, z 4, from y ±3 to ±8.5 |
| Service tracks | y ±3.5, z 2.30 power, 2.55 coolant, 2.80 fiber. Each turns outward at the vault center x. |

Each five-cabinet row has 1.5 m end margins and 1.4 m aisles. The upper pod uses the crew lane and the lower uses the service lane. Keep both ports flush with the deck boundary. Carry replaceable modules through the shafts. The lanes are 2 m wide and 3 m high. A 2.2 m cabinet needs an orientation check at the 2 m square shaft opening. Verify assembly and extraction turns separately.

Both rooms lie aft of the rotating hub with at least 4 m axial clearance, clear of the forward arena, refuge bypass and watch lobby. At the reference dock plane the aft room is 11.2 m beyond the forward dock strut face. The expanded hulls begin at radius 20 m against a maximum pod radius of 12.97 m. These checks cover clear boxes without wall buildup. Existing 16 m shield outline still misses its wheel target by 0.53 m.

Power and cooling terminate at separate proposed interfaces at x −45. Fiber runs forward to the Core boundary region at x 12.5. Branches run outside the deck boxes and within the stationary bore at the hub. The fixed trunk remains a common failure zone. Track widths are schematic. Connections into the Core, upstream switchgear, twin coolant pipes, return paths to heat exchangers, pressure seals and truss penetrations remain unresolved. No demonstrated independence beyond the modeled interfaces.

## Mass and heat

Two 108 m³ rooms and two 22 m³ shafts add **260 m³**, bringing the one-band trial to 19,301 m³ against the early 18,500 m³ figure. The 388 m² envelope proxy counts two 150 m² boxes and two 44 m² shaft sides without opening deductions. Applying the 7G pressure package range gives 27.16–85.36 t, central 46.56 t. Add 8.4 t net cabinet mass for **54.96 t** central increase over 7H. Partial subtotal including mission equipment is approximately **7,555 t**. It excludes major plant and inventory, local supports, service runs and additional shielding.

| Trial | Computing kW | Station heat MW | Remaining rejection with one bank lost, MW |
|---|---:|---:|---:|
| 14 active, both sites | 4,340 | 18.24 | 0.662 |
| 12 active, both sites | 4,090 | 17.99 | 0.912 |
| 12 active, one site isolated | 3,890 | 17.79 | 1.112 |
| 12 active, both sites, 90 m banks | 4,090 | 17.99 | −1.788 |

The 4.1 MW cap binds first at 105 m. Twelve active cabinets give 96 TB gross memory and 1.85 MW in the Core room. Allow 46.25 kg/s there and 5 kg/s per vault at 10 K rise and 4 kJ/kg/K. Four cabinets remain installed in standby. The 350 kW auxiliary allowance must absorb all additional losses or the 10 kW residual can disappear. Hold other station loads at 13.9 MW and reuse the conditional 7G 300 K rejection model. Isolation assumes the affected site powers down. Continuing to power an isolated site retains the two-site heat load. No heat transient was simulated.

## One interrupted watch

The [analysis](../tools/ORION__ANALYSIS__ARCHIVE_INTEGRATION__v1.0__2026-12-14.py) exercises synthetic numbered journal ranges over 240 equal steps. At steps 61–120 remove one site, then restore it with its earlier contents. Each 331.5 s step generates 79.25/240 TB. Each site receives a proposed independent 64 Gbit/s usable path. New writes take priority. Remaining bandwidth copies whole missing ranges from the survivor. The source must sustain simultaneous reads and writes.

| Fault | Accepted | Held | Missing at peak | End |
|---|---:|---:|---:|---|
| A or B | 240 | 0 | 60 | Both current after ten recovery steps |
| Shared trunk | 180 | 60 | 0 acknowledged ranges | Both agree only on accepted ranges |

Held steps are unrecorded opportunities. No missing observations are reconstructed. Separate static cases isolate each local power, cooling or fiber interface. Loss of Core or gallery also fails the observation screen. This is a workload fixture without live crew, Observatory hardware or GUMAS execution.

**Complete replacement is different.** For 14.265 PB of history, 64 Gbit/s less 7.969 Gbit/s incoming gives 25.6 station days versus 706.2 at 10 Gbit/s. This assumes continuous streaming and sufficient source capacity. Keeping every old record plus 25.6 days of writes would use 16.294 PB, exceeding the 16 PB operating allowance. A rolling window therefore needs safe reclamation of about 0.294 PB or extra headroom. Protect all referenced ancestors. A failed vault may also need physical replacement before the clock starts.

## Decision for the next pass

Have Observatory operations define the allowed single-copy interval and the response to an unwritable archive. Have station engineering compare a protected second trunk against a local acquisition buffer, including the service mass, heat, isolation boundaries and time to drain accumulated writes. Neither is installed by this study.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.5__2026-12-14.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.5__2026-12-14.md) · [Tests](../tests/ORION__TEST__ARCHIVE_INTEGRATION__v1.0__2026-12-14.py)

Run from the repository root with Python 3. Set ORION_7K_BROWSER to a Chromium executable with Python Playwright installed for interactive checks.

```sh
python tools/ORION__ANALYSIS__ARCHIVE_INTEGRATION__v1.0__2026-12-14.py
python tests/ORION__TEST__ARCHIVE_INTEGRATION__v1.0__2026-12-14.py
```
