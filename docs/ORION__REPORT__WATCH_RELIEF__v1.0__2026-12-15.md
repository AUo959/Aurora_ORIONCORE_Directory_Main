# Orion 8B · Changing the Observatory watch

**Offline study • Delta to Alpha • 15 December 2026**

Keep the 06:00 watch boundary. Trial first-watch food pickup from 05:20, authorize incoming briefing duty from 05:45, and budget outgoing coverage through 06:20 if needed. Release the outgoing observer when both confirm the exchange. This proposal changes neither shift records nor galley hours.

[Results](../catalog/ORION__RESULTS__WATCH_RELIEF__v1.0__2026-12-15.json) · [Model](../tools/ORION__ANALYSIS__WATCH_RELIEF__v1.0__2026-12-15.py) · [Checks](../tests/ORION__TEST__WATCH_RELIEF__v1.0__2026-12-15.py)

## Evidence boundary

There is no verified live relief. The baseline cannot demonstrate the match at the single residential hub. Granting only that match leaves the unverified Deck A collar. Neither case reaches the bridge. A standing Delta observer is a starting fixture. The model cannot prove how that observer originally arrived or whether the real post is staffed.

The [residential plan](https://github.com/AUo959/CanonRec/pull/31) provides 112 single cabins and a sector 6 pickup point. Crew-life service opens at 06:00. The [life reference](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L213-L229) puts coffee at 05:30. This does not establish earlier breakfast. Waiting for breakfast and eating before going to post yields a conditional 06:19 arrival. The earliest completion is 06:34 with extended coverage. Breakfast after taking watch would require separately staffed meal relief.

The 8A.1 reader checks all 42 identities. crew_life assigns synthetic shifts. Two distinct keys test CloudBank PersonnelRecord, StaffingSeatRecord and StaffingRunState through the 8A.1 candidate check in isolated single-person queries. No named person gains an appointment. This is one post, with no concurrent passenger flow or other seats simulated. The 8A.3 time query reports acting responsibility separately from permanent command. Generic runtime handoff events carry no authority here.

## One conditional morning

A1-07 is the example starting door. This run assumes a 05:25 sector 6 opening and two affirmative fixture responses. Delta remains responsible while Alpha travels and during the briefing.

| Crew clock | Event |
|---|---|
| 05:00 | Alpha wakes. Five minutes to prepare to leave the cabin. |
| 05:06 | Arrives at sector 0 hygiene facilities. |
| 05:21 | Dressed and ready. Walk to sector 6. |
| 05:25–05:35 | Breakfast. |
| 05:37 | Returns to the sector 0 spoke. |
| 05:41 | Reaches the stationary side via the matched transfer fixture. |
| 05:42 | Deck A lobby. |
| 05:44 | Arrives at the observer position. |
| 05:45–06:00 | Joint review of watch state and outstanding work. |
| 06:00 | Both confirmations available. Alpha assumes responsibility. Delta departs. |
| 06:07 | Delta reaches the residential wheel using the reverse route. |
| 06:09 | Breakfast is reachable if selected. Rest and no response remain possible. |

The outgoing session receives options privately after return. A test fixture selected breakfast. Another supplied no response. Their shared outputs were identical. No independent actors, personal dialogue or attendance records were used. Travel delays, responses and task durations are controlled inputs. No observed enjoyment or crew preference is implied.

## What changes the outcome

| Change from 05:25 case | Earliest transfer if separately covered |
|---|---|
| Five extra minutes for a conversation | 06:04 |
| Twenty-minute breakfast | 06:09 |
| Eight-minute hub wait | 06:07 |
| Five minutes of unfinished analysis | 06:05 |
| No pre-shift duty | 06:15 |
| One approach closed | 06:00 |
| Both approaches closed, wrong post approval or missing confirmation | No transfer |

At the end of authorization an unresolved post is shown as uncovered. There is no automatic extension or automatic departure. With an explicit ten-minute extension and the eight-minute queue, Delta still holds responsibility at 06:00. The exchange completes at 06:07. This preserves the 15-minute [7M briefing assumption](ORION__REPORT__INHABITED_OBSERVATORY__v1.0__2026-12-14.md) only. The old central gallery is retired. An interrupted or failed exchange requires a fresh decision outside this trial.

## Sensitivity to residence and timing

All doors were evaluated independently. Rows A and B mirror each other. Times are rounded up separately for each walking leg. Counts represent reachable starting positions, never a headcount or probability.

| Opening | No queue | 5 min queue | 10 min queue |
|---|---:|---:|---:|
| 05:20 | 0 | 2–3 | 7–8 |
| 05:25 | 0 | 4 | 9 |
| 05:30 | 4 | 9 | 14 |
| 06:00 regular galley | 34 | 39 | 44 |

Cells show extra minutes of Delta coverage required beyond 06:00. In the 05:20 combined trial add a five-minute encounter, eight-minute queue and five-minute analysis extension. A 15-minute allowance covers 72 starting doors. Sixteen covers all 112. The recommended 20 is an illustrative rounded allowance with four minutes left in the slowest case. The sharp threshold is sensitive to rounding. Protect sleep and count the added work when planning rest and duty limits.

## Physical assumptions and outstanding decisions

- 67.07 m floor radius at 2 rpm. Sector-centred services, symmetric cabin pitches, nearest hygiene and transfer point, 1 m/s walking. No waiting for wash facilities. Ground access to an available spoke is assumed.
- [7X](ORION__REPORT__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.md) supplies radial travel and matching time. Trial allowance adds two minutes for doors and checks. The hub flag supplies all release prerequisites together. There is no proof of installed equipment, throughput or independent escape.
- Use 30 m of crew lane to the lobby, one minute for a hypothetical collar, then [7V](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md) bridge approaches at the 8 m rise. The return assumes unchanged availability and no queue. The lower chamber never serves as a bypass.
- Architecture owns the missing transfer and pressure connections. Operations owns appointments, timed overlap, actual consent, food service and the relief fallback. Next test a shared queue of multiple posts with opposing traffic before treating this allowance as adequate.

## Replay

Use parent 21782fed2e8a6a4621988087956584d66351e4ef plus this change. CanonRec must include the [residential draft](https://github.com/AUo959/CanonRec/commit/786b12c5ac0a00ceb06e621bdd43c6840d999290). Use CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Run from the control-plane root.

```sh
export CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic
python tests/ORION__TEST__WATCH_RELIEF__v1.0__2026-12-15.py
python tools/ORION__ANALYSIS__WATCH_RELIEF__v1.0__2026-12-15.py
```

JSON uses elapsed crew minutes from midnight. Sweep keys pair service opening minute with queue minutes. No canon, deployment or live staffing writes.
