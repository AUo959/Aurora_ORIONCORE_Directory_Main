# ASM adapter discovery receipt (ASM-002 / ASM-003, D1 to D3)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Task: `aurora-llm-asm-adapter-discovery` (charter section 4, step 3)
- Track: T2 Aurora State Model
- Recorded: 2026-12-07, Claude Code (weekly steward run)
- Mode: read-only. No engine, CloudBank, or contract code changed.
- Machine-readable twin: `ASM_ADAPTER_DISCOVERY_RECEIPT__2026-12-07.json`
- Result: **discovery complete**. Every required v1 field of both schemas has a
  source or an explicit derivation rule (sections 3 and 4). Six gaps need code
  before ASM-001 can run; they are carried into two new queue items (section 7).

## 1. Revisions inspected

| Repo | Revision | Surface |
| --- | --- | --- |
| Aurora_ORIONCORE_Directory_Main | `7a6448105e305c582a8828490f4055dbe1707c8b` | `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/` (`engine.py`, `engine_advanced.py`, `engine_base.py`, `models.py`, `scenarios.py`), ASM contract v0.1, episode and epistemic trace schemas v1 |
| aurora-cloudbank-symbolic | `cc65c919a181077c5e71d8f645d0b4b29dbc808f` | `modules/qgia/forecast_engine.py`, `schemas.py`, `population_generator.py`, `trust_network.py` |

Python 3.12, local checkouts, no network calls. Probe scripts are in the
appendix so the numbers below can be reproduced.

## 2. Which GUMAS is the ASM-002 world teacher

Four things in the workspace are called GUMAS state. Only one matches what the
spec cites (`build_default_scenario(scenario_id, seed)`, spec section 4.2):

| Surface | State type | Use for ASM-002 |
| --- | --- | --- |
| Root `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine.py` → `GUMASAdvancedEngine` (default) over `engine_base.GUMASEngine` (legacy) | `models.GUMASState` (factions, leaders, conflicts, treaties) plus `GUMASStateV3Extension` | **Selected.** This is the `build_default_scenario` surface the spec names. |
| CloudBank `simulation/runtime/gumas_v2_restored/restored_engine.py` | Recovered v2 `GUMASState` with `FleetState`, `CombatState`, topology | Not in scope. Different schema under the same class name; recorded as a path/name conflict. |
| CloudBank `simulation/runtime/gumas_unified/` | Unified P0 to P6 kernel; `legacy_political.py` reads a serialized `GUMASState` | Not in scope for ASM-001. |
| CloudBank battle runtime (`gumas_battle_*`, Phase 7) | Tactical battle state | Not in scope. Candidate later family, not a world-state teacher. |

Ownership note: spec section 4.2 assigns the world adapter to "simulation
repositories", and section 4.1 says the root must not impersonate repo-local
runtime code. The selected engine is itself tracked in the root repo under
`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/`. Decision: the ASM-002 adapter lives beside
that engine as simulation-surface code (`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/`),
not under `catalog/contracts/`, so the contract/runtime split holds.

## 3. ASM-002 GUMAS world-state field map

### 3.1 Measured behavior (seed 42 vs 42 vs 7, 20 turns)

| Check | Advanced (default) | Legacy |
| --- | --- | --- |
| Full-state hash equal on replay, every turn (timestamps stripped) | yes | yes |
| Different seed gives different final state | yes | yes |
| Distinct snapshots over 21 states | 21 | 21 |
| Initial world differs by seed (other than the `seed` field) | **no** | **no** |
| Factions / leaders / conflicts / treaties at turn 20 | 13 / 21 / 3 / 5 | 13 / 21 / 3 / 0 |
| Base-state leaves (excl. metadata) | 857 (548 float, 237 str, 66 int) | same |
| v3 extension leaves | 666 | n/a |
| Base leaves changed per turn | median 230.5 (min 201, max 257) | not measured |
| Diff ops over 20 turns (base) | 4518 increment, 60 add, 17 set | not measured |

Nondeterminism sources are wall-clock only: `GUMASState.to_dict()["timestamp"]`,
`TickResult.timestamp`, `AdvancedTickResult.timestamp`, and
`export_timestamp`. With those stripped, replay is byte-stable. There is one
RNG: `random.Random(state.seed)`, created in `init_scenario()` and passed as
`rng=self._rng` to every v3 phase in `engine_advanced.py` (lines 181 to 282).
The `random.Random(seed + 1000)` stream exists only in the unused
`FORGE__GUMAS_v3.0__2026-02-19/engine_v3_patch.GUMASEngineV3`, not in the
selected engine. No module-level `random` or numpy RNG calls exist in the
engine files.

### 3.2 Episode schema fields → GUMAS source

| Episode field | Source or derivation rule |
| --- | --- |
| `schema_version` / `record_type` | Constants `1` / `aurora_state_episode`. |
| `episode_id` | `asm.episode.<episode_key>`, where `episode_key` = `<scenario_id>.w<world_seed>.e<epistemic_seed>.<mask_id>.t<turn_index, 2 digits>`. One record per turn, as the schema's `turn_index` implies. |
| `authority` | Constant `simulation`. |
| `classification` | Constant `internal_simulation` (D1/D5: internal only). |
| `created_at` | UTC write time of the record. It is the only wall-clock field kept, and it is excluded from the replay comparison hash, so `deterministic_replay` stays `byte_stable` over all other content. |
| `provenance.source_revisions` | 40-char SHAs of the root repo (engine) and CloudBank (QSFE). Per review f3. |
| `provenance.generator_versions` | `GUMASState.version` ("1.0.0"), `anchor`, advanced-engine module path; QSFE has no version string (gap G-Q5). |
| `provenance.config_hash` | SHA-256 of canonical JSON of the resolved generator config (scenario id, turns, intervention spec, mask id, seed bundle). |
| `requested_seed_bundle.world` | Generator input → `GUMASAdvancedEngine(seed=world)`. |
| `requested_seed_bundle.epistemic` | Generator input → `QGIAForecastEngine(seed=epistemic)`. |
| `requested_seed_bundle.intervention` | Generator input. GUMAS has no intervention RNG; the seed selects the intervention parameters from a predeclared grid in the generator. |
| `requested_seed_bundle.serialization` | Generator input. Serialization is sorted-key canonical JSON, so the seed has no effect; record it and assert realized = requested. |
| `realized_seed_bundle.world` | `engine.get_state().seed` after `init_scenario()`. Gap G-W2: `init_scenario(state=prebuilt)` reseeds from `state.seed` and ignores the constructor seed, so the adapter must assert `engine._seed == state.seed == requested`. |
| `realized_seed_bundle.epistemic` | `QGIAForecastEngine.seed`. |
| `post_initialization_rng_state_fingerprint` | SHA-256 of canonical JSON of two states: the single shared GUMAS RNG (`repr(engine._rng.getstate())`, also used by all v3 phases) and the QSFE noise RNG (`QGIAForecastEngine._rng.bit_generator.state`). Needs a read accessor (gap G-W3); today both are private attributes. |
| `scenario.scenario_id` / `scenario_version` | `GUMASState.scenario_id` (`gumas_canonical_v1`) / `GUMASState.version`. |
| `scenario.scenario_family` | Constant `gumas_canonical_v1`. `build_default_scenario` builds one fixed world: no knob except seed, and the seed does not change the initial world. Recorded as an unsupported surface (gap G-W1); routes to ASM-002A, as plan section 9 step 8 expects. |
| `scenario.turn_index` / `total_turns` | `GUMASState.turn` after `step()` / generator config (20). |
| `input.world_state_before` | Slice of `GUMASState.to_dict()` before `step()`, metadata stripped (see D2 for the slice). Paths keyed by stable ids: `/factions/{faction_id}/...`, `/conflicts/{conflict_id}/...`, `/treaties/{treaty_id}/...`. |
| `input.intervention` | One `SimulationEvent` passed to `engine.inject_event()` (existing seam; queued for the next tick, `injected=True`). `intervention_type` = `EventType` value. ASM-001 uses one family, e.g. `mediation_offer`. |
| `input.observation_view` | Derived: the evidence mask's `visible_state` (subset of slice paths) plus `evidence_refs` naming the evidence fragments built from those paths (gap G-Q4). |
| `input.constraint_refs` | Contract invariant ids plus slice bounds (`[0,1]` on strength, trust, stability fields). |
| `teacher.world_state_after` | Same slice after `step()`. |
| `teacher.state_delta` | Snapshot diff of the slice, not `TickResult.state_changes` (those are typed narrative records with mixed keys). Numeric change → `increment`; enum or string change → `set`; new conflict or treaty → `add`; removed → `remove`. `link`/`unlink` are unused by GUMAS. Floats rounded to 6 dp before diffing. |
| `teacher.events` | `TickResult.events_processed` + `events_generated` + v3 `v3_events`, in engine order. `event_type` = `gumas.<EventType value>` or `gumas.v3.<type>`; `event_id` = `asm.event.<episode_key>.<n>`. |
| `teacher.epistemic_trace_ref` | `trace_id` of the QSFE trace for that turn. |
| `targets.state_delta` | Copy of `teacher.state_delta` (review f4 cross-check belongs to the CanonRec validator item). |
| `targets.event_labels` | Distinct `teacher.events[].event_type`, sorted. |
| `targets.belief_delta_summary` | D3 rule, section 6. |
| `targets.probability_targets` | QSFE tier probabilities: `target_id` = `qsfe.tier<k>.<scenario_id>`. |
| `validation.schema_valid` | Result of validating the record against `aurora_state_episode_v1.schema.json` before write. |
| `validation.deterministic_replay` | Generator runs the episode twice and compares canonical hashes (`created_at` excluded) → `byte_stable` expected. |
| `validation.seed_consistency` / `seed_validation_detail` | Seed assertion result (`matched` expected) / text naming each requested and realized seed. |
| `validation.constraint_violations` / `validator_refs` | Slice-bound and invariant check results / schema `$id` plus adapter validator ids. |
| `promotion` | Fixed `eligible: false`; `reason` = `simulation authority; ineligible by default (ASM authority_model)`. |

## 4. ASM-003 QSFE epistemic field map

### 4.1 Measured behavior (seed 42, region Africa, domain military, 4 fragments)

| Check | Result |
| --- | --- |
| Population / trust edges | 551 analysts / 7307 directed edges |
| Crisis cell / propagation rounds | 233 / 5 |
| Two fresh engines, same seed and input, output equal (id, timestamp, ms stripped) | yes |
| Same engine, second identical call equals first | **no** |
| `forecast_id` | `uuid4`, differs on every run |
| Different evidence mask (2 vs 4 fragments) changes output | yes |
| `confidence_components.temporal_stability` type | `numpy.float64` (not plain JSON) |

The same-engine result means the noise RNG (`self._rng`, used by the
Intuitive Pattern Matcher archetype) carries state across calls. One seed also
drives population, trust network, and noise together, so a per-turn reseed
would also regenerate the analysts and the network. This is the "QSFE replay is
not isolated" risk in plan section 7.

### 4.2 Trace schema fields → QSFE source

| Trace field | Source or derivation rule |
| --- | --- |
| `schema_version` / `record_type` | Constants `1` / `aurora_epistemic_trace`. |
| `trace_id` | `asm.trace.<episode_key>` (same key as the parent episode, section 3.2). |
| `episode_id` | The parent episode record's `episode_id` (`asm.episode.<episode_key>`), so the trace links back to the record whose `teacher.epistemic_trace_ref` names it. |
| `authority` | Constant `simulation`. |
| `created_at` | UTC write time; excluded from the replay comparison hash, as in section 3.2. |
| `producer.component` / `version` | `modules.qgia.forecast_engine.QGIAForecastEngine` / no version string today (gap G-Q5; use CloudBank SHA until one exists). |
| `producer.repository_revision` | CloudBank 40-char SHA. |
| `producer.seed` | `QGIAForecastEngine.seed`. |
| `network.network_hash` | SHA-256 of canonical JSON of sorted agents (id, division, grade, archetype, profile) and sorted edges (source, target, type, weight). Not computed today (gap G-Q3). |
| `network.topology` | Constant `directed_weighted_trust`. |
| `network.agent_count` / `cell_size` | `len(engine.agents)` / `ForecastOutput.meta["cell_size"]`. |
| `observation_mask.mask_id` / `evidence_refs` | Generator mask id; refs of the fragments passed in `ScenarioInput.evidence_fragments`. |
| `observation_mask.hidden_state_paths` | Slice paths not in the mask's `visible_state`. |
| `storage.granularity` | `aggregate_only` for ASM-001 (D3). |
| `snapshots[].round` / `aggregate_beliefs[]` | From `belief_history` returned by `_propagate_beliefs`. It is computed inside `run_forecast` and dropped (only used for `temporal_stability`): the export gap the plan names (gap G-Q2). `group_id` = `<division>:<archetype>` (e.g. `IID:Institutionalist`); `member_count`, member-weighted `belief_mean`, `belief_variance`; `confidence_mean` = composite tier-1 confidence (QSFE has no per-agent confidence). |
| `dynamics.dissent_score` | `dissent_count / cell_size`. |
| `dynamics.echo_risk` | Today only human-readable strings in `echo_chamber_warnings`. Rule: share of cell members inside flagged echo components; needs structured export (gap G-Q6). |
| `dynamics.polarization_score` | Not computed. Rule: member-weighted variance of group means divided by 0.25 (max variance on [0,1]), clipped to [0,1]. |
| `forecast.outcomes[]` | `tier_assessments[]`: `label` = `tier<k>:<label>`, `probability` = tier probability. |
| `forecast.confidence_components` | Tier-1 `confidence_components`, cast to float. `methodological_rigor` is a constant 0.85 and carries no signal; keep it but flag it in the G1.5 entropy check. |
| `validation.schema_valid` | Result of validating the trace against `aurora_epistemic_trace_v1.schema.json` before write. |
| `validation.replay_classification` | `byte_stable` once one fresh engine is used per call and `forecast_id`, `timestamp`, `processing_ms`, `created_at` are excluded. |
| `validation.validator_refs` | Trace schema `$id` plus the QSFE export validator id (at least one entry, as the schema requires). |
| `promotion` | Fixed `eligible: false`; `reason` = `simulation authority; ineligible by default (ASM authority_model)`. |

There is no coupling today between GUMAS state and QSFE input. The QSFE belief
is one scalar per analyst (support for the primary scenario). The generator
must build `ScenarioInput.evidence_fragments` from the visible slice paths
(gap G-Q4): one fragment per visible path group, `source` = path root,
`reliability` = a declared function of the value. That rule is what makes the
three evidence masks produce different beliefs.

## 5. Gaps that need code before ASM-001

| Id | Where | Gap | Carried to |
| --- | --- | --- | --- |
| G-W1 | root GUMAS | One fixed world; seed does not vary the initial state; no family parameters | Unsupported-surface record in ASM-002; ASM-002A later |
| G-W2 | root GUMAS | `init_scenario(state=...)` silently reseeds from `state.seed` | `aurora-llm-asm-002-gumas-adapter` |
| G-W3 | root GUMAS | No public RNG-state accessor; wall-clock timestamps in every serialized form | `aurora-llm-asm-002-gumas-adapter` |
| G-Q1 | CloudBank QSFE | One seed drives population, network, and noise; noise RNG persists across calls | `aurora-llm-asm-003-qsfe-export` |
| G-Q2 | CloudBank QSFE | Per-round beliefs computed but not exported | `aurora-llm-asm-003-qsfe-export` |
| G-Q3 | CloudBank QSFE | No network hash | `aurora-llm-asm-003-qsfe-export` |
| G-Q4 | generator | No rule turning GUMAS visible state into evidence fragments | `aurora-llm-asm-003-qsfe-export` (rule spec) |
| G-Q5 | CloudBank QSFE | No component version string | `aurora-llm-asm-003-qsfe-export` |
| G-Q6 | CloudBank QSFE | Echo chambers only as strings; `numpy.float64` leaks into output | `aurora-llm-asm-003-qsfe-export` |

## 6. Decisions D1 to D3

Routed by process (plan section 5 recommendations checked against the
evidence above), not by owner adjudication.

**D1 Durable dataset home: adopt the plan recommendation.** Contracts,
schemas, manifests, receipts, and small synthetic fixtures stay in the root
repo. Generated ASM-001 episode and trace files are written outside Git (a
git-ignored generator output directory), and the committed dataset manifest
carries their SHA-256 hashes. No object store is selected until classification
(review f6, contract v0.2) and deletion rules exist. Public release stays off
(D5, owner gate).

**D2 World-state boundary: adopt the minimal-slice recommendation, and state
the observer model (review f9).**
- Slice for ASM-001: per faction `military_strength`, `economic_strength`,
  `technology_level`, `population_stability`, `reputation`, `trust_scores`;
  per conflict `phase`, `stalemate_index`, `deescalation_probability`,
  `casualty_index`, `turns_active`; per treaty `phase`, `is_active`,
  `enforcement_level`. Leader bias internals and the v3 extension (666 leaves)
  stay out of ASM-001 and are listed as excluded paths in the episode
  `constraint_refs`, so they can be added as a versioned slice later.
  Reason: 230 of 857 base leaves change every turn, mostly as small float
  drift. A narrower slice keeps the delta target learnable and keeps G1.5
  entropy checks interpretable.
- **The learner is a privileged observer.** It reads the full slice in
  `world_state_before` for the state-delta and event targets. Belief targets
  are produced only from the masked path: QSFE sees evidence built from
  `visible_state`, never from `hidden_state_paths`. G2 must check that no
  hidden path appears in any evidence fragment of the same episode.

**D3 Belief-trace granularity: modify the plan recommendation for ASM-001.**
- `storage.granularity = aggregate_only`. Agent-level shards are not written
  until contract v0.2 adds classification to the trace (review f6). The plan's
  "preserve full latent traces when permitted" applies from then.
- `belief_delta_summary` derivation (review f5): for the turn's trace, take the
  first and last snapshot. For each group `g`, emit
  `<g>.belief_mean_delta` = last minus first `belief_mean`, and
  `<g>.belief_variance_delta` = last minus first `belief_variance`. Also emit
  `all.belief_mean_delta` and `all.belief_variance_delta` over all members.
  At each snapshot, with `w_g = member_count_g / sum(member_count)`:
  `overall_mean = sum_g w_g * belief_mean_g` and pooled
  `overall_variance = sum_g w_g * (belief_variance_g + (belief_mean_g - overall_mean)^2)`
  (law of total variance, so movement between group means counts). Each
  `all.*` delta is last minus first of those values. Round to 4 dp. Keys sorted. Weighting is by `member_count`, not QSFE grade
  weights, because grade weights are not in the trace and the target must be
  reproducible from the trace alone.

## 7. Queue and gate changes

- `aurora-llm-asm-adapter-discovery` → completed (this receipt).
- New `aurora-llm-asm-002-gumas-adapter` (root, Claude Code): adapter beside
  the engine with slice snapshot, diff deltas, event mapping, seed assertion,
  RNG fingerprint, timestamp-free serialization, unsupported-surface record,
  and root fixture conformance tests.
- New `aurora-llm-asm-003-qsfe-export` (CloudBank): split seed scopes, export
  round snapshots and aggregate beliefs, network hash, version string,
  structured echo/dissent/polarization, float casting, plus the evidence-fragment
  rule from section 4.2.
- Gates: none moved. G0 stays root-only. Contract adoption statuses are not
  changed by discovery; CloudBank moves to `proposed` only when an adapter PR
  exists (spec section 17 step 2).

## Appendix: probe scripts

Run from outside both repos with `python3 -I <script> <path>`.

GUMAS replay and shape probe (`<path>` = `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS`):

```python
import sys, json, hashlib, collections, logging
logging.disable(logging.CRITICAL)
sys.path.insert(0, sys.argv[1])
from engine import GUMASAdvancedEngine, LegacyGUMASEngine
def strip(d):
    if isinstance(d, dict): return {k: strip(v) for k, v in d.items() if k not in ("timestamp", "export_timestamp")}
    if isinstance(d, list): return [strip(x) for x in d]
    return d
def h(o): return hashlib.sha256(json.dumps(strip(o), sort_keys=True, default=str).encode()).hexdigest()
def snap(e):
    s = {"base": e.get_state().to_dict()}
    if hasattr(e, "get_v3_state") and e.get_v3_state() is not None: s["v3"] = e.get_v3_state().to_dict()
    return s
def run(cls, seed, turns=20):
    e = cls(seed=seed); e.init_scenario(); snaps = [h(snap(e))]
    for _ in range(turns): e.step(); snaps.append(h(snap(e)))
    return snaps
for cls in (GUMASAdvancedEngine, LegacyGUMASEngine):
    a, b, c = run(cls, 42), run(cls, 42), run(cls, 7)
    print(cls.__name__, a == b, a[-1] != c[-1], len(set(a)))
```

QSFE isolation probe (`<path>` = CloudBank checkout):

```python
import sys, json, hashlib
sys.path.insert(0, sys.argv[1])
import modules.qgia.forecast_engine as fe
from modules.qgia.forecast_engine import QGIAForecastEngine as E
from modules.qgia.schemas import ScenarioInput
DOM = next(iter(fe._DOMAIN_THEME_MAP)); REG = "Africa"
def scen(n):
    frs = [{"source": f"s{i % 3}", "reliability": 0.4 + 0.1 * i} for i in range(n)]
    return ScenarioInput(scenario_id="asm-probe", title="t", description="d", region=REG, domain=DOM, evidence_fragments=frs)
def key(o):
    d = o.model_dump(); d.pop("forecast_id"); d.pop("timestamp"); d["meta"].pop("processing_ms")
    return hashlib.sha256(json.dumps(d, sort_keys=True, default=float).encode()).hexdigest()
a, b = E(seed=42).run_forecast(scen(4)), E(seed=42).run_forecast(scen(4))
e = E(seed=42); c1, c2 = e.run_forecast(scen(4)), e.run_forecast(scen(4))
print(key(a) == key(b), key(c1) == key(c2))
```
