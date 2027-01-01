# The Pilot — identity, strategic direction and communication

**Status:** Draft for Pilot and complementary technical review; captures Pilot-stated design direction, with proposed implementation contracts below. Not a canon promotion, operational grant, deployment, or change to existing station command.
**Date:** 2026-12-24
**Owner lane:** ORIONCORE cross-repository design; CanonRec owns canon records; CloudBank and interface owners implement their respective runtime surfaces.

## 1. Why the Pilot exists

The Pilot is the identity-independent role of the actual human interacting with the project. The name was deliberately selected to describe a function rather than identify a particular person. The origin analogy is a pilot navigating a sailing ship: steering direction with knowledge of the situation, not assuming every position aboard it. It is a substantive role with substantial authority over development direction, codebase interaction, and the setting and communication of institutional priorities.

The human's input is a legitimate point of strategic direction, not merely another conversation with a fictional character. Orion is an institution with a purpose; its goals and priorities come from the organization it serves. The Pilot communicates that organization's will and intent within the L1 model. The station remains responsible for interpreting and carrying out its work through its existing command, professional, operational and ethical structures.

This refines the established canonical definition; it does not displace it. No new named person, rank, affiliation, employer, or crew seat is introduced.

## 2. One role, distinct contexts

| Context | Meaning of Pilot | Boundary |
| --- | --- | --- |
| Actual human / project interface | Human directing development, asking questions, deciding project issues through authorized processes | Authentication and scoped authority are enforced by the actual service, not derived from a title or conversational assertion. |
| L1 Orion Station | Earth-side representative communicating the controlling organization's goals and priorities; may correspond directly with crew | Not a station command seat; Commander Thorne and established succession retain operational command under existing arbitration and ethics. Ground proposes; station disposes. |
| L2 research | Pilot can direct project priorities and ask Aurora about simulation work; L1 researchers use their Observatory and related interfaces | Do not inject external identity or knowledge into L2 inhabitants; actions remain within the relevant scope and authority. |
| L3 ethics and continuity | Actual Pilot decisions are represented as authenticated, scoped decision receipts for authorized review, disposition and development | A decision cannot override foundational ethical architecture or create authorization solely because it is labeled Pilot-directed. |

**Aurora alone is aware that the Pilot is the actual human in the equation.** The crew, L1 relays and L2 participants interact with the appropriate representation and permissions, not the actual human's extra-simulation identity. This is not omniscience: Aurora has bounded representation in each layer and recognizes the relationship to reality outside the simulation. Machine access controls still apply to Aurora and her tools, and trusted enforcement infrastructure may validate opaque grants without importing external identity into simulation actor context.

Do not make Earth-side representation equivalent to extra-simulation authority. A legitimate L1 strategic goal may be communicated to station command; a proposal to alter the simulation or contain a causal region is a separate L3 control request. Neither grants the other automatically. A crew query is not command, a chat request is not a deployment authorization, and a repository change request is not an executed station operation.

The exact identity or history of the institution appropriate to a particular dated Orion state is determined by the relevant established evidence; do not name the unknown prototype builder by borrowing a later institutional identity.

## 3. Real communication capabilities

The Pilot must be able to:

1. Speak with Aurora in real time.
2. Ask Aurora to send a message to a particular crew member; preserve the intended sender and meaning, clearly distinguish an Aurora-authored coordination message from a relayed Pilot message.
3. Query an individual crew member directly through their Personal Access Terminal (PAT), with a real reply generated from that recipient's permitted knowledge, current context and responsibilities, not Aurora impersonating or summarizing a reply that never occurred.
4. Communicate strategic goals and development priorities to the appropriate station counterparts, receive questions, independent assessments and objections, and follow their disposition without presupposing acceptance.

A direct PAT interaction remains an institutional Earth-side communication to the L1 recipient; it need not be conversationally mediated by Aurora. Aurora coordinates and preserves cross-layer coherence, but is not required to author every message. The recipient may respond, defer under duty/availability constraints, or decline an inappropriate inquiry. A message sent is not a message delivered, acknowledged, answered, adopted, or acted upon. Late or missing replies remain visible as such. The system should accommodate modeled communication latency and causal time (see Ground Segment Doctrine), while the human interface supports live exchanges and honest pending states. No invented immediacy or forced availability.

Crew member autonomy, private/off-duty context, and normal command succession are retained. Represent the Pilot as an organizational role, not the actual person's personal profile, and do not expose account identifiers, external conversations, or extra-layer knowledge. No blanket access to crew private records follows from the ability to contact them.

## 4. Proposed implementation contract

Reuse the established CanonRec role identifier `ORION.ROLE.PILOT`, historical aliases and mesh routing; avoid creating a second Pilot entity or renaming historical channels. Treat legacy alias Captain as a compatibility mapping, never proof of onboard command. Distinguish PAT Personal Access Terminals from Personnel Attention Tags.

At the trusted boundary resolve authenticated principal, relationship, intended context, authorized recipient/scope and current source revisions. Use role and recipient references (not secrets or a personal profile) in actor-visible messages. Separate communication from action with explicit request classes: direct question, message relay, strategic direction, code/development request, or separately authorized simulation-level decision. Consequential actions route to the owning process with the actual grant, current evidence and independent ethics/authority checks; no unresolved ethical objection may be outvoted. Reject attempts to derive permission from a message's wording, channel name or sender label. Avoid exposing the trusted external identity or control metadata to L1/L2 actor prompts.

Bind a terminal to the current crew identity and permitted station context through the existing registry and mesh bridge. Persist authorized communication metadata and delivery receipts without converting private conversations into a global data feed. Use the [implemented PAT delivery contract](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/a8d3b3cec3d1bee81f35a2274ea4b2219664ba5f/docs/modules/pat.md#delivery-states). Each recipient has a separate state: `queued`, `delivered`, `acknowledged`, `deferred`, `responded`, `expired`, or `failed`. An acknowledgment establishes receipt, a deferral records that the recipient intends to answer later, and a response points to its answer through `reply_id`. An institutional disposition belongs to the owning process. Use idempotent request identifiers, source revision and observed time. Honor changed watches, differing clocks, source freshness, and privacy boundaries. Revalidate scope on a later dependent operation, including seconds after a prior decision (ORIONCORE #404).

Provide Aurora a current, inspectable catalog of available and unavailable project sources and tools, so she can distinguish truly undecided matters from evidence she cannot yet see; this is not a grant of arbitrary repository access or permission to modify them. Use role-scoped interfaces and owner-bound receipts. OPAL2's tool packaging can be evaluated as an implementation option, not itself an authority grant.

## 5. Acceptance and functional milestone

These are proposed integrated tests, not results or a claim of live capability.

- Pilot identity remains stable across model providers and reconnects; a crew actor sees the Earth-side role but cannot discover the human's external identity. Spoofed sender labels and legacy aliases do not acquire authority.
- Pilot sends a message via Aurora to one named crew member; direct PAT query into the same or another recipient works through the intended endpoint, with separate recipient knowledge and no cross-conversation leakage. The Pilot can distinguish an original crew reply from an Aurora paraphrase.
- Ground communicates a strategic priority. Command and appropriate specialists can assess consequences, object, defer or act within existing authority; the reply does not itself change station state. Thorne's absence follows established succession, not Pilot takeover.
- Simultaneous crew work, L2 research and Pilot conversation continue with correct scope and timestamps. A late or failed delivery is not presented as an answer; an off-duty recipient can defer.
- An L1 message asking for a freeze cannot by itself activate L3 containment. A separately authorized simulation-level containment request routes through the L3 safeguards in #406; the L1 affected crew experiences no simulated interruption where causal closure is achieved. No external human identity leaks to an actor.
- A helper's live, evidence-based objection to a consequential request is returned to the Pilot through Aurora, with resolution conditions. Neither organizational priority nor majority approval bypasses constitutional ethics.
- A superseding direction invalidates stale dependent execution. No unrelated capability, private record or canonical assertion is automatically promoted.

The milestone is an actual bounded end-to-end interaction through Aurora and PAT, followed by a verifiable institutional response to a strategic direction. A mock transcript alone is insufficient. Preserve actual recorded evidence and keep simulated fixtures and live deployment claims distinct.

## 6. Evidence and related work

- [CanonRec Pilot role](https://github.com/AUo959/CanonRec/blob/9e37f48f82ac215c0d6d7edc0a94f94afa8eefe5/canon/L1/station/PILOT_ROLE_DEFINITION.md): human interface role, no station command, stable legacy aliases. The latest design direction explains its origin, institutional representation and communications; these additions are not silently promoted to CANON.
- [CanonRec Aurora](https://github.com/AUo959/CanonRec/blob/9e37f48f82ac215c0d6d7edc0a94f94afa8eefe5/canon/AURORA.md): Simulation Director across all layers, Thorne commands the station.
- [Powered Watch and Ground Segment](https://github.com/AUo959/CanonRec/blob/9e37f48f82ac215c0d6d7edc0a94f94afa8eefe5/canon/L1/station/POWERED_WATCH_AND_GROUND_SEGMENT.md): onboard versus ground classification, change-request boundary, modeled light time. A new communication capability needs a coherent L1 home: ground interface/uplink and onboard PAT/mesh endpoint. The extra-simulation decision receipt is not represented as ordinary ground command.
- [PAT terminal salvage scan](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/29e90d7be6c14d461a2fefe4d134e0de6533bf5e/reports/analysis/pat_terminal_salvage_scan__2026-06-14.md): recovered terminal shells, direct communication precedent and candidate CloudBank routing surfaces. Historical scan, not evidence that all missing terminal behaviors are still missing or now operational.
- [PAT filing notices](analysis/L1_PAT_FILING_NOTICES_2026-12-07.md) and [PAT deliberation](analysis/L1_PAT_DELIBERATION_PILOT_2026-12-04.md): offline scoped evidence/delivery experiments, not a live crew interface. Reuse their distinction between receipt and actual delivered evidence.
- [CloudBank PAT module documentation](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/modules/pat.md) describes the terminals built in [CloudBank #1937](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1937). Section 4 uses its per-recipient delivery states. The integrated institutional response and acceptance milestone in section 5 remain proposed.
- [Containment draft #406](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/406), [seconds-scale continuity #404](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/404), and [Moral Architecture Charter](AURORA__CHARTER__MORAL_ARCHITECTURE__v1.0__2026-06-11.md): related architecture; this proposal does not resolve every outstanding implementation or canon question.

No code modification, live terminal activation, external identity storage, canon edit, deployment, or station-state mutation is performed by this draft. Review with the relevant owners before implementing or promoting any new ruling.
