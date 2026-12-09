# ASM-002 QSFE bridge receipt (real epistemic traces)

Queue item: `aurora-llm-asm-002-real-qsfe-traces`. Machine-readable run:
`ASM_002_QSFE_BRIDGE_RECEIPT__2026-12-09.json` (same directory).

## What changed

`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_qsfe_bridge.py` replaces the stubbed
`EpistemicPart` of the ASM-002 world adapter with a real QSFE run per turn:

1. The adapter's masked `visible_state` goes through CloudBank evidence rule
   `qsfe.evidence_rule.v1` (`evidence_fragments_from_visible_state`).
2. The bridge re-checks every fragment path against the turn's
   `hidden_state_paths` (G2) before QSFE sees it.
3. `QGIAForecastEngine.run_forecast_with_trace` runs under an `ObservationMask`
   built from the same view, with an isolated noise RNG seeded by the epistemic seed.
4. `build_epistemic_trace` writes the v2 trace; the episode gets
   `belief_delta_summary` (discovery receipt section 6, D3: first vs last
   snapshot, member-weighted pooled variance, 4 dp) and `probability_targets`
   (`qsfe.tier<k>.<scenario_id>`, 6 dp).
5. `realized_seed_bundle.epistemic` = QSFE engine seed; the RNG fingerprint now
   covers the real QSFE initial-RNG fingerprint instead of a stub.

The world adapter is unchanged. CloudBank is passed by checkout path.

## Run (root 230d8768e6a65f851691629494ddc9d25f90e90e, CloudBank 33b781029be0aa300065d9befb6940d83b4606b5, QSFE 1.1.0)

World seed 42, epistemic seed 2201, 20 turns, one mediation intervention at turn 5.

| Mask | Visible prefixes | Hidden paths | Episodes valid | Traces valid | Replay |
| --- | --- | --- | --- | --- | --- |
| `mask-full` | conflicts, factions, treaties | 0 | 20/20 | 20/20 | byte_stable |
| `mask-factions` | factions | 16 | 20/20 | 20/20 | byte_stable |
| `mask-conflicts-treaties` | conflicts, treaties | 221 | 20/20 | 20/20 | byte_stable |

Each episode records both source revisions (ASM-INV-005). Replay = two full generations on fresh GUMAS and QSFE engines, canonical hashes
compared without `created_at`, `content_hash` and `source_revisions` (the root SHA moves with every commit; the receipt records it).

## Generator choices (not canon)

- **QSFE frame:** region `Cross-domain` (IID cell plus domain-theme SRD analysts;
  160 analysts), domain `military`. GUMAS has no mapping onto QSFE's Earth regions.
- **Three masks:** the names and prefixes above. Contract `first_slice` fixes the
  count (3), not the masks.

## Findings for G1.5 (not blockers here)

- **F1. Tier probabilities saturate.** Under `mask-full` and `mask-factions`,
  every turn projects onto the tier-bound corner (0.66 / 0.25 / 0.09).
  `probability_targets` carry no per-turn signal there; only
  `mask-conflicts-treaties` moves them (tier 1 0.66 to 0.693). Belief-delta
  targets do vary per turn and per mask. The G1.5 teacher-sufficiency report should
  measure this. A fix would change forecasts, so it is a CloudBank change with a QSFE major bump.
- **F2. CI does not run the live path yet.** ORIONCORE CI provisions CloudBank at
  the registry pin (`b68c4717`), which predates the ASM-003 export. Moving the pin also
  moves the ACE Orion progression owner binding (`catalog/ace/policies/orion_progression_v0_13.json`
  and its test), so the repin is a separate item. Until then CI runs the
  CloudBank-free tests (D3 math, tier ids, G2 leak check, this receipt's shape), and
  the live tests run wherever a current CloudBank checkout exists. They also check
  that the stream reproduces this receipt's per-turn digests.

Reproduce: `python3 GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_qsfe_bridge.py --cloudbank <checkout> --created-at 2026-12-09T00:00:00Z --out <file>`
with `GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19` on `PYTHONPATH`.
