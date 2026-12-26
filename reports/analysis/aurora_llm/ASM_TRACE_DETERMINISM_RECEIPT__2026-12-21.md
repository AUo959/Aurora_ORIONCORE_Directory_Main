# ASM trace determinism receipt (2026-12-21)

Queue item: `aurora-llm-asm-trace-determinism`. The asm-002b `traces.jsonl` regenerated on the owner's Mac (macOS arm64) did not match the Linux seal, while `episodes.jsonl` and `splits.json` did.

## Result

The difference comes from the platform maths library, reaches only the traces, and is at most 6.7 × 10⁻¹⁶ in any float. Traces are now recorded as platform-scoped, and `tools/asm_trace_compare.py` checks a regenerated shard against a seal by equivalence instead of by hash. No sealed dataset, episode or training input changes.

## What was checked (Linux x86_64, Python 3.13, numpy 2.5.3)

| Run | episodes.jsonl | traces.jsonl | splits.json |
| --- | --- | --- | --- |
| Sealed manifest (asm-002b) | `b7ad2e69…e57c` | `629edbe6…8b83` | `9f16ec51…da85` |
| Regenerated with the sealed generator (ORIONCORE 5f690a57, CloudBank 33b78102) | `b7ad2e69…e57c` (matches) | `629edbe6…8b83` (matches) | not compared |
| Regenerated with today's generator (ORIONCORE main) | `f2c8425f…63a1` | `629edbe6…8b83` (matches) | `9f16ec51…da85` (matches) |
| Today's generator, every population beta draw moved up by one ulp | `f2c8425f…63a1` (unchanged) | `877b9666…ec12` (differs) | `9f16ec51…da85` (unchanged) |

- **Linux reproduces the whole seal** with the sealed generator, so the seal is a Linux x86_64 hash.
- **A one-ulp move in the beta draws reproduces the Mac pattern exactly:** episodes and splits identical, traces different. The probe (`ulp_probe`, scratch only) wrapped the RNG in `modules/qgia/population_generator.py` so `rng.beta` returned `nextafter(draw, 2.0)`.
- **Source:** `population_generator.generate_population` draws each agent's epistemic profile with `numpy.random.Generator.beta`. numpy's beta sampler calls the platform libm (`log`, `exp`, `pow`), and Apple's libm and glibc can differ in the last place. `forecast_engine.py` also uses `** 0.5` (C `pow`). The world simulation that writes episodes does not use these, which is why episodes stay identical.
- **Size:** across all 1,440 records, the ulp-probe traces differ from the seal in `network/network_hash` (every record, because it hashes the profiles) and in float last places only: belief means up to 6.7 × 10⁻¹⁶, belief variances up to 5.5 × 10⁻¹⁷, forecast probabilities up to 3.3 × 10⁻¹⁶, polarization up to 1.0 × 10⁻¹⁷. No label, key, count or event differs.
- **Training is unaffected:** the training and evaluation tools verify `episodes.jsonl` against the manifest (`tools/asm_eval_harness.py` `verify_shard`) and never hash traces.

Today's generator writes different episodes (`f2c8425f…`) from the seal because the generator has changed since revision `5f690a57`; the sealed generator still reproduces `b7ad2e69…`. That is a generator-version difference, not a platform one, and it is outside this item. Anyone reproducing a seal should use the ORIONCORE revision its receipt names.

## What changed

- `tools/asm_trace_compare.py`: says whether two trace shards are byte-identical, and if not whether they are equivalent (same records, keys and non-float values apart from the network hash, every float within 1e-12). Run on the seal against the ulp probe: `equivalent: true`, largest gap 6.66e-16.
- `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_001_generator.py`: new manifests carry a known limitation saying the traces hash is platform-scoped, and the generation receipt records the host (system, machine, Python, numpy). Committed manifests are unchanged.
- `tests/test_asm_trace_compare.py`: four tests.

## Not done, and why

Making traces byte-stable across platforms would mean changing how QSFE draws its population (for example quantising each beta draw), which changes every forecast and network hash. The ASM rules treat that as a forecast-changing change (QSFE major bump) that re-seals every dataset. Nothing needs it: the differences are below any training signal. If byte-stable traces are wanted later, route it to CloudBank as a QSFE major bump.

To confirm on the Mac (owner's machine, not run here): regenerate asm-002b there and run `python3 tools/asm_trace_compare.py <sealed traces.jsonl> <mac traces.jsonl>`; it should print `"equivalent": true`.
