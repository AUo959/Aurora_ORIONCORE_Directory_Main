# P1 review matrix and comparison contract

Status: review criteria for a future candidate; no P1 patch approved.
Sources: CloudBank `cc65c919`, CanonRec `dc629a56`, root audit reply `e795b6fa`.

| Area | Independently observed current behavior | Required distinction / candidate check |
| --- | --- | --- |
| Vessel identity | Resolver accepts organization, polity and ship-class records; calibration maps class tokens only | Optional explicit vessel identity per roster instance; class-only resolution stays available |
| Multiplicity | Control composition contains repeated classes and two mirrored class fleets | Preserve counts and unique scenario ship IDs; do not bind a single canonical vessel to both sides silently |
| Inheritance | Qualitative class role and text drive fixed capability tables | Explicitly declared vessel overrides, otherwise class baseline; provenance for each resolved field |
| Certainty | Parent CANON records contain superseded and staging subfields | Do not flatten parent certainty onto every nested claim; exclude/protect stale class complement and contradictory recovered crew claims |
| Judicator kit | Selected promotions include six lances, twelve deployment cells and a recovery lattice | Resolve promoted existence/count anchors separately from unpromoted yield, range, rate and throughput |
| Crew / size | 12,000 approximate normal complement governs Judicator Prime; class 2,500 is superseded for that vessel | Preserve 12,000 when the named vessel is explicitly selected; do not equate complement with displacement, crew effectiveness or Sentinel strength |
| Capital scaling | Hull range 9,560–17,075; Peregrine/Judicator firepower ratio 0.7541 | Missing independent size representation confirmed; chosen size tiers and numeric multipliers remain scenario calibration, not inferred canon ratios |
| Carrier projection | Numeric observation and officer policy input exist | Preserve this path; add actual craft/screen consequences separately rather than describing the value as unread |
| Endurance | Contributes to armor/hull T0 calibration | Preserve or explicitly revise existing semantics; sustained resource operations remain missing |
| Support | Direct support score retained; no executable support-score-driven resupply/physical-repair process found | Define physical effects, budgets, receiver limits and accounting, rather than just increasing another scalar |
| Point defense | Aggregate defense influences material capacities; no explicit interception process | Specify which attack types can be intercepted, resources and limits; do not apply universal mitigation to every generic salvo without an explicit model |
| Mounts | One ship-level salvo with aggregate firepower | Define per-mount versus aggregate budgets before adding mount count; avoid multiplying an aggregate firepower value once in size scaling and again in mount execution |
| Boarding | Opportunity-triggered launch, no fleet capture plan or friendly-objective restriction | Explicit mission intent, reserve accounting, feasible insertion, support/fire orders, abort and recovery; target protection is not invulnerability |
| Source attribution | Hunter/Phantom/Sentinel and Marshal/Naval Vanguard ambiguities exist | Resolve exact source IDs or fail closed on disputed overrides; do not match classes by name alone |

## Minimum P1 candidate witnesses

1. Class-only inputs preserve the explicitly supported compatibility path; changes
   to versioned identities are explained rather than bypassed.
2. Two scenario instances of the same class can have different explicit vessel
   fits without overwriting one another; absent vessel IDs remain class-only.
3. Wrong class/vessel association, incompatible faction, duplicate unique named
   vessel placement, stale source revisions and unresolved certainty fail closed
   or yield explicit unknowns according to the declared contract.
4. Selecting named Judicator Prime resolves its governing crew and promoted kit
   without importing provisional dimensions, shield sectors, craft capacity,
   weapon performance or Sentinel personnel from facility counts.
5. Source records, inherited versus overridden fields and uncertainty remain
   auditable through manifest, T0 and later reporting. Schema/source identity
   changes invalidate stale receipts explicitly.
6. Keep frozen experiment checkouts intact. A new candidate comparison uses a
   separate checkout and output directory with current authority preflight.

## Interpretation limits

Crew counts are evidence of different institutional/operational scale, not a
canonical mass-to-durability equation. The 100-minute narrative battle is not a
universal target duration for a different 19-versus-19 scenario.

Shot draws bind the Phase-6 source hash as well as seed, step and ship IDs. A
source change therefore changes random draws even at the same numeric seed.
Before/after fixed-seed outcomes are revision comparisons, not isolated causal
estimates of heat, regeneration or a size coefficient. Broader paired seed
sampling and direct mechanism witnesses are needed for causal calibration.

Median first-hit-to-out statistics must name the subject set. Our observer
reports a conditional median among ships that actually become destroyed or
disabled and lists hit survivors as right-censored. Capital/flagship rows are
reported separately. Do not label that aggregate median "capital survivability".

The full external Claude artifact was not accessible to the review tool. These
criteria review the committed reply and actual sources; they do not certify the
external-only detailed matrix or boarding state machine.
