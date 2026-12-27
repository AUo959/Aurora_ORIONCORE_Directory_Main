# ACE Addendum: Simulation Run That Settles Open Fields (v0.16, 2026-12-21)

v0.15 lets a committed simulation run be the cited source for an open field
(`docs/AURORA_ACE__ADDENDUM__SIMULATION_FIELD_SOURCE__v0.15__2026-12-21.md`).
This slice adds the producer: a bounded, seeded run that settles the fields an
operator assigns and writes the determination artifact that v0.15 verifies.

## What changed

| Surface | Behaviour |
|---|---|
| Assignment | `catalog/schemas/aurora_ace_simulation_field_assignment.schema.json`. The operator names the run's authority, scenario and the open fields to settle (target record and field, at most 50). Only L2 is accepted. |
| Producer | `tools/ace/simulation_field_producer.py`. For each assigned field it runs that field's resolver against committed CanonRec and records the value and the basis. Unsettled fields are reported with a reason and are never filled. |
| Operator CLI | `python3 tools/aurora_ace_field_sim.py plan --assignment <file> --seed <seed>` shows the determinations and writes nothing. `run` adds `--operator <name>` and writes `reports/simulation/<scenario>__<date>/field_determinations__<digest>.json`. |
| Contract | Determinations may name `retires_fields`, fields the value makes obsolete (for a vessel class, the `class_open_item` note). v0.15 removes them in the same revision. |

## Resolvers

A resolver draws only from canon-admissible options. Today there is one:

| Record kind and field | Options | Draw |
|---|---|---|
| `mobile_asset.class_id` | Active CANON ship classes whose `faction_bindings` include the vessel's allegiance | Weighted by fleet census: 1 + the canon vessels of that allegiance already of the class. The draw is a function of seed, scenario, record and field, so a replay gives the same answer. |

It fills `class_id` and, when open, `class_entity_id`, resolves any
`undetermined` item that names the class, and retires `class_open_item`. The
basis lists every option and its weight and the draw fingerprint.

Any other field, such as a species' nature, a place's details or an
institution's doctrine, is reported as `no simulation resolver for
<kind>.<field>` until its specialist capability is connected. A set field, a
missing record and a vessel whose allegiance binds no class are reported the
same way.

## Rules

- The run decides only against committed canon: a target with uncommitted
  CanonRec edits is refused. The provenance records both repositories' HEADs.
- The artifact is validated against the determination contract before it is
  kept, and an existing artifact is never overwritten.
- A run with nothing settled writes no artifact.
- `run` is operator-only. It refuses inside an agent session (`CLAUDECODE` or a
  Codex marker set). `plan` is read-only and may run anywhere.
- The producer does not commit. The operator commits the artifact, then
  `aurora_ace_field.py from-simulation`, `resolve`, `preview` and `commit`
  apply v0.15 and v0.14 unchanged.

## Operator steps

1. Write the assignment, for example G.U.S. Kharon and G.U.S. Sablewake
   (`vessel_gu_013`, `vessel_gu_014`) with field `class_id`.
2. `python3 tools/aurora_ace_field_sim.py run --assignment <file> --seed <seed> --operator <name>`.
3. Commit the artifact.
4. For each record: `aurora_ace_field.py from-simulation`, then `resolve`,
   `preview` and `commit`.

## Verification

`tests/test_aurora_ace_simulation_field_producer.py` covers a settled class
drawn only from the allegiance's active classes with its census basis, replay
determinism, unsettled fields reported instead of filled, a run with nothing
settled, a vessel whose allegiance binds no class, uncommitted targets and
repeat artifacts, the committed artifact flowing through v0.15 into a
commit-ready revision that removes `class_open_item`, non-L2 assignments, and
the agent-session refusal.

*Built for consistency, clarity, and care.*
