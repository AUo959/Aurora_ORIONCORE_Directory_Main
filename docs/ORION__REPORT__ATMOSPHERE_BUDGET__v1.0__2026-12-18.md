# Orion 9N | Atmosphere and life support

Offline proposal on [9M](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/310) at 9daf8486c2862fe3e3dc06d80e85495744fa5114. [Interactive ledger](ORION__MODEL__ATMOSPHERE_BUDGET__v1.0__2026-12-18.html) · [Data](../catalog/ORION__RESULTS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.json) · [Analysis](../tools/ORION__ANALYSIS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py) · [Regression tests](../tests/ORION__TEST__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py)

**Reserve separate capacity for nitrogen makeup, metabolic oxygen and local CO₂ removal.** Keep the Observatory at operating pressure between voyages. Avoid using its air as the station emergency reservoir. A shared return could join volumes the pressure design needs to separate.

## Inventory and commissioning

The [early technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md) gives 101.3 kPa, 22 ± 2 °C, 45 ± 10% RH, Earth-like gas, triple scrubber redundancy, 98% water recovery and 140% oxygen production. The 3.2 MW life-support line lacks equipment allocations. The [life infrastructure account](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md) describes condensate recovery and hydroponic food supplementation. These records do not establish today's inventory, gas storage or crop exchange rates.

Use the [7V integration](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md) over the gross 60 m radius sphere under its hypothetical uniform 0.9 g. At 22 °C the dry reference is 1,081.8 t. Holding total pressure fixed and subtracting uniform water partial pressure gives 1,069.1 t dry gas plus 7.88 t vapour at 45% RH. The 78% and 21% dry mole fractions convert to approximately 806.5 t nitrogen and 248.0 t oxygen. Leave the remaining 1% composition open. At 80% free volume with uniform displacement, dry inventory falls to 855.3 t. No pressure credit for an unverified field transition.

The [7Z](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md) outside program adds 16,512.37 m³ as a gross proxy, equivalent to 19.74 t dry at reference conditions. The combined planning volume is 921,291 m³ before displacement, omitted links and residential revisions. The bridge and floor are already inside the sphere. A complete station gas total needs a compartment survey.

At 12 t per transfer the gross dry fraction alone requires at least 90 transfers or 24 lots of 45 t, each ceiling calculated independently. No tanks, tanker, delivery dates or source are credited. Require a commissioning manifest for buffer gas.

## Occupancy and processing

[NASA's exercise-day comparison](https://www.nasa.gov/ochmo-tb-004-carbon-dioxide-2/) supplies 0.82 kg O₂ and 1.04 kg CO₂ per person-day. The [older logistics case](ORION__REPORT__MATERIAL_ECONOMY__v1.0__2026-12-12.md) used 0.84 and 1.00 respectively. Preserve its 48-person sensitivity in the data. Each margin below uses the exercise-day rates for both demand and hypothetical plant rating. These cases are independent of the census.

| People | O₂ kg/day | CO₂ kg/day | Margin at 140% of 48 | Margin at 140% of 78 |
|---:|---:|---:|---:|---:|
|48|39.36|49.92|15.74|50.18|
|78|63.96|81.12|−8.86|25.58|
|102|83.64|106.08|−28.54|5.90|
|112|91.84|116.48|−36.74|−2.30|
|150|123.00|156.00|−67.90|−33.46|

At 102 people, three equal CO₂ trains with one unavailable would each need 53.04 kg/day installed removal capacity before peak and regeneration allowances. Test electrical and coolant independence. The historical redundancy wording does not establish that arrangement. A water-electrolysis trial at this load consumes 94.10 kg/day gross feed and yields 10.46 kg/day hydrogen alongside oxygen. Resolve hydrogen disposition, recovery losses and heat rejection before assigning net water makeup. Water recycling efficiency cannot establish oxygen closure. Give crops zero guaranteed capacity until day/night exchange, respiration, lighting outages and harvest cycles are measured.

## Physical layout and operations register

* Keep the immersive volume unobstructed. Provide distributed, serviceable supply and return slots outside the optical apertures at both occupied levels. Sample local CO₂ near the dais and walking surface. A chamber average hides stagnant pockets. The corrected floor at −52 m has a modeled static pressure of 101.85 kPa.
* Put recirculation fans, condensate collection and isolation dampers on the rotating side in each wheel sector. At 2 rpm the ideal isothermal radial pressure increase across 64.07–67.07 m is only 10.3 Pa. Rotation cannot guarantee fresh air distribution. Protect isolated sectors against shared return flow.
* At 22 °C the Magnus dew point spans 5.8–12.5 °C over 35–55% RH. Insulate cold penetrations and optical supports. Confine intentional condensation to accessible exchangers with liquid separation and monitored returns. Thermal bridges, field loss and fan outages need local tests.
* Keep buffer-gas banks separated across isolation boundaries. Include gas recovery before exterior lock venting. No routine internal pressure-matched doorway is charged a full vent cycle.

## Loss and replacement

Use [NASA Glenn sonic flow](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html) for a fixed circular opening to vacuum, discharge coefficient 0.7, gamma 1.4 and uniform dry reservoir. With initial mass divided by initial mass flow denoted τ and remaining pressure fraction q, the isothermal time is −τ ln q. Adiabatic time is 2τ(q^−[(γ−1)/(2γ)] − 1)/(γ−1). At q = 0.90 the warm case loses 10% of mass, the adiabatic case loses 1 − q^(1/γ). Reheat before assessing final refill in the latter.

| 100 mm diameter test opening | Adiabatic | Isothermal |
|---|---:|---:|
|18 m³ lock|1.25 s|1.73 s|
|120 m³ shelter|8.30 s|11.54 s|
|1,000 m³ sector|69.2 s|96.2 s|
|Gross sphere|17.39 h|24.17 h|

These are bulk pressure comparisons. They exclude crack growth, jets, door dynamics and connected air paths. No survival interval follows. The warm sphere case alone needs 108.2 t dry makeup. Keep full-chamber recovery a separate logistics event.

A trial 90-day stock covers 0.1% annual chamber dry leakage prorated to 263.6 kg, 100 external 18 m³ cycles at 95% recovery costing 106.3 kg and one 1,000 m³ sector refill costing 1,181.7 kg. Total 1,551.6 kg dry including 1,170.5 kg nitrogen and 360.0 kg oxygen. Without lock recovery the cycles alone cost 2,127 kg. Excludes storage residuals, other leakage, humidity restoration and metabolic backup. No claim this stock exists.

## Isolated refuge

Use the five [9M](ORION__REPORT__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.md) candidate locations without assigning occupants. The lower collar and walking floor still lack demonstrated refuge access. A 120 m³ fixture with 12 people over 24 h calls for 9.84 kg O₂, 12.48 kg CO₂ removal, 24 kg moisture handling and 34.56 kWh metabolic heat removal. The latter two use illustrative 2 kg/person-day and 120 W/person assumptions. Heat is a total allowance, not electrical draw. Avoid double counting latent heat.

Without scrubbing, perfect mixing at constant temperature yields a rise from 100 to 400 Pa CO₂ in 74.5 minutes. This is an instantaneous comparison, distinct from NASA's one-hour average criterion. No qualified duration follows without independent energy, airflow, cooling, waste handling, storage and rescue testing. Use synthetic loads only.

## Review handoff

Engineering should recover rated kg/day, regeneration cycles and common utilities. Logistics should locate nitrogen inventory and verify transfer packaging. Facilities should measure net volumes and place independent shelter equipment. Next test a 24-hour utility outage with one train down and a watch change. No live actions, human assignments or canon promotion.

Run `python tools/ORION__ANALYSIS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py` then `python tests/ORION__TEST__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py` from repository root.
