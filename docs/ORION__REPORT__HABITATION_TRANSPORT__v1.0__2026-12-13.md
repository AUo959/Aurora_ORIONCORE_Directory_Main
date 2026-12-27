# Orion 6D-9 | Residence, transit and wearable shielding

Research branch based on 16872e96cc8d83d4e463f87eba9b202bcbfebb85. Keep the Keel passive shelter and test personal shielding for the interval before refuge. The model cannot authorize residence, determine a career limit or establish a real person's itinerary. No magnetic, pharmaceutical or speculative technology credit.

## Directional experiment

The [Brookhaven simplified reference](https://www.bnl.gov/nsrl/userguide/simgcrsim.php) supplies channels 0 through 5 in order. They are H 1000, Si 600, He 250, O 350, Fe 600 and H 250 MeV per nucleon. Equal sample counts estimate each response separately. The published dose fractions would be inappropriate as primary probabilities. This is a laboratory surrogate, with no claim of a measured cislunar spectrum.

Channel 6 uses the [August 1972 exponential fit](https://orfeo.belnet.be/bitstream/handle/internal/13391/Lemaire%281989d%29.pdf?isAllowed=y&sequence=1#page=171), conditional on 30–200 MeV. Draw from the truncated exponential with 26.5 MeV scale. No normalization to a real event, higher-energy tail or magnetic cutoff. The truncation especially limits conclusions about deep shielding.

Geant4 11.4.1 serial FTFP_BERT_HP with default cuts and G4NDL4.7.1. Broad parallel fields in vacuum cover the phantom silhouette only. Side beams arrive from +x over 40 × 70 cm, end beams from +z over 24 × 40 cm. Multiply by the respective area before comparing at the same planar fluence. Geometry outside the beam can scatter secondaries but primaries missing this footprint are excluded. No rotation or full angular field. Sampled overlap checks run on construction.

* Keel uses the 6D-7 cylinder of inner radius 3 m and internal length 8 m with a 50 cm water shell, including ends. The breach removes a 30° barrel sector directly facing the beam. It represents loss of shielding only. The pressure boundary is assumed intact.
* The 6D-4 passenger refuge allocation of 40 m² and 4 t fixed water becomes four 2.5 × 4 m panels 10 cm thick. The proposed arrangement leaves both ends open. No hull, other passengers or removable stores. The end case changes both the exposed anatomy and shielding direction.
* The stylized body is a 24 × 40 × 70 cm soft-tissue block containing three scoring spheres. Brain, lung and liver regions have radii 7, 9 and 7 cm and centers at z = 26, 6 and −13 cm. Materials are G4_BRAIN_ICRP, G4_LUNG_ICRP and G4_TISSUE_SOFT_ICRP. The lung sphere uses tissue density without air. This is a detector fixture with unrealistic anatomy and masses. It cannot estimate marrow, skin, eye or whole-body risk.
* Each result triple contains mean deposited MeV per incident primary including all descendants, event-level sampling standard error, and number of positive histories. Zero-hit cells are unresolved. Small values round to seven decimals. Reused seeds and matching source coordinates couple comparisons. Do not infer significance by treating all rows as independent.

## What the crew could wear

The [Artemis I MARE study](https://doi.org/10.1126/sciadv.adz1892) provides a real precedent. Its solar-event estimates extrapolate from belt measurements. We did not reproduce AstroRad or import its performance.

Two front and back 40 × 40 × 2 cm polyethylene inserts at 0.94 g/cm³ add 6.016 kg plus carrier fabric and attachments. Each covered direction encounters 1.88 g/cm². With 24 passenger sets alone this is 144.384 kg. Fit, side entry, heat rejection, donning time, inertia, fire compatibility and restraint clearance remain open. Trial these inserts with seated passengers and moving maintainers before considering routine wear. A stowed insert has no benefit during transit to the locker.

Solar channel, 100,000 primaries per configuration, seed 251. Each arrow compares the same direction without and with inserts. Values are MeV per incident primary.

| Path | Brain | Lung | Liver |
|---|---:|---:|---:|
| Aligned breach | .24320 → .23523 | .65188 → .36603 | .22994 → .14404 |
| Carrier side | .01955 → .01454 | .04015 → .02368 | .02043 → .01053 |
| Carrier end | 1.78834 → 1.81336 | .00974 → .01098 | .00034 → .00013 |

The aligned breach shows a clear directional benefit in the covered regions. The end-on brain difference is smaller than one individual sampling SE. In intact Keel the solar channel has at most one positive event per region in each run. No useful vest comparison is possible there.

A 24 × 40 × 1 cm polyethylene panel centered 5 cm above the phantom adds 0.9024 kg. With the vest, the end-on brain average falls from 1.81336 ± .03376 to 1.27725 ± .02893, about 30%. Test it as a seat-mounted panel. The footprint covers the beam by construction. Oblique entry, posture, visibility, restraint release and clearance need separate trials.

## Six years on the direct service

The hour ledger uses 6D-7's 2,160 days and three leave departures on days 180, 900 and 1620. Apply 6D-2's direct case each time with two 108-hour transfers around 30 days on Earth and 72 hours of handback at Orion. The modeled interval starts and ends on station. Initial deployment and final return lie outside it. The handback covers crew responsibility only. Ground exposure is outside scope.

| Activity | Hours |
|---|---:|
| Sleep | 16,272 |
| Work | 16,272 |
| Maintenance | 2,034 |
| Recreation | 8,136 |
| Other | 6,102 |
| Handback | 216 |
| Transit | 648 |
| Ground | 2,160 |

This is a synthetic schedule using one protected station point for all ordinary activities and continuous side shielding for transit. No EVA, travel to the retreat, crew decisions or medical histories are inferred. The optional 24-hour storm coincides with a sector loss on station. While a second intact shelter is available, two hours before entry and 22 hours inside give about 8.3% of the uncovered all-day lung response under constant incident intensity. Wearing the inserts for 24 hours in the breach leaves about 56%. The comparison changes with the event time profile. A passenger aboard the carrier never gains station shielding from a refuge flag.

## Independent comparison

[Missiaggia, section 6.1](https://iris.unitn.it/retrieve/handle/11572/344694/557876/PhD_Thesis_MISSIAGGIA_final.pdf#page=77) reports 152 MeV residual energy, 13.3 mm FWHM and 158 mm water range. Using a Gaussian spot of that width, monoenergetic input, 5,000 primaries and 0.5 mm water bins from 140 to 180 mm, maximum energy deposition occurs at 160.75 mm. The 2.75 mm offset remains unresolved. The companion 6D-8 slab sweep with 1,000 primaries per depth transmits 787 at 158 mm and 425 at 162 mm. Track survival, peak energy deposition and a measured range are distinct observables. Reproduce the beamline, phantom wall, energy spread and detector range definition before treating this as validation. No independent heavy-ion or organ validation yet.

## Replay

Use Python 3.12, NumPy, SciPy and geant4-pybind 0.1.3 with standard data initialized. The full command starts serial kernels in separate processes. The optional live test replays a small solar case. The archive includes all primary experiment groups. An exploratory 12,000-particle pair at seed 151 was excluded from final estimates.

```sh
python tools/ORION__ANALYSIS__HABITATION_TRANSPORT__v1.0__2026-12-13.py all
ORION_GEANT4_TESTS=1 python tests/ORION__TEST__HABITATION_TRANSPORT__v1.0__2026-12-13.py
```

For the grid use 500 primaries per beam per case with seeds 42 and 73. For solar comparisons use the dedicated 100,000-history rows. Keep overhead separate. The response function sums per-channel mean energies times beam area and applicable hours for a hypothetical unit fluence per cm² per hour. This is a transfer coefficient. Actual orbit, contemporaneous flux, angular acceptance, validated anatomy, independent dosimetry and uncertainty propagation are prerequisites for any dose conclusion.

### Six-year response coefficients

For each channel independently, response(grid, history(), channel, region) gives the following totals in millions of MeV at unit hourly fluence. No spectral weights applied. The magnitude depends on the artificial normalization. The 250 MeV proton response comes entirely from the transfer hours in this sample, so a small fraction of time can matter. Higher-energy channels still deposit energy behind Keel.

| Channel | Brain | Lung | Liver |
|---|---:|---:|---:|
| H 1000 | 146.15 | 211.05 | 136.06 |
| Si 600 | 733.73 | 2154.28 | 672.12 |
| He 250 | 65.47 | 58.01 | 30.17 |
| O 350 | 113.52 | 230.97 | 194.16 |
| Fe 600 | 322.62 | 1274.57 | 487.77 |
| H 250 | 5.73 | 10.49 | 5.40 |
