# Orion 8J · Working complement

Review on #280 at aed3fa8a1c66c712f0130a11818243f7c3a1b6ca. Recommendation for Shepard's next roster review: identify five qualified, released watchkeepers and a sixth relief option before expanding personnel. These are capacities for one continuously staffed post. No names, billets or cabins have been added.

## Qualification evidence

The [crew manifest](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md) lists four supervisors rotating six-hour shifts and training coordinators. The [command matrix](../catalog/orion_command_watch_security_matrix.yaml) identifies the XO, Bridge Operations and qualified shift supervisors as typical sources for Officer of the Watch. The 42-profile trial assigns [Leena Porter](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/characters/ORION.ENTITY.0025__leena-porter.md) to Charlie on six days. She has bridge and scheduling responsibilities. Confirm her watch endorsement and backfill her existing work before assigning her. No four named supervisor appointments or complete watch sign-offs were found in the reviewed records.

Thorne retains permanent command. Shepard owns rosters and assumes acting command when appropriate. A watchkeeper needs a scoped designation, a clear post, an accepted handoff and escalation limits. A supervisor cannot automatically approve major actions. Aurora arbitration and ethics validation still apply.

## A possible six-hour rotation

The command clock below is a separate capacity check. Departmental Alpha, Bravo, Charlie and Delta continue on 8/8/4/4 hours. The clock origins, 15-minute advance briefing and limit of six watches per person per week are trial assumptions. Letters represent interchangeable, already-qualified personnel. Each six-hour post begins at the listed time.

| Day | 00 | 06 | 12 | 18 |
|---|---|---|---|---|
| 1 | E | B | C | D |
| 2 | A | E | C | D |
| 3 | A | B | E | D |
| 4 | A | B | C | E |
| 5–7 | A | B | C | D |

Four people supply 24 of 28 watches under the limit. E supplies the remaining four. Maximum weekly watch duty is 37 h 30 min including briefings. Shortest interval between assignments is 17 h 45 min including week wrap. This excludes all other work, travel and recovery. E's start moves six hours per day. Check sleep before accepting that pattern. A sixth qualified option allows replanning after any one full-week loss known before publication. This does not test an immediate mid-watch replacement. A missed acknowledgment remains unresolved.

The 112 and 120 hours in 8I measure when neither senior officer is scheduled. The supervisor requirement here covers a full 168-hour post independently. Do not sum those demands or presume the supervisors are additional residents.

## Departmental pressure

Minimum people available per shift across seven days, before checking skills. The minima can occur on different days.

| Scenario | Alpha | Bravo | Charlie | Delta | Delta shortfall in person-hours |
|---|---:|---:|---:|---:|---:|
| Rotating leave | 13 | 12 | 6 | 4 | 0 |
| Also Thorne away | 12 | 12 | 6 | 4 | 0 |
| Also one Delta absence day three | 12 | 12 | 6 | 3 | 4 |
| Also five vessel-linked profiles away | 11 | 9 | 6 | 2 | 20 |

The last case deliberately removes the three vessel commanding officers and both ORS-05 profiles by identity, once each. This is a sensitivity test, not a departure manifest. The shortfall assumes three Observatory posts and a distinct watch officer drawn from that same shift. If a separately staffed officer is already available, subtract that demand before planning. The table omits concurrent departmental duties and overlap. Zero does not establish adequate coverage.

| Function | Current evidence and next decision |
|---|---|
| Observatory and science | Lin's absence delayed the 8I handoff. Validate a deputy and three concurrent seat qualifications with science leadership. The manifest's Velin record is a lead for review. |
| Engineering and life support | Tanaka and the Chen mission thread identify responsibility. Confirm duty capability separately for atmosphere, water and systems. The older life-support range of four to six straddles the five-person threshold if one dedicated post must run continuously. |
| Medical | Ren Feldman's current profile supersedes an older recruiting entry for identity. Verify which of the historical six to eight medical staff are aboard and qualified for each duty. |
| Ethics and security | Sato, Noor and Markov have defined responsibilities. Identify duty alternates and determine which functions require continuous presence versus on-call response. |
| Bridge, flight and communications | Protect Porter's dispatch duties and distinguish vessel crews from station crews. The historical four to six hub staff need the same continuous-post check if dedicated. |

The older department ranges, 42 trial profiles, 48 on-station entries and 78 active records have different scopes. [Prior reconciliation](ORION__REPORT__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.md) explains why they cannot be added. No defensible total hiring number follows.

## Companions, facilities and decisions

Archy can preserve a handoff receipt, Oppy check telemetry, Starling draft the handover and check acknowledgment, and RiverThread identify missing intervals. Liora can offer voluntary recreation and report generalized access conditions. None supplies a human seat, signs a qualification or feeds private choices to Command.

The [CanonRec #31 plan](https://github.com/AUo959/CanonRec/pull/31) has 112 single cabins with occupancy unset. Holding 78 and receiving 24 additional overnight guests leaves ten in that stress case only. Retain the envelope until bookings and returning crew are reconciled. Preserve quiet access for staggered midnight relief. The [life reference](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md) establishes a lounge and gym without verified throughput. Replaying 8E with four hypothetical exercise positions gives eight half-hour uses in the night window and four after a ten-minute delay. Test staggered access before sizing an expansion. No attendance is assumed.

Next, Shepard and training coordinators should bind each interval to a qualified primary and alternate, with department heads confirming release from competing work. Housing should independently reconcile occupied and held cabins. Retain separate fields for eligibility, assignment and actual relief.

[Analysis](../tools/ORION__ANALYSIS__WORKING_COMPLEMENT__v1.0__2026-12-16.py) · [Results](../catalog/ORION__RESULTS__WORKING_COMPLEMENT__v1.0__2026-12-16.json) · [Tests](../tests/ORION__TEST__WORKING_COMPLEMENT__v1.0__2026-12-16.py). Run with Python and the 8I companion checkouts including CanonRec #31 and CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Uses the 8F XO roster, 8B plan and eligibility check, and 8E opportunity calculation. Offline fixtures only.
