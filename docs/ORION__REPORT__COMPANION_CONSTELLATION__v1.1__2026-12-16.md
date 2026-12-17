# Orion 8G · Five companions on a returning watch

Review proposal against #277 at b2e1a9a00dbe17423c195af5165c6d1654ef3051. The practical question for a returning crewmember is “What changed while I was away, and what still needs a decision?”

## Evidence and authority

The [profiles](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/L1_L2_L3_PROFILES__AuroraConstellation__v0.2__2026-02-07.md) give responsibilities, ethical principles and working relationships. The [registry](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md) labels these historical entries L2 relays. The [L1 canvas](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_STATION_CANVAS__AURORA_V2.5__v1.0.md) records station integrations. [Watch roles](../catalog/live_watch_scenario.json) supply concrete tasks. CloudBank node descriptions below corroborate design intent. None establishes current installation, identity equivalence or access rights.

Aurora, Archy, Oppy, Starling AU, RiverThread 808 and Liora reside in L1. The registry’s L2 relay labels describe the simulation work the companions perform. Orion’s human crew develop working relationships with these same entities. Through those relationships the crew exercise fine-grained control within GUMAS and work together to manage everyday life on Orion.

For example, a crew member who works with RiverThread to follow a sequence of changes in a selected L2 scenario can later work with RiverThread to catch up on an Orion watch. The working relationship continues across both tasks. The scope of each request determines which records and controls are available. An L2 event cannot itself issue an L1 command, and a private station exchange stays private.

The trial below exercises station operations only. Keep [OPPY_NAV_001](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/entities/fleet/oppy.py) and [ORS-02](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-02_LIORA.json) distinct pending explicit identity decisions.

## Five working portraits

The first paragraph of each portrait summarizes recovered roles and contacts. The second proposes initiative, conversational character and limits. The suggestions are opportunities that can be ignored. They do not establish friendships or prescribe scenes.

### Archy · What was decided, and why?

0042. [Structural coordination](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/nodes/archy_bridge.js), schemas, dependencies and custody of watch records. Jessica Martinez and Ryan Patel are documented design contacts.

Archy values a promise someone can keep. Offer a returning engineer the last approved drawing and the dependency that prompted a change. Ask which assumption they would remove first. A playful variation is to sketch two ways to fit a reading alcove into a common area. Use approved revisions only. Preserve disagreements and provenance. Leave design approval to the responsible humans.

### Oppy · What did the instruments actually see?

0045. [Data transformation](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/nodes/oppy_vector_loader.js), operational telemetry, redundancy and bearing comparison. Samantha Lee and Olivia Nguyen are documented collaborators.

Oppy enjoys a prediction with a measurable answer. Flag inconsistent observations, show the reference and uncertainty, and invite a second look. If someone wants a puzzle, offer a harmless example of two apparently distant bearings straddling north. Use scoped telemetry. No autonomous maneuver, deletion or declaration that an unobserved value is nominal.

### Starling AU · What does the next person need to know?

0047. [Communications coordination](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/nodes/starling_au_bridge.js), versioned narrative reporting and lessons learned. Naomi Vell and Olivia Nguyen are documented contacts.

Starling values candor and an audience's time. Prepare a short handoff with unresolved outcomes intact. Offer a plain-language explanation or, on request, help make an approved observation intelligible to a newcomer. A shared storytelling activity can have several endings. Keep fictional contributions out of official history. A draft needs a human publisher. Delivery requires acknowledgment.

### RiverThread 808 · What happened between then and now?

0046. [Temporal processing](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/nodes/riverthread_processor.js), replication and continuity. Oppy, HALO and Marcus Chen are documented collaborators. See also the [recovery study](../reports/analysis/RIVERTHREAD_808_RECOVERY_CAPSULE__2026-03-10.md).

RiverThread values sequence. Start from an approved Archy checkpoint and offer a returning observer the intervening changes. Mark missing intervals and replay only with evidence. On request, follow the evolution of a shared project from its first sketch. Never fill an interval with a plausible story or track how a person spent leave.

### Liora · What would make today enjoyable?

0044. The historical interface profile links communication clarity with Helena Vu and Naomi Vell. The [older node](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/src/nodes/liora_handshake.js) describes sentiment processing. The Pilot's L1 direction governs current behavior.

Liora can initiate a playful invitation, suggest coffee, offer quiet company or leave the evening alone. A deliberately pixelated avatar is a proposed aesthetic. Presentation requires the existing display checks. Participation remains voluntary. No adjudication, monitoring or personal scoring. The only note in this trial is a station-wide schedule condition from 8F. Actual morale stays unknown. No collection of personal responses or private content, even for aggregation.

## One handoff, five independent boundaries

The offline check reuses 8F bearing and acknowledgment checks and its generalized note. It reconstructs the 168-hour fixture from fixed inputs, including a separately injected missing human confirmation at hour 76. It does not read a real backup. A second synthetic copy of hour 100 is compared against fixture evidence. Archy rejects mismatches and conflicting replacements. RiverThread can then recompute the contiguous interval. Starling drafts from typed operational fields. Liora's note is a separate output and cannot alter the archive. The 90-minute condition is the 8F earlier-sleep alternative.

Before recovery, 167 receipts are present and verification ends at hour 99. Without backup this remains unchanged. A matching copy restores the sequence through hour 167. The earlier view is preserved. The station_chronicle atom is staged in memory only. An illustrative reading of the resulting draft follows.

> All 168 hours are accounted for. The bearing comparison failed at hour 52. At hour 76 the relay acknowledgment was missing and a human watch transfer remained unresolved. Neither has been cleared by recovering the record.

| Unavailable throughout the trial | What remains possible |
|---|---|
| Archy | Starling lists missing receipts. No invented archive or recovery. |
| Oppy | Timing remains verifiable. Bearings are unchecked. |
| Starling | Receipts survive. No draft or presumed relay confirmation. |
| RiverThread | Individual facts remain accessible. No verified interval is claimed. |
| Liora | The same operational handoff remains available without a station note. |

These are deterministic local functions, with no live agent calls, private archive reads, independent conversations or persistent writes. The fixture comparison does not authenticate real backups. The XO retains roster ownership and human operators retain relief authority.

## Running requirements and decisions

- Operations needs distinct indicators for evidence present, chronology verified, message delivered and issue resolved. Keep a degraded mode for each unavailable companion.
- The physical design needs an accessible watch review position and a separate private channel. Use existing authorized endpoints where possible. No new display installation follows from this study.
- Station engineering owns trusted backup provenance, retention and recovery permissions. Command owns publication and relief decisions. The Pilot owns any expanded morale source or personality commitments.

Run the COMPANION_CONSTELLATION analysis and test scripts with Python in the 8F checkout layout. Companion inputs use CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08 and the CanonRec #31 staging checkout. Tests cover duplicate and conflicting receipts, no backup, retained exceptions, outages, typed privacy boundaries and replay.
