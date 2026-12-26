# T1 eval harness receipt (2026-12-21)

Queue item: `gh-orioncore-90` (charter section 4, step 4). Track: T1 model routing and catalog. Authority: none. This receipt changes no routing, no catalog entry and no default, and it records no billed calls.

## What was built

CloudBank PR [#1859](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1859) (branch `claude/project-thread-uu3w7k`, commit `508685d`) adds `modules/ai_core/t1_eval/`:

| Part | What it does | Network |
| --- | --- | --- |
| `tasks_v0_1.json` | 8 fixed tasks: canon drift (2), invariant adherence (2), structured output (3), tool call (1). Each task has a reference answer; the loader refuses a set whose references fail their checks | none |
| `plan` | Worst-case tokens and cost per catalog model (max-token floor 2,048 so reasoning models are not cut off) | none |
| `run` | One call per model per task, with `fallback_chain=[model]` so a failure is never answered by another model. Refuses without `allow_spend`, a positive `max_usd` and a known output price; stops before a call could pass the cap | billed |
| `score` | Pass rate by category, tokens, latency, cost and cost per success. A missing task or a reply from another model fails | none |

Tests: `tests/test_t1_eval_harness.py`, 12 pass.

## Offline plan (8 tasks)

| Model | Input tokens (est.) | Input $ | Worst-case total $ |
| --- | --- | --- | --- |
| gpt-6.1-sol | 650 | 0.0013 | 0.165 |
| gpt-6-astra | 650 | 0.0065 | 0.826 |
| claude-opus-5 | 650 | 0.0033 | UNKNOWN |
| claude-sonnet-5 | 650 | 0.0013 | UNKNOWN |

The worst case assumes every reply uses the full 2,048-token cap. The catalog records only input prices. The output prices for GPT-6.1 Sol ($10/M) and GPT-6 Astra ($50/M) come from the sources cited in #90. No repo source records output prices for Claude Opus 5 or Sonnet 5, so they are UNKNOWN, and `run` refuses those models until a dated price is supplied.

## Findings

1. **Claude tool calls are dropped.** CloudBank `UnifiedAIInterface._execute_anthropic` does not forward `request.functions`, so the tool-call task fails for both Claude models on the current interface. Queue item `cloudbank-anthropic-tool-forwarding`.
2. **Output prices are missing from the catalog**, so the catalog cannot state a call's cost. The harness keeps a sourced table until the catalog gains an output-price field.

## What is left on step 4

- The live run is paid provider spend, which is an owner gate (charter section 5). It needs the owner's go, with a cap, and API keys for the providers being scored.
- Before the run, record dated Claude output prices, or leave Claude out of the first run.
- After the run, a dated results receipt follows. Only then may a routing default change, and that change needs its own PR.
