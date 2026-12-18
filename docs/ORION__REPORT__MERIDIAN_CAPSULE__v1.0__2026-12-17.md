# Meridian 9F · Cabin design review

[Arrangement viewer](ORION__MODEL__MERIDIAN_CAPSULE__v1.0__2026-12-17.html) · [Calculations](../tools/ORION__ANALYSIS__MERIDIAN_CAPSULE__v1.0__2026-12-17.py) · [Results](../catalog/ORION__RESULTS__MERIDIAN_CAPSULE__v1.0__2026-12-17.json) · [Tests](../tests/ORION__TEST__MERIDIAN_CAPSULE__v1.0__2026-12-17.py)

Based on #302 at 56b9716691d0a29e93dc5145ca174f023bcc3577. Concept screen only. Retain six passenger places for traffic studies. Hold mechanical integration and rescue qualification.

## Fleet inheritance

[Helios](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-01_HELIOS_TECHNICAL.md#L49) and [Pioneer](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-04_PIONEER_TECHNICAL.md) identify a standard Orion 1.2 m collar. Pioneer also describes magnetic capture and orientation matching. Borrow alignment conventions if compatible. A captive guideway needs mechanical retention. [Archimedes](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-03_ARCHIMEDES_TECHNICAL.md#L514) lists scrubber cartridges. Check interface and flow before considering common spares. [Constancy](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORF-01_CONSTANCY_TECHNICAL.md#L36) documents closed-loop support at ship scale. The [Wayfarer study](ORION__REPORT__WAYFARER_RESCUE__v1.0__2026-12-12.md) suggests independent refuges. No verified interchangeable escape module or rescue hatch surfaced in this fleet pass.

## Envelope and passenger experience

Orient the cylinder parallel to the station axis. Hold its floor toward the rim. Reserve 3.2 m outer diameter, 3.0 m clear bore and 3.6 m interior length. The 100 mm radial allowance includes all lining and structure and is unverified. End closures, suspension, drive and service packs need additional space. A floor 1 m below centre has 2.236 m chord. Two 0.6 m seat zones leave a nominal 1 m aisle on a 2.2 m deck. Feet, restraints and mobility-device turning space are untested. Fold seats for a secured mobility device and reduce capacity pending a mock-up.

Use two opposing rows of three contoured seats, shoulder and lap restraint concepts, recessed grips and soft edge lighting. A matte light hull with a dark guideway band and amber capture marks keeps the silhouette legible. Raised lettering and tactile direction marks supplement lights. Passengers can feel support fade from about 0.30 g to 0.009 g before matching. Reversing direction reverses the lateral load. Keep loose items restrained. The end display distinguishes destination, motion, capture and verified release.

Medical layout replaces four seats with an axial 2.1 × 0.8 m litter and two attendants. Assume an occupied cross-section of 0.8 × 1 m. Its 1.281 m diagonal exceeds even a fully clear 1.2 m circle. Propose a 1.3 m square clear end opening for horizontal transfer on a height-matched support. The centered sill stands 0.35 m above the deck. A level boarding bridge or different door is needed for routine accessible entry. Demonstrate end-on alignment with the parallel rescue vehicle before crediting this path. The eight-place rescue arrangement assumes ambulatory survivors. A litter changes the 9E trip count.

## Drive, integration and service

At 2 rpm and 0.5 m/s² inward acceleration allow 3.44 kN per moving tonne at the rim before losses. The ideal outward effective potential drop is 0.0274 kWh per tonne. This excludes rotation drive exchange, losses and capture. Size independent brakes for arrest and sustained holding separately. At the 2 m hub radius only 0.4 m remains to the axis. This is not bearing clearance. A full swept-volume study must include the opposite capsule, collars, guide, winch and rescue access.

Before release check the 9C interlocks and reserve availability. Provide replaceable isolated service packs accessible at the rim. Proposed maintenance includes seal leak checks, restraint and brake inspection, battery capacity tests, scrubber breakthrough checks and thermal store reset. Quarantine after a hard capture pending inspection. No service intervals established.

## Endurance sensitivity

Use awake rates in [crew life](../catalog/crew_life_model.json), 35 g oxygen and 40 g CO₂ per person-hour. Trial usable inventories are 420 g oxygen and 480 g CO₂ uptake. Assume 1.2 kWh usable battery, 600 W constant load, 2 kWh usable thermal absorption, 120 W per occupant and no heat rejection. Elevated multiplies human rates by 1.5. Divide each capacity by its load. Compare the minimum with the 9E 1,904-second two-trip retry. An hour is a screening threshold only.

| Occupants | Nominal minutes | Elevated minutes |
|---|---:|---:|
| Six | 90.9 | 71.4 |
| Three | 120.0 | 105.3 |
| Eight | 76.9 | 58.8 |

At elevated rescue load an hour requires 2.04 kWh thermal absorption and consumes the entire assumed gas budgets. Increasing heat storage alone provides no gas margin. Test real transfer loads, medical equipment, humidity, airflow, leakage, pressure, heat rates, reserve aging and failed components. These inventories cannot establish breathable conditions or survival. No deployment or canon changes.
