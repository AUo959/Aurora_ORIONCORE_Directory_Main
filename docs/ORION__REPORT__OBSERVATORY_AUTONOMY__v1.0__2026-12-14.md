# Orion 7L | What can the Observatory do alone?

14 December 2026 · Offline engineering study on 7K 83959af2bd8285eb7fdebaeb1678bab96272af2a

**Keep the chamber useful for reviewing the last verified observation. Keep authority to advance the simulation at Core.** Either proposed service route can support a full feed in the arithmetic trial. Loss of both routes leaves at most 100 minutes of equipment operation under the assumed thermal conditions. Loss of a habitable room ends staffed use immediately.

[Interactive gallery v1.5](ORION__MODEL__STATION_3D__v1.5__2026-12-14.html) · [Results](../catalog/ORION__RESULTS__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.json) · [7K integration](ORION__REPORT__ARCHIVE_INTEGRATION__v1.0__2026-12-14.md)

## Evidence and limits

The [purpose ruling](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md) places GUMAS at the center of the station mission. The [station overview](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_STATION_OVERVIEW__v1.1.md) describes the Observatory as the chamber for operating L2. Its minimum command listing does not specify a gallery shift. The [runbook](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_OPERATIONS_RUNBOOK__v1.1.md) requires handoff of mode, health, incidents, communications windows and alerts. The new equipment, power levels and staffing rule below are proposals.

Open the downloaded HTML in a browser. Choose **Both tubes lost** and move elapsed time from 99 to 100 minutes. Select **Core offline** to see how that differs. Reset and isolate **trunk** in the vault controls to test the pending journal. Elapsed time starts from a full reserve for each independent case. Changing cases does not simulate recharging.

The six bars come from the [7H seed-808 measurements](../catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json). The builder checks the turn sequence and pinned digest before embedding them. This tests source consistency at build time. Runtime authentication, permission revocation and freshness detection are unresolved. The offline viewer never receives a live stream. Live eligible indicates only that modeled prerequisites pass. Amber means historical review. A blank trace means closed. Operational review would need persistent text with branch, last verified turn and data age. No new crew records are collected.

## Modes and coverage

| Loss in isolation | Result | Equipment limit |
|---|---|---:|
| One tube’s services | Other route carries view if full throughput is available | Station supplied |
| Core or both optical paths | Read-only history, no interpolation | Station supplied |
| Gallery power | Local review with station cooling | 180 min |
| Gallery cooling | Local heat store with station power | 111.1 min |
| Both tube service bundles | Battery and local heat store | 100 min |
| Invalid history during isolation, absent watch or unsafe room | Close review | Immediate |

Tube loss here means loss of utilities. A pressure breach, blocked egress or unsafe atmosphere overrides this trial. With both passages physically unusable, give no occupied endurance credit. Full-station blackout, coolant rupture, fire and evacuation need separate analysis. The apparatus could be available longer than the crew can safely remain.

For staffed use test **two simultaneous functions** with distinct qualified people. A watch operator identifies the view and retains custody. An engineering responder verifies available services and isolation, potentially from another station position. A single cross-trained person fails the simultaneous-role fixture. Two people with the same qualification also fail. This establishes a proposed functional floor only. Command, relief, medical, rescue, science and station-wide watch coverage remain additional dependencies. Operations and Command own the staffing decision. No actual roster assignments or independent crew sessions were used.

## What the layout must accommodate

The existing two 55 m tube spans run from x 30 to 85 m at y ±3 m. Route one optical feed down each centerline with schematic power and coolant tracks at z ±0.7 m. Reserve conduits in the wall during detailed design. Lines in the viewer indicate connectivity only. The service paths still share Core, the gallery and potentially upstream sources. This arrangement protects against one local interruption. It cannot restore writes through the aft archive trunk.

Reserve two 3 × 2 × 2 m service envelopes within the existing gallery at (90, ±4, 3) m. The farthest corner is at radius √41 ≈ 6.40 m within the 8 m radius, inside the 7.325 m inner edge of the illustrated optical panels. The nearest axial edge lies 3.5 m forward of the tube mouths. The bays consume 24 m³ of existing space. Optical occlusion, pressure closures, maintainability, vibration, structural reinforcement and actual packaging remain open. Install a single trial journal in the first vacated B-row position. Three positions remain empty.

The proposed 100 kWh battery at a trial 100 Wh/kg pack density adds 1 t. A separate 2 t thermal mass brings the incremental estimate to 3 t before tanks, insulation, electronics, wiring, racks and supports. Treat the 7K subtotal of 7,555 t as the prior reference. The resulting partial mass is about 7,558 t. No life-support water or shielding mass is counted twice.

## Power, thermal storage and link limits

The [7H display trial](ORION__REPORT__STATION_3D__v1.2__2026-12-13.md) requires 12 × 2048² × 24 × 60 = 72.478 Gbit/s. Each proposed 100 Gbit/s usable path can carry it alone. A 64 Gbit/s archive link would fall short. Neither compressed transport nor independent remote rendering receives credit. To make one tube sufficient, each branch must independently carry 240 kW gallery load plus 2 kW auxiliaries, and reject 242 kW, about 6.05 kg/s at 4 kJ/kg/K and 10 K rise. The 600 kW rendering allocation is assumed upstream. Moving that equipment into the gallery would invalidate this sizing.

Add 2 kW each for the Core journal and gallery standby systems. Normal shared load becomes 4,094 kW of 4,100. Station heat becomes 17.994 MW with about 908 kW remaining under the 7K one-bank-loss assumption. The interface holds this reservation during failures. Six kW is too little to assume unrestricted recharge. Even at 6 kW with perfect charging, replacing 80 kWh takes 13.3 hours. Scheduling, losses and heat-store reset remain to be priced.

Review sheds the main field. Assume 24 kW total for a local console, storage, controls and circulation. At 80% discharge and 90% conversion the battery delivers 72 kWh to the load. A 2,000 kg isolated store at 4 kJ/kg/K over 20 K accepts 160 MJ or 44.44 kWh. With power lost, conversion losses raise local dissipation to 26.67 kW. Both utilities lost therefore give 44.44 / 26.67 hours. Residual equipment heat, imperfect heat exchange and end-of-life capacity all reduce that optimistic ceiling. This is an energy balance without transient thermal validation.

## Buffering and recovery

One 8 TB device at 80% allocation holds 6.4 TB. At 79.25 TB per 240-step day, it holds 19 whole steps, or 104 min 58.5 s of step intervals. This applies only when Core can still produce candidate records. A gallery cache cannot replace a missing engine. The two endurance figures apply to different failures.

With the archive trunk down for 60 opportunities, the fixture stages 19 and holds 41. On restoration a 64 Gbit/s path transfers eight whole ranges per interval. Reserving one slot for incoming traffic leaves seven for backlog. The 19 drain in three intervals. An 8 Gbit/s path leaves no whole spare slot under this conservative scheduling rule. The fixture transfers numbered ranges only. It assumes no duplicate records, a functioning Core and a synchronized destination service. A pending range has no durable commit status. Resume requires verified parentage, ordered acknowledgement, replica reconciliation and governance approval. No authority to advance through uncommitted steps is inferred.

## Next decision

Test a real handover under shared service loss. Operations should set acceptable history age and review staffing. Engineering should trace the independent upstream feeds and validate the heat sink under residual load. Engine maintainers should define the stop and resume contract when a record lacks an acknowledgement. Until then the safest design assumption is to hold authoritative progression on archive loss.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.6__2026-12-14.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.6__2026-12-14.md) · [Analysis](../tools/ORION__ANALYSIS__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.py) · [Tests](../tests/ORION__TEST__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.py)

Run from repository root. Set ORION_7L_BROWSER to a Chromium executable and install Python Playwright for the optional UI test.

```sh
python tools/ORION__ANALYSIS__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.py
python tests/ORION__TEST__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.py
```
