# Orion 6C • When does a facility need residents?

**Carry two competing plans into passenger routing.** For a yard, lunar plant, depot and Earth-orbit terminal with mixed automation, one mobile team plus 20 satellite residents met every deadline in all 1,000 histories. Two mobile teams plus 12 yard residents did so in 997. The second option depends on fast dispatch. Neither team nor a transport is assigned from the fleet.

If each mobile team also requires four new orbital posts, those totals become 24 and 20 respectively. The apparent saving shrinks to four posts. At four relief windows per tour, that saves one matched exchange per window. Establish where the mobile base is and who staffs it before budgeting the saving.

## Which sites were occupied?

Each cell gives **additional fixed residents / peak paired exchanges per 180-day window including Orion**. One mobile team. Among plans with zero late repairs in at least 950 of 1,000 six-year histories, minimize fixed residents, then prefer more successful histories and fewer trips. Passenger shortfalls remain visible even when a plan passes the repair test.

| Proposed network | High autonomy | Mixed | Labor intensive |
|---|---:|---:|---:|
| Central Earth-supplied yard | 0 / 8 | 8 / 10 | 21 / 14 |
| Yard and locally fueled lunar plant | 0 / 8 | 12 / 11 | 56 / 22 |
| Both plus depot and Earth-orbit terminal | 0 / 8 | 20 / 13 | 60 / 23 |
| All four plus an inhabited research facility | 12 / 11 | 32 / 16 | 72 / 26 |

With high autonomy all four industrial sites can operate without residents in 953 histories out of 1,000. That is close to the chosen threshold. The research case explicitly requires eight scientific posts plus a repair team. It tests the cost of a proposed inhabited lab. No named GUMAS role acquires a habitat. No site is identified with OMC-7 by inference.

In the mixed four-site case the yard alone with one mobile team meets all deadlines in 670 histories. Adding plant and terminal residents brings it to 1,000. With two teams the yard alone reaches 997, at about 36 mobile trips per six years. The depot remains unstaffed in both selected cases.

## Dispatch sensitivity

Two teams, mixed automation, four sites. The extra delay applies before each outbound trip. Local service is unaffected.

| Added delay | Histories meeting every deadline with only yard occupied | Minimum occupancy at 95% | At 99% |
|---|---:|---|---|
| 0 h | 997 | Yard | Yard |
| 12 h | 989 | Yard | Yard and plant |
| 36 h | 0 | Yard, depot and terminal | Yard, depot and terminal |

At 36 hours the depot takes at least 52 hours to repair against 48 allowed. The terminal takes 74 against 72. More vehicles cannot fix either single-trip delay. Conversely, a longer plant deadline permits remote service. These are synthetic maintenance deadlines independent of the 72-hour parts commitment.

The difference between 989 and 990 histories is one realization. Treat marginal threshold crossings as sensitive to sampling. No occurrence rate is calibrated to station records.

## Can residents get home?

Reuse Phase 4B's 24 long-service posts and 24 rotating posts. Their illustrative six- and two-year assignments generate eight exchanges per window. Pool extra residents with evenly staggered two-year tours. A matched exchange needs one inbound and one outbound place. The common trunk is an optimistic assumption across destinations. The counts exclude branch transfers, initial deployment, mobile personnel, leave, emergency returns and visitors.

With 16 pairs available per window the mixed research case uses every place. Canceling window four leaves 16 requests open after window twelve. The labor-intensive four-site plan leaves 84 open even without a cancellation. These are missed planned exchanges. No individual is assigned an extension. The 16-pair service is hypothetical. No verified passenger bookings exist in this study.

For Phase 6D, compare a direct Earth service with a terminal transfer using the same relief calendar. Include the mobile teams, separate local legs, reserve seats and a canceled connection. Require a complete return path for each person. Keep the Earth-only yard and unstaffed alternatives until the added functions justify their construction.

## Assumptions and replay

[Inputs](../catalog/ORION__SCENARIOS__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.json) describe a stress test. Phase 6B supplies peak yard labor for the 120-launch Earth case and locally fueled hybrid. Assume a sustained six-year peak workload to test staffing. Round 0%, 2% or 10% of those worker equivalents up to local posts. Labor-intensive lunar operation also assumes 12 production posts. Every occupied facility adds a separate four-post repair team. Each team can handle one job at a time. No shift certification or staffing sufficiency follows from this.

Site triples give annual incidents, one-way travel hours from an unspecified common base and repair deadline hours. Within each 360-day year, scatter the fixed incident count uniformly. Use the same site streams across configurations for seeds 42 through 1041. Automated resolution probabilities are 95%, 80% and 50% respectively. Remaining jobs queue in arrival order. Mobile teams remain busy through dispatch, outbound travel, eight hours of repair and the return. Resident teams serve only their site. A repair completed at the deadline qualifies. No cross-site outage propagation, rest periods, transit geometry, spare shortages or vehicle breakdowns are modeled.

All networks are proposed configurations with assumed logistics. Extra facilities add incident exposure. Their potential refueling, passenger consolidation and scientific benefits are not credited here. The analysis compares staffing within networks and cannot rank their net value. The Pilot retains decisions on hardware, identity and habitation.

From ORIONCORE use the same CanonRec and CloudBank checkouts as [Phase 6B](ORION__REPORT__INDUSTRIAL_CAPACITY__v1.0__2026-12-12.md). Run with Python, NumPy and SciPy.

    python tools/ORION__ANALYSIS__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.py
    python tests/ORION__TEST__CONSTELLATION_ARCHITECTURE__v1.0__2026-12-12.py

The report prints the minimum-duty configuration's successful history count followed by the selected plan. Queue fields count outstanding matched exchanges after 12 windows. No live actors, deployment or canonical changes.
