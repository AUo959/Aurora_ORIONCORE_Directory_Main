# Orion 8A.2 · Who was aboard on 18 November 2025?

**Correction.** The readout reports 78 active and explicitly lists 48 on station. Neither figure identifies 78 humans sleeping on Orion. Withdraw the proposed search for exactly 36 missing residents. No individual, new berth allocation, manifest edit or change to the 8A replay follows.

[Audit output](../catalog/ORION__RESULTS__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.json) · [8A.1 registry](../catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json)

## What the arithmetic can establish

[Readout §V](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L205-L240) and [manifest §15](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md#L477-L521) carry the same document date. The manifest includes later reconciliation notes. Its archived predecessor has the same operational summary. Repetition within that lineage adds no independent observation.

| Evidence | Count | Limit |
|---|---:|---|
| Manifest header | 45 human + 22 AI/autonomous = 67 | Mixed categories |
| Status | 48 on station + 19 on mission = 67 | No human breakdown |
| Additional status rows | 10 off duty/rotation + 1 leave | A duty state can overlap a location |
| All status rows | 78 | Matches the active headline only if counted as separate buckets |
| Four named mission crews | 8 + 2 + 4 + 3 = 17 | Four trainees raise this to 21 |
| With security patrol | 21 + 18 = 39 | Exceeds 19 by 20. Excludes 18 Gamma units |
| All readout location rows | 118 | Adds Alpha and Beta crews, 8 + 12, to the expanded list |
| Department rows | 157 | Cannot assume unique staff |
| Four clearance tiers | 70 | Separate AI line of 22 |

The strongest arithmetic reconstruction is that one editor combined the 67 status subtotal with 11 additional status entries. This is a hypothesis about the documents. Nothing establishes mutually exclusive groups or a single observation time. Removing trainees or treating patrol as separate still fails to reproduce 19. Constancy includes Athena and OPPY. Docked crews may also be counted on station.

## People and institutional links

Fifteen of 42 canonical display names appear verbatim in the manifest. Mira Chen appears in a prior certification note. A name match alone proves neither attendance nor residence. Chen and Rivas recur in fleet rows. [Carmen Rivas](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md#L140-L184) has two IDs and two apparent active missions. Retain one identity and both claims pending timed mission records.

The output carries a separate decision for each of the 29 references. Dates label documents or launch windows, never inferred start dates. These are the earliest dated anchors located in the compared material where available. The technical register also uses a distinct in-world Synclock. No conversion was assumed.

| Evidence group | Finding and disposition |
|---|---|
| Helios | Voss, Rhee and Santos share a scheduled 11 November training window. Helios appears on standby on the 18th. Fleet Operations needs completion and return records. |
| HR | Erien, Osei and Venn appear with Helena Vu in a November 11 configuration and in the real-world team implementation. Organizational affiliation alone supplies no station posting. |
| Research | Kai Chen, Priya Sharma and Marcus Webb appear alongside Tobias Qin on November 11. Verify appointments independently of Qin. |
| November 9 technical register | Sofia Reyes, Leila Hassan, Anara Velin, Mateo Rivas and Yuki Tanaka share post IDs with Elena Sorensen, Ren Okada, Amina Velin, Emily Roberts and Maren Koss respectively. Keep all five pairs separate. |
| Other dossier roles | Jae-Sun Park, Kwame Adebayo, Lina Moreau, Zara Quinn and Idris Okoro lack matching post keys in the reconstructed manifest. Absence of collision cannot establish admission. |
| Historical work | Retain Rheia Solari's April 13 engineering attribution separately from Raj Patel. The five narrative profiles remain archived. |
| Other references | Henrik and Evelyn Sorensen have fleet attributions. Karl remains quarantined. Agent Naomi has a mission role. No assumed equivalence to Elena Sorensen or Naomi Vell. |

## Housing and the next watch

Under the [residential design](https://github.com/AUo959/CanonRec/pull/31), 112 − 78 − 24 = 10 remains a valid **stress case** if 78 cabins are held and 24 new overnight arrivals lack bookings. It does not reconstruct November. Neither 48 nor 78 establishes held cabins. Shore leave can preserve a room. A system can be present without using one.

For 8B keep the 42-person identity pool. Fleet Operations owns timed departure and return evidence, station operations owns physical admission and room holds, and the Pilot and CanonRec own disputed identities. Require explicit effective intervals and stable IDs. Keep unknown posts visible. No new personnel are required by the arithmetic.

## Reproduction

Use parent a19160fbddc3a31da8d580ff4de7e3f3cd74d1f3 and the source revisions recorded in the output. The root archive citations inherit the 8A.1 registry pin. The replay checks actual file hashes. It reads roster and mission evidence only. No character sessions or simulated residents were used.

```sh
export CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic
python tests/ORION__TEST__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.py
# Regenerate only after reviewing source changes
python tools/ORION__ANALYSIS__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.py
```
