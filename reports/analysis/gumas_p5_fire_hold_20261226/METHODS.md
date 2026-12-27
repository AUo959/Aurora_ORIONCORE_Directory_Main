# Method: does the conditional fire hold undo the fast-boarding loss?

Written and committed before the campaign ran. The queue item is `gumas-class-kit-fidelity-packets`.
Results are exploratory, non-canon simulation instances.

## Question

The [first measurement](../gumas_p3_p6_multiseed_20261226/README.md) found that boarding at an assumed
25 km/s cut the boarding side's wins from 36 to 25 of 48, because that side held fire on the enemy
flagship for the whole crossing. Phase 6 v1.8.0 holds fire only when waiting for the craft is expected
to beat the guns. This campaign measures the new rule on seeds that nobody has used.

## Pins

| Input | Revision |
| --- | --- |
| CloudBank engine and scenarios | `e7712ace68601810d52068a143142e9e3876e51a` |
| CanonRec | `dc629a566b2f42fa1c652140b9eef72a4fb0d58a` |
| Python | 3.12, `PYTHONHASHSEED=0` |

## Arms

| Arm | Scenario suffix | Fire hold |
| --- | --- | --- |
| `no_boarding` | `POINT_DEFENSE` (P3) | none |
| `new_rule` | `BOARDING_MISSIONS_FAST_INSERTION` | v1.8.0 rule, unmodified engine |
| `always_hold` | `BOARDING_MISSIONS_FAST_INSERTION` | the v1.6.0 rule: hold for the whole of INSERT, restored in memory |

All arms run on one engine source hash, so a seed gives the same draws until the arms first differ.
`always_hold` restores only the old hold. It keeps the v1.8.0 lost-carrier correction, so it is not a
byte-for-byte rerun of the old engine.

## Seeds

48 new seeds, 144 battles. Seed *k* (1 to 48) is the first 8 bytes of
`sha256("GUMAS-P5-FIRE-HOLD-20261226|k")`. The rule was tuned on 16 seeds of the first campaign, and
none of those runs count here. The two campaigns are not pooled.

## Tests

1. **Primary:** loyalist victory, `new_rule` against `always_hold`. Exact two-sided McNemar test at 0.05.
2. **Secondary, estimate only:** loyalist victory, `new_rule` against `no_boarding`, as a paired
   difference with a 95% bootstrap interval (10,000 resamples). 48 seeds cannot show equivalence, so a
   small difference is reported as "no loss shown", never as "no loss".

Descriptive only: `always_hold` against `no_boarding`, victors, battle length, ship losses, insertions,
seizures and steps under a hold. There is no early stopping and no added seeds. Any failed battle is
reported.

The campaign uses the first campaign's speedup helper, whose output was checked as byte-identical there.
