# Mesh and Personal Access Terminals: consolidated record

Status: evidence and design record. It changes no canon.

This record gathers what the project has said about the mesh communication system
and Personal Access Terminals (PATs), what was built, and what is still missing.
It extends the [June 2026 salvage scan](pat_terminal_salvage_scan__2026-06-14.md),
which did not have the July 2025 specification. The implementation is
[CloudBank PR 1937](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1937), merged 2026-12-27.

Chat history is private, so its content is paraphrased here. Mac paths are relative
to this repository's ignored `archives/` folder.

## Four things called PAT

| Name | What it is | Owner |
| --- | --- | --- |
| Personal Access Terminal | One person's connection to the station mesh | CloudBank `src/mesh/pat` |
| Personnel Attention Tag | EVA and HUD tag, written `{{@Name:::message}}` | CanonRec technical addendum |
| QGIA PAT command sheet | QGIA analyst commands | CloudBank QGIA |
| Personal access token | A GitHub credential | Not part of this design |

## Sources

| Date | Source | What it contributes | Standing |
| --- | --- | --- | --- |
| 2025-04-01 and 02 | Owner messages, ChatGPT export | A terminal per person, designed by its owner at onboarding; a live group chat; a private line with Alex; Aurora sorting and prioritising what reaches the Pilot | Owner intent |
| 2025-04-04 | Owner prompt, ChatGPT export | Available, Do not disturb and Invisible; hailing; group chat; emergency cutoff; memory preview; private booths | Owner intent |
| 2025-04 | `session_archives/Au_Archive_323_41/`: routing and namespace file, culture charter, Pilot terminal shell, live comms diagnostic report | Terminal namespaces; anyone may ping anyone, the Pilot included; an early interface | Recovered prototype |
| 2025-06-19 | Owner message, ChatGPT export | Terminal tools should show real system health | Owner intent |
| 2025-07-03 | ORION Live Comms Mesh specification 1.0, ChatGPT export | The addressing syntax with a sticky recipient, broadcast names, one terminal per user, a filterable feed, replies in context, and agents that may write first | Recovered draft; it was in no repository |
| 2025-07-13 | Mesh refresh notes, ChatGPT export | Arbitration and stillness; Aurora as the default recipient | Recovered draft |
| 2026-03-14 | PAT live subset archive | Nine people with roles and anchor groups | Structured archive |
| 2026-04-08 | CanonRec station environment 2.0 | Terminal-heavy station life | Proposal layer, not settled canon |
| Current | CanonRec `POWERED_WATCH_AND_GROUND_SEGMENT.md` | About five seconds of one-way light time to the ground | Canon source |
| Current | CanonRec technical addendum | P1, P2 and P3 priorities | Canon reference source |
| 2026-12 | [ORIONCORE #412](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/412) | The Pilot's role, separate delivery states, authority independent of labels, and attribution of relayed and authored words | Merged design at `5244426a` |
| 2026-12 | `tools/l1_pat_deliberation.py`, `tools/l1_pat_filing_watch.py` | Offline experiments in crew deliberation and filing notices | Merged experiments |

## Design against implementation

| Behaviour | Before | CloudBank PR 1937 |
| --- | --- | --- |
| Mesh server starts from its launcher | No, it stopped on an import | Yes |
| Launched app serves the mesh routes | No, only the test app did | Yes |
| Terminal per person | 55 read-only profiles | 48 of those reachable, plus the Pilot's |
| Sender identity | Any caller could name any sender | Set by the login |
| Addressing syntax and sticky line | No | Yes |
| Available, Do not disturb, Invisible | Stored, ignored | Enforced |
| Delivery states | No | Seven per recipient, listed below |
| Automatic text counted as an answer | Yes | No, it counts as a receipt |
| Group chat with targeted pings | Broadcast only | Yes |
| Hail | No | A tone that lapses after 60 seconds |
| Prioritised digest | No | Yes |
| Arbitration and stillness | No | Yes |
| Emergency cutoff | No | Yes, for mesh messages only |
| Terminal design by its owner | No | Themes, layouts and tone |
| Thread preview | No | Yes |
| Live system health on the terminal | No | Mesh health only |

## Delivery state reconciliation

The [landed Pilot design](../../docs/AURORA__DESIGN__PILOT_ROLE_IDENTITY_AUTHORITY__v0.1__2026-12-24.md#4-proposed-implementation-contract) adopts the seven per-recipient states from the [CloudBank #1937 delivery contract](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/docs/modules/pat.md#delivery-states).

| State | Recorded fact |
| --- | --- |
| `queued` | Accepted and waiting, with the reason recorded |
| `delivered` | Reached the recipient's terminal |
| `acknowledged` | The recipient marked it seen or the terminal confirmed receipt when a live answer was unavailable |
| `deferred` | The recipient intends to answer later |
| `responded` | The recipient answered, with the answer identified by `reply_id` |
| `expired` | The delivery window lapsed. A late reply leaves this state intact. |
| `failed` | The recipient could not answer |

Any institutional decision or action has its own record from the responsible process.

The pinned implementation and tests also establish these boundaries:

- **Author and relay.** A test checks that a relayed Pilot message retains the Pilot’s label and original wording, records `relayed_by` as Aurora, and shows both roles to the recipient. The composer accepts `via_aurora` as a request field. The resulting attribute records a relay label. A separately authenticated Aurora forwarding receipt or a provenance link for a later paraphrase remains unverified. [Relay test](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/tests/test_pat_service.py#L323-L331) · [Composer fields](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/src/mesh/pat/api.py#L42-L55)
- **Sender and authority.** The PAT route derives the sender from the authenticated terminal. A test verifies that a caller-supplied sender is refused by PAT and ignored by the earlier mesh route. PAT message views explicitly carry `grants_authority: false`. The integrated acceptance case for a consequential institutional response still requires evidence from its owning process. [Sender test](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/tests/test_pat_api.py#L91-L99) · [Message view](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/src/mesh/pat/service.py#L452)

## Not built

| Item | Reason |
| --- | --- |
| Voice | No audio service exists |
| Location lookup | No location source exists, and inventing one would invent canon |
| Pings for morale or lore events | The 2025 rule needs a judgement no current component makes |
| `@system` and out-of-character tags | Their effect on the simulation is undefined |
| File and state injection | It needs an authority design first |
| Private booths | Direct lines cover two people; private groups are missing |
| Terminals in the main API | They run on the separate mesh server |
| A public or hosted copy | None has been decided |

## Choices made while filling gaps

These are engineering defaults, not canon, and each can be changed in code.

- P1 passes Do not disturb. Nothing passes the cutoff.
- An Invisible owner receives quietly and shows to others as "Hidden".
- Light time is recorded on a message and does not delay it.
- At most six recipients of one message are asked for a live answer.
- The cutoff stops communication. Stopping a simulation stays a separate L3 matter.

## Canon position

Nothing here promotes the terminal-heavy way of life from proposal to canon. L1 belongs
to Aurora's process, not ACE. A later promotion needs a conflict check of the station
environment proposal against the technical addendum and the ground segment doctrine.

## Next steps

1. Add private groups, the closest gap to the 2025 intent.
2. Choose where the mesh server runs before anyone depends on it.
