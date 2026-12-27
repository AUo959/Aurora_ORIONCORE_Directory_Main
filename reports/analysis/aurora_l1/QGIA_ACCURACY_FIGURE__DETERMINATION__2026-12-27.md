# QGIA accuracy figure: L1 determination

**Subject:** the 84.7% 12-month forecast accuracy in CloudBank `docs/architecture/QGIA_L1_NODE_REGISTRATION.md`, version 1.0.0.

**Outcome:** source UNKNOWN. The value on the page becomes UNKNOWN.

**Route:** QGIA is registered as an L1 institution, so this went through Aurora's L1 path
(`docs/AURORA_L1_PATH__CONTRACT__v0.1__2026-12-11.md`), not ACE. RULING-ACE-SCOPE-L1 keeps ACE out of L1.

## Evidence

| Check | Result |
| --- | --- |
| Aurora L1 lookup for "QGIA", "L1_QGIA" and the full name, at CanonRec `4b9631cb` | `NO_L1_RECORD` for each. The first receipt is `AURORA_L1_RESOLUTION__qgia__2026-12-27.json` |
| Text search of CanonRec for 84.7 and "721 pred" | No canon record states either |
| `docs/QGIA-System-Spec-v4.md` in this repository | Attributes the figure to "721 predictions, 611 correct" |
| Search of the eight project repositories | No record of those predictions |
| qgia-knowledge-spine Forecast Record | Lists the scored forecasts; establishes no accuracy figure |

## Scope

The page's 94.7% sentiment accuracy and 127-day warning lead time also have no source. They stay on the page, marked
source UNKNOWN. QGIA's identity, staff, budget, protocol and liaisons are unchanged, and nothing was written to CanonRec.
