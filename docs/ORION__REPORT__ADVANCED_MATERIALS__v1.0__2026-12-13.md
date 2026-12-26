# Orion 6D-11 | Materials for crew equipment and cabin panels

Research proposal based on 68787cc042de79078637c4ec1f43619afdb755c1. Start with a replaceable ultra-high-molecular-weight polyethylene (UHMWPE) textile and film insert. Keep capture layers in removable test panels. Test short paths to cooling contacts before specifying a heat spreader. No approval for wear, pressure retention, structural loads, procurement or canon.

## Material family

1. **Flexible inserts.** Test woven UHMWPE with film backing in individually replaceable pockets against the solid polyethylene (PE) control. [NASA material precedent](https://ntrs.nasa.gov/api/citations/20240004639/downloads/Habitats%20Jamboree%20Poster%202024.pdf) supports evaluating fiber and film. PE chemistry is the transport proxy. No bonus for strength, alignment or molecular weight. At 70% solid packing, the prior 10.42 mm solid-equivalent band needs about 14.9 mm before covers. Compare offset and aligned seams after bending, abrasion and cleaning. Inspect bosses, closures and worn folds for gaps.
2. **Cabin and furnishing liners.** Test an encapsulated boron-loaded PE sheet as a replaceable layer in an interior panel. Compare both orientations. Segregate that stock from garment repair. Keep fixed water panels as the mass reference on Wayfarer. Using a new insert in a seat or locker changes the inventory available elsewhere.
3. **Heat spreading.** Compare oriented fibers and a removable graphite sheet coupled to cooled contact strips. [Fabric experiments](https://doi.org/10.1016/j.csite.2025.106536) motivate testing weave and direction separately. Require measured contact resistance, electrical isolation, flex life and a sink. Test flame behavior, off-gassing and particulates on the whole assembly. No conductive layer crosses a pressure seal.

## Equal mass transport

Use the 6D-8 2 m square slab in vacuum with 10 g/cm² from the passenger refuge allocation. A 40 m² application would weigh 4 t before attachments. Only the tested 4 m² slab is simulated. From source to cabin, the inner case has 8 g/cm² PE then 2 g/cm² PE containing 5% natural boron by mass at assumed 1 g/cm³. Outer reverses it. That implies 40 kg elemental boron per 40 m², with no established local source. Spread uses 9.8 PE and 0.2 graphite in the same units, equivalent to 80 kg graphite per refuge. These are substitutes for the water allocation and would surrender any other functions it serves.

Geant4 11.4.1, G4NDL4.7.1, two seeds (111, 222) and 2,000 histories per seed. FTFP_BERT_HP for five panels with incident 0.0253 eV neutrons, 2 MeV neutrons and 500 MeV protons. For the three PE/capture cases repeat both neutron sources using an explicit modular list with G4HadronElasticPhysicsHPT and TS_H_of_Polyethylene. [Geant4 thermal treatment](https://geant4.web.cern.ch/download/release-notes/notes-v11.2.0.html) motivates this sensitivity. Modular list construction also differs, so this is a model comparison. All sources are controlled beams. No occupational spectrum or tissue weighting.

Downstream crossings per 1,000 primaries, standard HP runs. The final column counts surviving original protons. The other three columns count neutrons or photons regardless of ancestry.

| Panel | Slow n → n | Fast n → n | Fast n → photons | Proton → primary |
|---|---:|---:|---:|---:|
| PE | 16.25 | 358.25 | 158 | 898.5 |
| Inner | 0.25 | 221.25 | 249.5 | 909.75 |
| Outer | 0 | 340.5 | 196 | 901.75 |
| Spread | 19 | 345.5 | 170 | 906.5 |
| Water | 40 | 485.75 | 112 | 902.25 |

Bound-hydrogen sensitivity at 2 MeV. Means per incident neutron ± one sampling SE from equal-weight independent seeds. Energy columns sum kinetic energy leaving the downstream face for each species per incident neutron.

| Panel | Neutrons | Photons | Neutron MeV | Photon MeV |
|---|---:|---:|---:|---:|
| PE | .290 ± .007 | .203 ± .006 | .211 ± .009 | .306 ± .011 |
| Inner | .212 ± .007 | .272 ± .007 | .213 ± .009 | .288 ± .011 |
| Outer | .286 ± .007 | .221 ± .007 | .201 ± .008 | .258 ± .011 |

The inner layer lowers neutron count by 27% while photon count rises 34%. The neutron energy totals remain close. Capture may preferentially remove slow neutrons. Resolve energy spectra and tissue response before choosing orientation. At thermal incidence plain PE drops from 16.25 to 3 neutron crossings per thousand between models. Zero observations do not establish zero transmission. The 500 MeV result provides no clear evidence of a primary-proton advantage. Benchmark against measured mixed fields before any safety credit. In the archive, count on energy channels means summed MeV over all primaries. The primary tally overlaps the species tallies.

## Thermal feasibility

Carry forward the 6D-10 illustrative 16 W cooling burden. A 1 mm sheet 40 cm wide moving 16 W laterally over 10 cm with a 5 K drop requires ideal conductivity of 800 W/(m K) along that path. If four independent strips each move 4 W over 2.5 cm at 10 cm width and 1 mm thickness, each requires 200 W/(m K). These are targets for a separate coupon test. They exclude interface losses, bends and heat rejection equipment. No prediction of garment temperature or material capability.

## Competing development programs

One hypothetical shared test bench over 26 months. Cost unit is one funded staffed bench-month. No currency prices or real facility availability assumed. The fusion yard can supply energy in this scenario. It confers no automatic qualification or specialty feedstock. Screen samples, integrate interfaces, repeat use, then independently verify. Assumed stage costs by program are fabric (1,2,2,1), capture (2,2,1,2) and thermal (1,2,3,2). A failed repeated-use test sends the program through integration and repeated use again once. Examples include delamination, lost filler uniformity and fractured conductors. Missing specialized yarn, boron or graphite blocks its own program. Common inputs assumed available.

For each budget and policy enumerate six priority orders × four failure states × four supply states including no fault and no shortage. Rotate after each stage or finish one program first. Skip stages exceeding remaining budget. These 576 cases have no probability weights. Completion means finishing the assumed test sequence only.

| Budget | Policy | Fabric /96 | Capture /96 | Thermal /96 | All /96 |
|---|---|---:|---:|---:|---:|
| 12 | Rotate | 27 | 9 | 0 | 0 |
| 12 | Serial | 32 | 32 | 24 | 0 |
| 21 | Rotate | 66 | 64 | 64 | 6 |
| 21 | Serial | 66 | 66 | 66 | 6 |
| 26 | Either | 72 | 72 | 72 | 24 |

With twelve units prioritize one complete textile trial. With all supplies, twenty-one buys one pass through everything and five additional units cover the largest single rework. At twenty-six units every remaining incomplete portfolio is missing material. These thresholds follow from assumed costs. Obtain supplier quotes, crew time, scrap rates and actual test capacity before budgeting. Station engineering owns attachment and maintenance tests, the yard owns production evidence, and radiation specialists own mixed-field validation.

## Reproduce

Python 3.12 with geant4-pybind 0.1.3 and the standard data initialized. Each transport cell uses its own process. Default output reproduces catalog/ORION__RESULTS__ADVANCED_MATERIALS__v1.0__2026-12-13.json. The test flag reruns the inner fast neutron cell and checks thermal registration.

```sh
python tools/ORION__ANALYSIS__ADVANCED_MATERIALS__v1.0__2026-12-13.py
ORION_GEANT4_TESTS=1 python tests/ORION__TEST__ADVANCED_MATERIALS__v1.0__2026-12-13.py
```
