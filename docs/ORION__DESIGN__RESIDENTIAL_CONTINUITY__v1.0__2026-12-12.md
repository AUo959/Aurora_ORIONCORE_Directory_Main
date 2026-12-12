# Orion P4B | Living aboard Orion and getting home

**Recommendation for review.** Reserve recurring return access for long-serving core personnel. Assess a shared inter-orbit service before commissioning a station-owned liner. Keep an independent direct service option in the comparison. The evidence supports an industrial relationship with another facility. It does not establish a passenger network.

## Authority and scope

The Pilot confirmed longer assignments for core personnel on December 12, 2026. Length, headcount, renewal, rights, employer and permanent residence remain open. No individual has been assigned a tour. A simulation year below is 360 days, two windows of 180 days. The cadence is a study variable borrowed from freight, not an observed passenger timetable.

P4B is stacked on #205 at 21dfd5cbb14f7f14859a116d98f0dbfc5bbdec19. The companion register pins CanonRec 8e850e0 and CloudBank 2b0a7a2. The CloudBank main refresh to acd1857 showed no changes to these fleet designs. P4 checks the sources used for occupancy, materials and shuttle specifications. P4B verifies the fleet receipt, all its design files and the support and symbolic sources before evaluating capacity. Source file names, line ranges and hashes are in the register.

## Fleet reconciliation

There is no verified, complete current L1 passenger registry. The following union distinguishes the 12 CloudBank projected identities from three additional support assignments in CanonRec. IDs for groups are not hull counts. Family names and command billets do not allocate human travel capacity.

| Asset | What can contribute | Constraint on passenger service |
|---|---|---|
| ORF-01 Constancy | Four guest berths, long-duration accommodation | Flagship duty, eight operating posts, propulsion and return approval remain open. P4's ideal two-leg specific impulse screen spans roughly 7,136–8,890 s. |
| ORS-01 Helios | Command liaison and possible local medical transfer | Typical three crew. Emergency maximum six does not yield three routine tickets. |
| ORS-02 Liora | Survey and research | No spare guest allocation. This vessel name is separate from Liora's station role. |
| ORS-03 Archimedes | Construction, interface maintenance and repair | Preserve engineering availability. Readout range 320,000 km conflicts with design 120,000 km. No passenger credit. |
| ORS-04 Pioneer | Four operators and up to eight passenger pods | 280,000 km design range. Passenger configuration competes with freight. Do not add full freight payload. |
| ORS-05 Lacewing | Three operators plus four guest seats | 420,000 km range. A 40-day maximum and atmospheric design do not qualify a complete Earth flight. |
| ORP-1 Alpha Surveyor and ORP-2 Beta Array | Survey and relay | No passengers. Communication support requires separate availability. |
| ORD-1 Gamma Swarm, ORD-2 Delta Scout, ORD-3 Shadowfax, ORD-4 Wisp | Autonomous maintenance, reconnaissance, audit and courier roles | No human seats. No delegation of human decisions. |
| Guardian Sentinel, Logistics Alpha, Repair Tender Beta | Operational support, cargo and maintenance, respectively | Named command records corroborate roles. Crew complements are not guest places. Neither a cargo pod nor a rotation status proves passenger carriage. |

Review the CloudBank fleet authority receipt before reconciling the legacy entries. Aurora Prime, Insight Runner and the eight NCC-S101–S108 personnel shuttles remain historical leads. The other three legacy names overlap the support roster. No legacy seats are added. Likewise Starling-AU, WISP-07, TESSERA-04, LACEWING-03 and GUI-HUB-01 are identified as symbolic craft in the persistent fleet module. Escape pods are not Earth-return bookings. Do not count the same human twice across ship and station rosters. The crew manifest includes overlapping names and nonhuman entities.

**Verified end-to-end capacity is unknown.** The conservative booking ledger credits zero confirmed places. It is a test of evidence, not a claim that historical travel was impossible.

## Residential demand

Use the historical 48-resident snapshot as a workload example. Split it evenly between long-service core and rotating posts. Stagger the initial relief dates evenly in each group. A matched pair means one person coming in and one leaving. The following counts exclude visiting staff, leave, other facilities and reserve.

| Core years | Rotating years | Mean exchanges per window | Peak with even staggering |
|---:|---:|---:|---:|
| 4 | 1 | 15 | 15 |
| 6 | 2 | 8 | 8 |
| 8 | 2 | 7.5 | 8 |
| 10 | 3 | 5.2 | 6 |

In the six/two illustration, each window exchanges two core and six rotating personnel. Across 12 windows this is 96 return requests compared with 288 if all posts rotate every year. The request calendar is fixed. A backlog measures unmet service obligations relative to plan. It is not a count of unique stranded people or a simulation of involuntary extensions. When a handover slips, a live personnel system must renegotiate subsequent dates.

With 10,000 independent random initial phase assignments at seed 42, the six-year peak was 12 at the median and 15 at the 95th percentile. Eight rotation pairs per window covered every deadline in zero sampled calendars. Twelve covered 65.32% and sixteen 99.04%. Deliberately staggering the first assignments matters. This experiment varies timing only. No probability of a real contract length or passenger emergency is inferred.

## Service options and disruptions

All capacities below are **per direction** and exclude operating crews. Only the four-berth test uses a documented cabin count. Larger numbers are requirements on a proposed service, possibly several vessels. Seats are indivisible. The neighbor's demand is hypothetical.

| Option | Places | Other facility | Leave and temporary cover | Protected | Routine rotation pairs | Result under even staggering |
|---|---:|---:|---:|---:|---:|---|
| Constancy alone | 4 | 0 | 0 | 0 | 4 | 48 outstanding after 12 windows even if every mission were available |
| Dedicated service | 12 | 0 | 2 | 2 | 8 | Meets regular dates, no spare routine capacity |
| Shared service | 16 | 4 | 2 | 2 | 8 | Same routine capacity. One cancelled departure leaves a rolling eight-request queue. |
| Expanded shared | 20 | 4 | 2 | 2 | 12 | After one missed departure the queue falls from eight to four to zero over the next two departures. |

One missed window in the expanded case still makes 12 rotation requests late. Six other matched pairs lose service in that window and require separate rebooking. Those six are not silently added back to the rotation queue. A two-window hub closure in the 16-place case leaves 16 pending. At the 95th-percentile random peak, 15 rotation pairs plus eight other allocations require 23 places each way. A 24-place option is worth comparing with timing agreements and contracted relief flights. It is not an installation or purchase.

### Leave and return commitments

A protected place is capacity held back from the routine schedule, not a medical berth. Two matched leave pairs in steady state can cover one resident leaving with a substitute arriving and one resident returning while their substitute goes home. That supports only one new leave start per window on that pattern. A longer tour never implies consent to forgo leave. For a core group of 24, one Earth leave per person per six-year tour would require two starts per window on average, hence four steady-state matched pairs if every absence needs a substitute. Add two places each way to the illustrative budgets or establish cross-qualified internal relief.

**Full-leave stress case.** With four matched leave pairs, four neighbor allocations and two protected places, a 24-place trunk retains 14 routine places. That covers every rotation deadline in 92.77% of the randomized calendars. A 25-place service retains 15, covering 97.12%. After one cancellation the 24-place case reduces the evenly staggered routine queue from eight to two to zero. Eight missed neighbor and leave pairs still need rebooking. These are proposed service levels, not a hull order.

At a 180-day interval and illustrative 60-day cruise each way, a returnee reaches Earth roughly 60 days after departing Orion. Boarding the next Earth departure 180 days after the previous Earth departure can leave only about 53 days at Earth before recovery, launch preparation and transfers are deducted (60 out + 2 transfer + 3 handover + 2 transfer + 60 back = 127). This distinction matters for family life. A missed connection can add a full window. A permanent resident could still request Earth travel, dependent care, reassignment or repatriation. No family occupancy or civilian travel entitlement is presumed.

## Constellation as a testable network

1. **Ground segment.** Earth launch, descent and recovery providers remain unidentified. A personnel sponsor must guarantee a funded return, substitutes and an alternate operator before outbound travel. The sponsor's identity is unknown. Northrop-Shimizu's equipment relationship does not establish employment of Orion crew.
2. **Earth orbital handoff.** Direct docked transfer is the minimum proposed interface. A depot, passenger terminal, fuel service or rescue craft must be demonstrated independently. The Gateway career entry is historical experience.
3. **Shared trunk.** Test a common carrier serving Orion and another facility. Charge four places each way to that facility and require its own transfer, accommodation and emergency plan. A guaranteed through seat with unconfirmed onward transport remains an incomplete itinerary.
4. **Local interchange.** A hypothetical node could separate long-haul vessels from the station's busy receiving ports. It adds a dependence on power, crew, compatible berths, life support, communications and an alternate rendezvous. Compare against the carrier waiting near Orion without a permanent node. No new name or coordinates are assigned.
5. **Known industrial lead.** OMC-7 at unspecified L5 provides the strongest facility lead. The 72-hour parts promise is no evidence of passenger accommodations. With Earth–Moon L5 assumed, P2 nominal separations from EM-L4 and EM-L2 are about 665,800 and 420,387 km. Solar candidates are over 1.1 million km away even at the closest phase. None satisfies a simple unrefueled local round trip in either shuttle. EM-L5 itself shares the reference point only. If OMC-7 is at Sun–Earth L5, all candidate sites are far outside this local shuttle screen. No site selected.

### Ten people between carrier and Orion, each direction

A nominal shared visit brings eight replacements and two leave movements. Four neighbor places do not arrive at Orion. The two protected places remain empty in this test. A single movement direction includes empty positioning back to start. Use two times separation divided by quoted cruise speed (180 m/s Pioneer, 165 m/s Lacewing), plus six illustrative handling hours per round trip. Pioneer has an 18-hour minimum cycle in this model. Apply the published range to the full round trip. Simultaneous operations presume separate operators, independent ports and no duty conflicts.

| Separation | Pioneer alone | Lacewing alone | Parallel example | Two-day allocation |
|---|---:|---:|---:|---|
| 1,000 km | 36 h | 28.1 h | 18 h | Passes screen |
| 10,000 km | 73.7 h | 119.0 h | 39.7 h | Only parallel passes |
| 100,000 km | 629.3 h | 1,028.1 h | Over 48 h | Fails |
| 200,000 km | Range fails | 2,038.2 h | Range fails | Fails |

At 10,000 km use six on Pioneer and four on Lacewing, or another split within capacity. Require seven flight operators and parallel interface availability. These are kinematic screens without orbital dynamics, acceleration, reserves, approach holds, maintenance or crew rest. A full ten-person exchange using Pioneer alone on short cycles needs four sorties, 72 hours round-trip allocation across both directions. Larger loads must be recalculated. Sixteen local passengers at surge require two Pioneer loads per direction. At 10,000 km the full-leave normal exchange of 12 fits in 39.7 hours with eight plus four. Moving 14 or 18 takes at least 73.7 hours per direction in the same model. A six-person recovery increment on top of 12 local travelers therefore needs a longer slot, a closer handoff, another craft or direct docking. Do not count the trunk-only queue recovery as an end-to-end guarantee.

## One conditional itinerary

- Before departure, reserve the Earth launch and ascent crew recovery, trunk, local interfaces, habitation, return trunk, descent and surface recovery. Confirm distinct operators and relief for their previous posts. A leg without a receiving party remains unconfirmed.
- Day 0 begins after Earth launch and verified orbital transfer. At day 60 the carrier reaches the local handoff. Days 60–62 allow inbound shuttle work. People stay on the carrier until the station receiving team confirms custody through a compatible core port. A delayed branch must leave them with provisions and a return option.
- Days 62–65 allow qualifications, outstanding commitments and handover before the incumbent departs. With all ten arrivals first, peak occupancy is 58. Charging ten extra people for all seven transfer and overlap days gives an upper envelope of 70 person-days, 43.4 kg dry food and 33.6 L replacement water. Replace P4's overlap allowance when comparing. Do not add it twice.
- Days 65–67 cover outbound transfers. Day 127 reaches Earth orbit on the symmetric example. A 14-day service interval leaves 39 days before the next window. Return is complete only after Earth recovery receipt. A single hull can meet this timing only if qualified and released for both legs. The 16–24-place concepts have no verified autonomy or performance.
- A cancelled visit never deletes a return request. Do not move people to an unconfirmed node. Preserve the original relief date, notify both parties, budget continued occupancy and seek an alternate. Local medical transfer is distinct from Earth repatriation. Escorted travel, treatment, isolation or stretcher requirements need separate cabin and receiving approval. No fixed medical response time is promised.
- Keep a minimum operational ledger of necessary manifest identifiers, leg, role coverage, reservation and receipt state. Leave justification, family conversations, clinical details and private exchanges stay outside the shared record. Publish aggregate capacity only. The experiment uses no individual records for demand.

## Review and replay

Engineering should verify docking geometry and route performance. Flight operations should locate a paired Earth ascent and recovery manifest and resolve the NCC shuttle inventory. Personnel and the Pilot should establish tour distributions, leave commitments and voluntary residence policy. A partner agreement must identify its actual demand and alternate transport before a hub can be credited.

    python3 tools/ORION__ANALYSIS__RESIDENTIAL_CONTINUITY__v1.0__2026-12-12.py ../canon ../aurora-cloudbank-symbolic
    CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic python3 tests/ORION__TEST__RESIDENTIAL_CONTINUITY__v1.0__2026-12-12.py

Use the P4 Python environment. No canonical, scheduling, observer or deployment writes.
