# Orion 8A.4 · How the research institution could have grown

**Working reconstruction, 15 December 2026.** Carry forward an orbital yard prepared independently, a research program descending from Project Reflex, and an occupied station that grows around the Observatory. Hold the date of permanent habitation open. The evidence favors prior infrastructure. It does not distinguish who owned the yard, whether construction began before Reflex, or which humans lived there first.

[Results](../catalog/ORION__RESULTS__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.json) · [Replay](../tools/ORION__ANALYSIS__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.py) · [Institutional records](ORION__REPORT__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.md)

## The most restrictive sequence

The [Archimedes record][A] places Module Bay Alpha integration on 29 October 2024, a solar array expansion on 18 February 2025 and the Constancy port installation on 12 September 2025. The first event already describes a habitat expansion. The later port shows how a vessel could be commissioned before its eventual station interface was complete.

The [technical readout][R] dated 18 November 2025 gives 84,000 tonnes. As a stress test, put the expansion and readout on one clock and take that mass literally. The interval is 385 days. At even the fastest 5C assembly rate of 12,000 tonnes per year, only 12,649 tonnes could be added. At least **71,351 tonnes, or 84.9%**, would already have to be assembled by the expansion. Prepositioned parts cannot bypass the assembly constraint. At 6,000 tonnes per year delivered with perfect retention and no buffer of parts, the corresponding bound is **77,676 tonnes**.

These are optimistic lower bounds with no time deducted for commissioning. The assumption that Alpha began a bare-site build fails this test. An earlier platform, a different mass definition, a much faster construction system or a discontinuity between record clocks could explain it. No exact construction start follows. The recorded 2023 fleet career, 2024–25 service records and [2038 Reflex lineage][D] remain on their source clocks. No fixed year offset resolves their ordering.

## Working sequence for the L1 model

| Stage | Evidence and decision |
|---|---|
| Research foundations | The dossier traces the ethics architecture to Reflex. Let earlier yard capability exist independently of the eventual research charter. |
| Founding team | [Amelia Rivers][F] is a confirmed early crew member. The April tracker associates her with Elena Sorensen and Emily Roberts. It does not date a move into orbit or establish three founders. |
| Compute development | Let the research team develop the core while civil works proceed. Require the 5C post-Reflex compute milestone before integrated commissioning. No assumed field technology. |
| Orbital works | Retain a support yard and utility platform as a hypothesis. There is no inferred named facility, supplier contract or passenger route. |
| Fleet growth | Preserve the recorded commissioning and first-flight order. Archimedes had a role in habitat, power and docking expansion. The record does not assign its entire crew to those works. |
| First sustained occupation | Permit the question once protected space, services and return transport exist. Permanent occupation could also follow completion. Both remain viable. |
| Expansion | Allow service and rotating research personnel to maintain early facilities through successive installations. The [112-room plan][H] describes a later accommodation standard. The size and occupancy of the first module are unknown. |
| Observatory commissioning | Keep a fixed immersive chamber, a distinct spinning residential wheel and a crew transfer interface. Test optics, heat rejection, access, escape and supply before crediting human operation. |
| Mature institution | Retain distinct office, duty, residence and observer clocks. Add arrivals and departures as dated evidence becomes available. Earth and other nodes may contribute staff without a station posting. |

### Personal continuity

Carmen Rivas proposed the Archimedes motto during construction [in the engineering record][A]. Naomi Vell proposed Lacewing's motto [at commissioning][V]. These are specific connections to formative events. Neither proves who assembled the station, how long anyone lived there or whose memories persist. Preserve the separate Rivas assignments and the unresolved pre-commissioning Pioneer date from 8A.3.

## Comparative experiment

Use the [5C model][P] with 10,000 common draws at seed 42, four rates and three policies. The 120,000 evaluations reuse the same 10,000 parameter sets. Uniform ranges are scenario assumptions. Frequencies describe the model only. The yard clock starts in 2026 for the first two policies. The third starts authorization and yard preparation in 2038. All three retain the same research, power and crew clocks.

| Gross tonnes per year | Build when ready | Hold assembly and deliveries for Reflex | Begin yard program at Reflex |
|---:|---:|---:|---:|
| 1,500 | 2102.55 | 2102.66 | 2114.55 |
| 3,000 | 2073.04 | 2073.04 | 2085.04 |
| 6,000 | 2059.48 | 2059.56 | 2071.48 |
| 12,000 | 2055.77 | 2055.90 | 2067.58 |

Values are median conditional engineering years. At 6,000 t/year the middle 80% of the first case spans 2054.30–2066.07. Deferring physical work alone delayed 2,051 of 10,000 paired runs. Most yards were ready after 2038 anyway. A later start to yard preparation delayed all runs with a paired median of 12 years. That penalty comes directly from moving the start by 12 years in a construction-limited model. It gives no historical odds for any policy.

### Could crew have worked there while it grew?

A deliberately conditional test uses the latest of the crew/return and power milestones, a specified fraction of the build, and [Keel segment review][K] at 78 months from build start (86 with disruption). Coupling the segment clock to build start is a study choice. Segment review is insufficient to authorize occupancy. Delivery and assembly run concurrently with constant rates. No extra industrial capacity is credited for people working there.

| Assumed build fraction required | Median years of assembly remaining at 6,000 t/year, parallel case |
|---|---:|
| 25% | 8.23 |
| 50% | 7.41 |
| 75% | 3.75 |
| 100% | 0 |

The halfway case reaches these prerequisites near 2049.72. The middle 80% of remaining assembly spans 4.66–10.73 years. At 12,000 t/year the median shrinks from 3.86 years to 3.37 under segment disruption. These are potential work windows, never credited person-years. The early Alpha arc can fit at the end of a longer build. Its dates have not been assigned to these model years.

## What prevents turning the model into a founding date

- The [6D-6 relief calendar][L] allocates 14 paired rotations every 180 days after reservations. With 24 core and 24 rotating posts, replacing the core every window leaves 192 requests pending after 12 windows. Staggering both groups at 720 days clears this queue. This checks seats only. It neither selects a tour length nor proves continuous staffing over the full construction window.
- The [7Z study][S] leaves 75,166.1 tonnes unassigned against the comparator. Two of nine optical and cooling combinations clear the arithmetic checks. Four of six supply cases have deficits. A late receipt follows the first modeled food gap by 13 days and a missed receipt by 130 days. These tests retain the earlier population assumptions.
- The transfer collar, emergency routes and shielding endurance remain outstanding. Station engineering and operations must establish them before any inhabited opening can be claimed. The Pilot and CanonRec retain the calendar and institutional lineage decisions.

## Reproduce

Parent cddf4dfbf0af1c467e57ee7494e95e73ae3c1fab plus this draft. CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Run from ORIONCORE with the existing study dependencies.

```sh
export CLOUDBANK=../aurora-cloudbank-symbolic
python tests/ORION__TEST__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.py
python tools/ORION__ANALYSIS__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.py
```

Output arrays give the 10th, 50th and 90th percentiles. No actor sessions, new personnel, deployment or canon edits.

[A]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json#L462-L469
[V]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-05_LACEWING.json#L465
[R]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md
[D]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L373-L380
[F]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/characters/ORION.ENTITY.0055__amelia-rivers.md
[H]: https://github.com/AUo959/CanonRec/pull/31
[P]: ORION__REPORT__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.md
[K]: ORION__REPORT__HABITATION_SHIELDING__v1.0__2026-12-12.md
[L]: ORION__REPORT__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.md
[S]: ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md
