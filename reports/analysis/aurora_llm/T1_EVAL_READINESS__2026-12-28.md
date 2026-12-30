# T1 model comparison readiness (2026-12-28)

Queue item: `gh-orioncore-90` (charter section 4, step 4). Track: T1. Authority: none. No billed call was made, and no routing, catalog entry or default changed. Follows [the harness receipt](T1_EVAL_HARNESS_RECEIPT__2026-12-21.md).

## Result

Claude can now be scored. The paid run should still wait, because newer versions of all four models in the catalog are on sale.

## What closed since 2026-12-21

| Gap | State | Evidence |
| --- | --- | --- |
| Claude tool calls were dropped | Fixed on main 2026-12-27, with a mocked-client test | CloudBank #1943 (`3e7c2dc`) |
| Claude output prices were unknown | Recorded: Opus 5 $25, Sonnet 5 $10 per 1M tokens, read 2026-12-28 on [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing) | CloudBank #1960 (open) |
| The live command never passed the Anthropic key on, so every Claude call would have failed sign-in | Fixed. A missing key now stops the run before any call | CloudBank #1960 (open) |

Offline plan, worst case for the 8 tasks: Claude Opus 5 $0.41, Claude Sonnet 5 $0.17, GPT-6.1 Sol $0.17, GPT-6 Astra $0.83; $1.57 for all four.

## The catalog is behind the providers

| In the catalog | Current version | Input / output per 1M, catalog model | Input / output per 1M, current version |
| --- | --- | --- | --- |
| `claude-opus-5` | `claude-opus-5-6` | $5 / $25 | $4 / $20 |
| `claude-sonnet-5` | `claude-sonnet-5-6` | $2 / $10 | $2 / $10 |
| `gpt-6.1-sol` | `gpt-6.2-sol` | $2 / $10 | $2 / $10 |
| `gpt-6-astra` | `gpt-6.3-astra` | $10 / $50 | $8 / $40 |

Claude figures were read directly on 2026-12-28. The current GPT figures come from a copy of [OpenAI's pricing page](https://developers.openai.com/api/docs/pricing) stored 2026-12-27; the page could not be opened directly from this session. That copy no longer lists the two GPT models in the catalog. The part of OpenAI's deprecations page that was read gives no shutdown date for either.

Scoring only the catalog models would spend money on a choice between superseded versions. The next step is `cloudbank-t1-current-candidates`: add the current versions with routing off, and let the harness score a model that is in the catalog but not routed.

## Caveats for the run

- Claude and GPT will not think equally hard by default. The interface sends `medium` effort to GPT and nothing to Claude, whose Opus 5 and Sonnet 5 default to `high`. Set or report effort per model.
- Eight tasks can show a gross failure. They cannot separate two models that are close.
