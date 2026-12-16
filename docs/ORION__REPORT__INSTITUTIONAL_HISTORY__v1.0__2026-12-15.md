# Orion 8A.3 · Institutional history and personnel succession

**15 December 2026 • offline reconstruction • supersedes the simultaneous-assignment interpretation of 8A.2**

Carmen Rivas is one person with two distinct historical assignments. The Pilot clarified that the logs describe different times and their status fields went stale. Preserve both references. The order of recorded launches is clear. The moment Carmen changed responsibilities remains unknown. No record in this study places her on either craft today.

[Reproducible record](../catalog/ORION__RESULTS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.json) · [Method](../tools/ORION__ANALYSIS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.py) · [Historical count audit](ORION__REPORT__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.md)

## The mission evidence

| Vessel | Reference | Role | Launch UTC | Estimated return UTC |
|---|---|---|---|---|
| [Archimedes][A] | ENG_RIVAS_002 | Systems technician | Nov 9 2025, 08:30 | Nov 9, 20:30 |
| [Pioneer][P] | LOG_RIVAS_003 | Flight commander and pilot | Nov 9 2025, 18:00 | Nov 10, 12:00 |

The launches are 9 h 30 min apart. The estimated mission windows intersect for 150 minutes. Neither end is an observed disembarkation. The [November manifest][M] repeats both statuses. Its date cannot refresh either assignment. No early return, transfer vehicle or replacement person is inferred.

Marcus Chen has a separate 720-minute intersection between the ORS-02 survey and Archimedes. His actual sequence remains unresolved. Samantha Lee appears on Pioneer and Lacewing. Lacewing supplies a previous completion and a future schedule, insufficient to bracket Lee's presence. Helios names three people on a scheduled training flight. ORS-02's legacy agent designation is preserved as source text only and confers no human identity or new duties on Liora.

## Institutional sequence by source clock

| Record | What survives reconciliation |
|---|---|
| [Fleet engineer history][C] | Rivas has a recorded progression from ISS technical work in 2019–21 through Lunar Gateway contracting in 2021–23 to Orion fleet work starting in 2023. No station move-in date follows. |
| [Fleet histories][F] | Helios keel in August 2024, Constancy in September, first Helios flight and Archimedes commissioning in October. Archimedes records habitat expansion on October 29. Pioneer and Lacewing follow in November, ORS-02 and two probes in December, ORD series in January 2025. Nine files cover nine registry groups. The drone series is one group. |
| [Early tracker and owner ruling][R] | Amelia Rivers appears in the April 5 2025 tracker alongside Elena Sorensen and Emily Roberts in AI and Cognitive Systems. Her founding status was confirmed December 9 2026. Neither date establishes a hire or arrival. |
| [Identity history][Q] | Tobias Qin retains one entity across ENG_010 and SIM_002. The source sequence orders the identifiers even though both effective dates are November 9 2025. There is no basis for a second occupant. |
| 8A.2 team records | November 11 HR and R&D materials document relationships with Helena Vu and Qin. A department's existence in a document supplies no individual transfer to Orion, Earth or another node. |
| [Command reconciliation][M] | The March 2026 clarification preserves Thorne's permanent office while Shepard or qualified officers may act. No particular relief event is implied. |

### Calendar limits

The [equipment addendum][E] attributes a Pioneer incident to March 17 2024. The vessel file gives commissioning on November 8 and first mission on November 12. Flag the vessel identity and date for Fleet Operations. Constancy records keel and commissioning on the same day. Keep both fields. Do not infer construction duration.

The [Phase 5C model](ORION__REPORT__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.md) offers conditional physical epochs. The [2038 Reflex claim][T], earlier fleet years, document dates, repository edits and simulation minutes cannot be put on one synchronized calendar from these records. Preserve ordering within a source. An Orion organization predating the complete station is a possible reading. Earth headquarters, transfer dates and staff retirements remain open.

## Applying the history

The analysis replays 8A.2 against pinned sources, joins exact approved names through 8A.1 and retains mission IDs separately. It reads structured current_mission records only. An empty assignment list means that field supplies no named rows. No inference is made about unnamed crew. The five shared post codes still lack confirmed same-office tenure boundaries. Zero successions are proven. CanonRec owns the post mappings and Fleet Operations owns movement evidence.

Use at(records, subject, field, instant, known_by) for a single run and authorized observer. Each tuple supplies subject, field, value, inclusive start, exclusive end, minute learned and provenance. A later report can improve a historical answer without changing what the observer knew earlier. An expired location survives only as last supported. Conflicting values produce no single answer. Supply observer-specific records outside the function. No expired report, plan or document date becomes a live interval. Keep qualifications, assignments, location, office and acting authority separate.

Use succession only after confirming a stable office and two bounded tenures. Adjacent intervals flag a candidate for human review. Overlap and gaps remain visible. Tests use synthetic minutes and post holders. No actors ran, no historical intervals were fabricated, and no live staffing, census, cabin allocation, canon or watch history changed. The source labels are for internal reconciliation.

## Reproduction

From parent 1c1d7dd993828204c8b3f1f02ff12e989e8d8ebb plus this change, use the source revisions in the result and the inherited root archive files.

```sh
export CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic
python tests/ORION__TEST__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.py
python tools/ORION__ANALYSIS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.py
```

[A]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json#L479-L499
[P]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-04_PIONEER.json#L553-L596
[M]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md
[C]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L964-L968
[E]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L814
[F]: https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet
[R]: https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/characters/ORION.ENTITY.0055__amelia-rivers.md
[Q]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/config/l1_character_identity_registry.json
[T]: https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L665
