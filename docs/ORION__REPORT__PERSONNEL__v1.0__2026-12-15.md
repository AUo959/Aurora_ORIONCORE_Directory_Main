# Orion 8A.1 · Personnel and institutional continuity

**Offline review • 15 December 2026 • parent #268**

The [registry](../catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json) indexes 42 CanonRec humans. The 35-person 8A cast remains reproducible. Six fleet and training identities were confirmed by the [June 11 addendum](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/reports/RECONCILIATION_REPORT__2026-06-10.md#L26). Amelia Rivers joined the identity record separately in December. Her record explicitly leaves the older 36-seat discrepancy unresolved. The manifest's 45 humans and the 48-resident engineering case cannot establish occupancy.

| Additional identity | Recorded responsibility |
|---|---|
| Amelia Rivers | AI systems, founding crew |
| Lt. Nakamura | Guardian Sentinel command |
| Lt. Hassan | Logistics Alpha command |
| Chief Thomson | Repair Tender Beta command |
| Samantha Gray | Lacewing pilot |
| Ren Takahashi | Lacewing acoustics |
| Mira Chen | Operations cadet |

## How to use this in 8B

Run from the root with CanonRec at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CloudBank at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Set the paths to your checkouts.

```sh
export CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic
python tools/ORION__ANALYSIS__PERSONNEL__v1.0__2026-12-15.py --canon "$CANONREC"
python tools/ORION__ANALYSIS__PERSONNEL__v1.0__2026-12-15.py --canon "$CANONREC" --find "Amelia Rivers"
python tests/ORION__TEST__PERSONNEL__v1.0__2026-12-15.py
```

The reader compares all four crew_life fields with the reviewed snapshot and stops on drift. Source references are repository/path at the revision in sources. Roles are identity descriptors. Biographies, qualifications, relationships and employment history remain with their originating records. No profile enrichment or fallback person generation runs here.

1. Load roster(canon). The result is an identity pool. Display lookup accepts exact names, entity keys and the two owner-resolved historical aliases. Only stable human keys enter operational joins.
2. Supply one run's trusted facts as tuples of entity key, field, value, start minute inclusive, end minute exclusive and evidence reference. Use monotonically increasing elapsed minutes across station wraps. Residence, assignment, physical presence, duty and post approval expire independently. Missing values remain unknown. Contradictions at the requested instant stop the projection. Build a fresh fact set per run.
3. Supply candidates with the roster, minute, facts, CloudBank StaffingRunState, an explicit mapping from run personnel IDs to stable keys and the requested seat. The fixture convention requires on_shift and approved/ followed by the exact seat ID. An approval must come from the responsible authority. The adapter cannot authenticate inputs or establish credentials. Residence alone never proves arrival. No live bindings are provided.
4. Candidate rows can feed crew_life. They confer no authority and prove neither travel to a post nor a completed handover. Keep an empty result visible. The test uses a synthetic assignment for Rivers, with no assertion about her actual duty.

## Review queue

The 29 references remain outside the human keyspace. Fleet operations should verify the three scheduled Helios assignments. HR and research leads should establish the affiliation of six specialists. CanonRec and the Pilot should resolve ten dossier variants, six historical profiles and four ambiguous references before admission. Check SIM_001, SIM_003 and SIM_005 against their source versions. Seven nonhuman system references are kept separately for exclusion. That index grants no duties or display access.

Station operations owns the current arrival ledger, shift conventions and approval source. No present complement, new authority, live observer change or modification of prior watches follows from this study.
