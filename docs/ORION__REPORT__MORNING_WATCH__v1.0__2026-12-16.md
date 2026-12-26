# Orion 8C · The station wakes up

**16 December 2026 • offline study • 04:30–09:00 crew time**

Give the executive officer responsibility for issuing and maintaining the duty roster. Keep the three continuous posts and two maintenance starts distinct from eleven flexible assignments. Trial 07:00–15:00 for those eleven. Preserve two continuous hours of discretionary time on every shift. Retain the option to cancel an unnecessary meeting without automatically replacing it.

[Aggregate results](../catalog/ORION__RESULTS__MORNING_WATCH__v1.0__2026-12-16.json) · [Analysis](../tools/ORION__ANALYSIS__MORNING_WATCH__v1.0__2026-12-16.py) · [Tests](../tests/ORION__TEST__MORNING_WATCH__v1.0__2026-12-16.py)

## Authority and time

The Pilot directed second-in-command ownership. The [XO record](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/characters/ORION.ENTITY.0008__maya-shepard.md) identifies Maya Shepard. The existing crew_life algorithm supplies an initial proposal. The study's issue function accepts the XO identity, checks the complete shift distribution and preserves earlier revisions when swaps or cancellations are issued. It assumes a trusted caller. It cannot authenticate a session, approve qualifications or write live rosters. A future authorized substitution needs an explicit office-tenure source.

| Shift | Base duty | Protected off-duty trial |
|---|---|---|
| Alpha | 06–14 | 19–21 |
| Bravo | 14–22 | 01–03 |
| Charlie | 22–02 | 10–12 |
| Delta | 02–06 | 14–16 |

The check protects sleep separately and includes the possible Alpha briefing, flexible finish and Delta extension. These are minimum unassigned blocks for exercise, recreation, solitude or company. No activity is prescribed or scored. The schedule check spans one repeating day. It does not simulate actual afternoon activity, gym capacity, shift-to-shift changes or accumulated fatigue. Shared recreation across opposite watches remains an open design problem.

## Morning trial

The full 42-profile fixture gives 16 Alpha, 14 Bravo, seven Charlie and five Delta. Bravo enters sleep at 05:00 and generates no morning demand. Charlie can meet at 05:30 Coffee Club. Five Alpha roles use the proposed 05:20 pickup in sector 6. The rest use the 06:00 galley. Two local maintenance starts and three briefing delegates are workload fixtures. The 08:00 meeting assumes 15 minutes preparation and 30 minutes together. Cancelling before preparation releases 135 person-minutes. The roster reserves that time from obligations without assigning a replacement.

Seed 8 gives handovers at 06:01, 06:05 and 06:05, assuming an available transfer, authorization and bilateral confirmations. The two local jobs are ready at 06:00. All eleven ordinary galley users miss a rigid 06:00 start. The later local start clears that conflict. Nothing in the roster shortens a meal or penalizes a conversation.

## Matched experiment

100 synthetic mornings per row, seeds 0–99. Values count runs with all three exchanges completed by 06:20. The installed route remains unverified. All other cases assume the hub and collar work. All use affirmative response fixtures. A missing response blocks transfer.

| Case | Covered | All by 06:00 |
|---|---:|---:|
| Unverified route | 0 | 0 |
| Standard breakfast only | 0 | 0 |
| Early pickup, four wash positions per side, one hub lane | 85 | 0 |
| Same resource limits, social opportunities disabled | 85 | 0 |
| Two hub lanes | 88 | 0 |
| Eight wash positions per side | 100 | 0 |
| Both increases | 100 | 0 |

The 05:45 joint review and 20-minute extension from 8B are assumptions. Preserve coverage through the actual exchange. The first 20 minutes of Alpha cannot be treated as fully relieved. With eight wash positions per side and later flexible starts, no local job missed its modeled start in this sample. These counts do not estimate real reliability. Compare staggered wash access before expanding the wheel.

### Limits and implementation

The event queue uses the 8B wheel distances, transfer timing and fixed bridge approaches. One shared hub resource handles both directions. Each service lane is available again on completion. Empty repositioning and failure recovery remain unmodeled. Four simultaneous corridor movements, two serving positions per food point, two minutes per portion and 15-minute wash occupancy are fixtures. Kitchen preparation is represented only by serving capacity. Delays of 0–5 minutes and 8–13 minute meals use separate seeded draws. Two willing people finishing at the same food point in the same minute can spend five minutes together. This happened in 47 baseline mornings. Coffee indicates potential co-presence only. No conversation content, identity or individual attendance leaves the study.

The 8B single-seat authorization and personnel checks are assumed satisfied for the connected sensitivity trials. The morning queue models movement and timing only. Three unconfirmed posts remain unresolved in the default run. No live actor participated. The aggregate files change no staffing, canon, observer or room installation.

### Reproduction

Parent a05490cb9a799c499cb996aa3a49e5020aecbfc2 plus this change. Use CanonRec 786b12c5ac0a00ceb06e621bdd43c6840d999290 and CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08.

```sh
export CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic
python tests/ORION__TEST__MORNING_WATCH__v1.0__2026-12-16.py
python tools/ORION__ANALYSIS__MORNING_WATCH__v1.0__2026-12-16.py
```
