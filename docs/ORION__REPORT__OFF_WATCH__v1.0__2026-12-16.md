# Orion L1 · 8D · Life off watch

Review study for 14:00–02:00 station time. Keep the evening free even when nobody uses the lounge. Maya Shepard, as second-in-command, owns roster revisions. Crew own the time released. A cancellation releases the room and leaves the rest of the evening open.

## Proposed roster revision

Using the 8C issuer with isolated window settings preserves the 42 provisional assignments, sleep, cover and local starts. Authentication remains upstream. No roster is written. The old four protected intervals had zero pairwise intersection. Ordinary free time could still overlap.

| Watches | Protected interval | Evidence |
|---|---|---|
| Alpha and Delta | 15:30–17:30 | All 21 assignments have personal time at 16:00. Even budgeting 15 minutes each way leaves 90 minutes, including 16:00–17:00. |
| Bravo and Charlie | 02:30–04:30 | Duty and sleep check only. Verify practical access next. |

The proposal leaves the other four watch pairings without guaranteed overlap. Preserve existing friendships by allowing requests to move free periods through the XO without collecting the reason. Recheck coverage and rest. Avoid assigning anyone a social partner.

## Offline experiment

100 matched seeds per condition. Counts measure shared room-hours including meals. A two-hour film counts twice. These are sensitivity checks with invented probabilities. They cannot estimate real preferences or Liora's effectiveness.

| Condition | Shared room-hours |
|---|---:|
| No invitation | 631 |
| Lounge canceled at 20:00 | 532 |
| Optional screen with acknowledgment | 633 |
| Acknowledgment withheld | 631 |

Seed 2 produced two or more returning sessions at 17:00 continuing the 16:00 film without an invitation. Seed 8 lost the 20:00 coffee block under cancellation and the earlier history stayed intact. Every baseline seed produced some shared time. A separate all-silent fixture produced none. This difference warrants testing less sociable assumptions. No success target applies.

8B crew_life supplies hourly eligibility from a fresh initialization. This does not carry individual morning fatigue forward. The windows protect opportunity and never trigger behavior. Each synthetic session draws separately from six private alternatives and three lounge activities. After sharing it has a 50% chance to repeat before considering an offer. Liora has an 18% hourly chance to request a single presentation before 23:00. Eligible sessions considering it have a 25% chance to take the suggestion. These are fixtures, with no independent human or model sessions. Rest pauses further choices until sleep or duty. The trial reserves approaches to duty and limits late lounge events. Hours 24 and 25 mean midnight and 01:00.

One provisional lounge slot is allocated among activities with at least two willing sessions. The reviewed draft's shared_activity validates presence and creates a transient chronicle atom. Only hour, room and activity enter the sample. Meal co-presence uses separate 30% choices during meal service with a minimum of two. Exercise has four provisional slots per hour with a private wait outcome. Projects and solitude stay local. Earth requests end unconnected. No link, hardware grant, throughput or physical room capacity is established. Private check-in tests cover the display callback boundary only.

## Running requirements

- Operations must preserve relief and allow a missed meeting to stay canceled. Liora has no roster authority or participation data feed.
- Physical design needs a timed route between duty exits, residences and common spaces. Check transfers across rotating sections and measure the slowest return. A one-hour visit fits this window when total travel and waiting stay within 60 minutes.
- Allow a direct quiet route home past occupied social areas. Check exercise access, sound isolation and meal service during the night watch before sizing rooms.

## Reproduction

Base #274 at d2cf4f42fd7358dde6a5896dbf1c9bcd664be89a. Companion inputs CanonRec 786b12c5ac0a00ceb06e621bdd43c6840d999290 including #31 and CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Set LIORA_PORT to a separate copy of [the reviewed fixture](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/7293c27d14fe97f2c1518e27d49e5d9125eedc7f/tools/crew_life.py). The existing 7B loader checks its digest. Run the 8D analysis and test scripts with Python from the repository root. Without the fixture the comparison refuses regeneration and four tests skip. No production dependency or observer change.
