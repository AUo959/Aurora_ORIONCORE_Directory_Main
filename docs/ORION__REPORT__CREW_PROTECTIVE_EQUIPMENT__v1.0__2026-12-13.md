# Orion 6D-10 | Protective equipment for ordinary work and emergencies

Research proposal on ae965449c6d8e5279f25d6307a777f093ae04281. Retain an ordinary uniform. Prototype a front/back emergency carrier and a removable seat canopy. Compare them with a flexible segmented wrap during movement. Keep refuge access primary. No crew assignment, procurement, installation or operational approval.

## Directional transport

Replay the optional equipment path of 6D-9 with Python 3.12 and geant4-pybind 0.1.3, standard data and FTFP_BERT_HP. Run in a fresh process per geometry. No vessel shell. This isolates garment response and cannot be multiplied by 6D-9 shelter reduction factors. The same 30–200 MeV truncated August 1972 proton fixture runs for 30,000 primaries per design and axis, seed 105, 720,000 histories. No heavy-ion, chronic, oblique or backscatter environment modeled beyond particles generated in the fixture.

The phantom retains the three 6D-9 tissue spheres. A fourth soft-tissue sphere of radius 5 cm centered at z = −28 cm samples the pelvic region. No bones or active marrow are modeled. Marrow conclusions require skeletal anatomy and marrow-specific scoring.

The archive stores mean MeV deposited per incident primary, sampling SE and positive histories. For each region sum the three means multiplied by projected areas 2800, 1680 and 960 cm² for +x, +y and +z entry. This assumes one particle/cm² from each direction, a sensitivity test only. The table shows 100 × (1 − equipped sum / bare sum). Positive values indicate less deposition, in percent.

| Layout | Shield kg | Brain | Lung | Liver | Pelvis |
|---|---:|---:|---:|---:|---:|
| Front/back vest | 6.016 | 1 | 39 | 46 | 3 |
| Short wrap | 6.016 | 1 | 32 | 32 | 0 |
| Extended wrap | 6.016 | 1 | 26 | 21 | 21 |
| Water laminate | 6.016 | 1 | 25 | 24 | 15 |
| Extended with seat panel | 6.016 | 22 | 24 | 20 | 12 |
| Segmented wrap | 6.016 | 1 | 24 | 28 | 24 |
| Light wrap | 1.504 | 1 | 5 | 12 | 7 |

The vest changes front-entry lung response from 0.613 ± 0.038 to 0.348 ± 0.029 MeV per primary. Side entry changes from 0.102 ± 0.015 to 0.106 ± 0.016. The seat layout changes overhead brain response from 1.796 ± 0.061 to 1.264 ± 0.053. These are one-SE estimates per run. Shared seeds correlate comparisons. Small differences, especially pelvic results with few hits, cannot establish a ranking. Replicate with independent seeds and plausible angular fields before selection.

## Construction hypotheses

* Retain the 6D-9 pair of 40 × 40 × 2 cm polyethylene inserts for the vest. A 40 cm tall wrap trades thickness for lateral coverage at 1.25 cm. Extending to 50 cm leaves 1 cm thickness around the 24 × 40 cm torso. Flat faces leave corner gaps.
* For the segmented version use five independently removable bands per face, 9.6 cm high at 10 cm pitch, with 4 mm clear joints. Thickness is 10.42 mm solid equivalent. Evaluate overlapping textile pockets and offset seams separately. Polyethylene at 0.94 g/cm³ is a mass surrogate. At an assumed 70% packing fraction, 10.42 mm becomes 14.88 mm before fabric. No qualified yarn, weave or bending radius is assumed.
* Hybrid panels sandwich 4.7 mm of water between two 2.5 mm polyethylene skins. Seals, valves, freeze tolerance, fouling and leak isolation are unresolved. The experiment gives no clear reason to accept that added complexity solely for attenuation.
* The seat combination moves 0.9024 kg out of the extended wrap into a 24 × 40 × 1 cm canopy, leaving 8.5 mm torso panels. A seat attachment avoids adding neck load. Compare a removable head insert only after mapping helmet motion, emergency release and visibility. No pressurized suit modification is proposed.
* Light panels are 2.5 mm solid equivalent. They cover the same nominal surface as the extended wrap. Low mass alone does not demonstrate comfort.

## Human factors and supply

[NASA CHARGE](https://humanresearchroadmap.nasa.gov/Tasks/task.aspx?i=2395) motivates a movement trial. [PERSEO](https://www.nasa.gov/blogs/stationreport/2017/11/07/iss-daily-summary-report-11-07-2017/) provides precedent for investigating wearable protection. Neither qualifies this equipment.

Run a voluntary crossover with ordinary clothing, light, vest and segmented kits. Counterbalance order and repeat reaching, seated restraint release, passage through a hatch, assisted transfer and rapid removal. Record aggregate task times and interference. Permit stops and private fatigue feedback. Any obstruction to emergency release disqualifies that configuration pending redesign. Keep clear of pressure seals, ventilation paths, service connectors and restraint anchors. Suit and vehicle owners must approve interface trials. No human testing occurred here.

At an assumed 25 W/m² reduction in heat loss over 0.64 m², cooling must account for 16 W or 115.2 kJ over two hours. This is a sensitivity calculation. No body temperature or endurance inferred. At an illustrative 0.5 m/s² translation, 6.016 kg adds 3.008 N of inertial force versus 0.752 N for light inserts. Test rotation, fatigue and snagging in the actual gravity regime.

Use the 6D-6/7 control grid reference freight allocation of 8 t/month via burden(design, config). For 24 passengers and two spare sets, 156.416 kg of inserts consumes 1.9552% of that allocation if shipped complete. Crew, covers, seat mounts and packaging are extra. At hypothetical 90% yield, the dry design requires 173.80 kg polymer input. Hybrid requires 86.90 kg polymer input and 78.208 kg dedicated water. Never debit drinking or fixed refuge stock twice. No local textile production or spare freight is established. Start with imported qualified inserts. Have the yard owner demonstrate feedstock traceability, panel fabrication, areal-density inspection, fire and off-gassing qualification, flex cycling and repair before assigning local supply. With freight stopped, only existing spares count.

## Reproduction

```sh
python tools/ORION__ANALYSIS__CREW_PROTECTIVE_EQUIPMENT__v1.0__2026-12-13.py
ORION_GEANT4_TESTS=1 python tests/ORION__TEST__CREW_PROTECTIVE_EQUIPMENT__v1.0__2026-12-13.py
```

The first command emits the grid archived in catalog/ORION__RESULTS__CREW_PROTECTIVE_EQUIPMENT__v1.0__2026-12-13.json. The live test repeats the seat overhead cell. Scope remains an offline fixture with no personal records, dose limits or L1 writes.
