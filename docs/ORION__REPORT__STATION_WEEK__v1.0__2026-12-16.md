# Orion 8F · Seven days aboard station

Draft against #276 at 12e59c2507285aef8391cc31d592441e276a59b3. Seven 02:00–02:00 station days. The 42 trial assignments are a working roster. No personnel, authority, equipment, live mesh traffic or canon changes.

## The companions on watch

[Existing watch assignments](../catalog/live_watch_scenario.json) and [CloudBank manifests](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/config/mesh/agents) establish the role references. The checks below are proposed applications. Each hour supplies a closed set of inputs to four deterministic CloudBank reply templates with empty memory. A reply proves only that a template ran. Local checks supply the results. No independent model sessions, real bearings, real channel checks or durable archives.

| Companion | Trial responsibility | Consequence of failure |
|---|---|---|
| Archy | Hold an in-memory snapshot of hour, alignment, link acknowledgment, night staffing and completed morning transfers | Missing snapshot remains absent |
| Oppy | Compare synthetic plot and reference bearings across north with provisional 0.1° tolerance | Flag mismatch for review |
| Starling AU | Verify a positive relay acknowledgment | Leave delivery unconfirmed |
| RiverThread 808 | Advance through consecutive Archy receipts | Keep last verified hour until recovery |
| Liora | Optional lounge offer via reviewed 8D display fixture and a separate generalized station note | No pressure, no inferred response, no private inputs |

In the disruption run Oppy flags hour 52. Starling lacks acknowledgment at 76. A separate missing human confirmation leaves one morning post unresolved. Archy's hour 100 is absent. RiverThread verifies through 99 and holds there for 68 checks even though 67 later receipts arrive. These are injected failures. No companion issues orders, certifies relief, replaces crew or sees personal activity. Recovery and replay are still needed.

The Pilot permits completely generalized morale reporting. The proposed note uses only a station-wide schedule condition from the least protected of the two watch pairings. No person, location, watch breakdown, attendance, private conversation, silence or self-report enters it. It says morale is unknown. Actual sentiment needs a separately approved source. No Command or downstream feed is enabled. Shared games are analysis outputs separate from that note.

## Time and staffing

8D supplies the XO-issued roster. A proposed leave overlay rotates one scheduled shift off per assignment across seven days. A shift off does not certify a full day free of every duty. A second Delta absence falls on day three. No qualifications are inferred. Five is a comparison target inherited from the night watch. Three Observatory posts are assumed occupied. Each additional Delta assignment can process two generic work units per night against four arrivals. Units are sensitivity assumptions.

| Case | Minimum Delta strength | Work pending after day seven |
|---|---:|---:|
| No leave | 5 | 0 |
| One shift off each | 4 | 10 |
| Plus one absence | 3 | 12 |
| Plus one reserve | 4 | 2 |
| Plus two reserves | 5 | 0 |

Reserve capacity is hypothetical, limited to six shifts each. A two-person peak could be covered by qualified rotating staff if their own obligations allow. Do not infer two new residents. A smaller workload changes this result. With four on watch and two arrivals, the modeled queue stays flat.

The 8C morning queue uses two lanes, eight washing places per bank, early pickup, positive route fixtures and 20 minutes of overlap. Each run draws daily seeds 8–14. The leave overlay filters active seats for morning relief. Reserve capacity only supplies discretionary work. The other watch changes are assumed. An unresolved post is reported and requires a human decision.

## Sleep and shared life

The existing crew_life model runs once for 168 hours per sleep policy. Mean modeled debt at 01:00 increases from 10.10 to 17.90 under seven hours of sleep. Each full uncapped cycle adds 17 awake units and removes 14. The plateau reflects clipping. Advancing sleep by one hour balances 16 awake units against 16 recovered, holding the sampled mean at 8.26. These are model units without clinical calibration.

Earlier sleep reduces both two-hour overlaps to 90 minutes before hygiene or travel. Revisit 15:00–17:00 and 02:00–04:00 with realistic transfer costs before adoption. Neither leaves much room immediately after duty. Preserve a quiet route and night food access. Verify the wash banks and hub against the revised peaks before changing the physical plan.

At 16:00 each day the reviewed Liora fixture can offer or pass. Independently seeded 8D sessions can choose an activity themselves and remember the preceding shared choice. The sample yielded three movie blocks, three story swaps and one coffee. No friendship inference or participation score. The seven-day sample and its choice probabilities cannot establish frequency in real life.

## Review boundary

The hourly life trace, companion receipts, leave schedule and minute-level relief checks use the same station day. Sleep and meals still follow the original crew clock. Leave does not yet change that trace, morning meals are not added to its totals, and missed relief does not yet propagate into later shifts. The next integration should reconcile those consequences, including actual rest intervals, before authorizing a roster.

Use the 8E companion checkouts, CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08 and CanonRec 786b12c5ac0a00ceb06e621bdd43c6840d999290. Set LIORA_PORT to the 8D digest-checked tools/crew_life.py from 7293c27d14fe97f2c1518e27d49e5d9125eedc7f. Run the STATION_WEEK analysis and tests with Python. Without that fixture regeneration stops and replay excludes the social sample.
