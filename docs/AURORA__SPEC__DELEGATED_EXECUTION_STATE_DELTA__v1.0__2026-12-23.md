# Delegated execution and state-delta contract v1.0

- Issue: ORIONCORE #95 (archived at `catalog/backlog_archive/orioncore-95.md`)
- Parent work order: ORIONCORE #90
- Contract: `catalog/contracts/aurora_delegated_execution_v1.json`
- Gate: `tools/delegated_execution.py`
- Tests: `tests/test_delegated_execution.py`

## The rule

Delegated model work is an ephemeral execution tree, not an authority tree. A coordinator and its subagents may:

- read a bounded snapshot;
- call tools that Aurora owns;
- return findings, plans, evidence and candidate state deltas.

They may not:

- promote anything to CanonRec;
- change deterministic L1 state outside its own transition contracts;
- take authority from model confidence or from agreement among subagents;
- rewrite a symbolic invariant.

```text
governed state -> bounded snapshot -> coordinator -> subagents and Aurora tools
  -> findings and candidate deltas -> this gate -> owning surface's own contract
  -> committed revision, reported back into the envelope
```

The gate decides. It never writes. An accepted staging delta becomes a Canon Operations bridge request and goes through the bridge's six gates (`tools/canon_ops_intake.py`), as the vertical slice in ORIONCORE #50 does. An accepted runtime delta goes through the transition contract registered for its surface. `commit.final_revisions` is filled only from what that surface reports.

## The envelope

The envelope schema is `envelope_schema` in the contract. It records:

| Part | Holds |
| --- | --- |
| `task` | Task ID and root task ID |
| `input_state` | Each surface the work read, with the revision it read |
| `execution` | Mode, model, reasoning effort, the Responses features in use, and the subagent limit in Multi-agent mode |
| `agents` | The tree: one coordinator root, then subagents or workers by parent |
| `tool_calls` | Call ID, agent, tool, owner (`aurora` only) and a hash of the output |
| `findings` | Findings by agent, with evidence references |
| `candidate_deltas` | Delta ID, agent, authority class, surface, base revision, operation, payload hash and the tool calls behind it |
| `authority_requested` | The highest authority class the task asked for |
| `validation` and `commit` | Added by the gate and by the owning surface |
| `telemetry` | Tokens, cached and cache-write tokens, latency and cost, where the provider reports them |

An envelope that holds private model reasoning is refused whole. That covers `reasoning`, `reasoning_summary`, `chain_of_thought`, `encrypted_content` and similar keys, anywhere in the envelope. An audit replays from the snapshot revisions, the tool-call output hashes and the payload hashes, not from model reasoning.

## Authority classes

| Class | Rank | What it may propose |
| --- | --- | --- |
| `findings_only` | 0 | Nothing. Any delta is rejected. |
| `staging_request` | 1 | A staging change on `canon_ops.staging.L1` or `canon_ops.staging.L2` through `create_staging_claim`, `revise_staging_claim` or `attach_outcome` |
| `runtime_transition` | 2 | A change to a surface listed in `transition_contracts` |

## Rejection rules

The gate rejects a delta, with a finding, when any of these is true:

- Its class is unknown, or ranks above `authority_requested`.
- Its operation is a canon operation (`promote_to_canon`, `write_canon` and the others in `forbidden.operations`).
- Its surface is canon or deterministic L1 state.
- Its `authority_basis` is model confidence, subagent consensus or self-report.
- A staging delta names a surface or operation outside the bridge's staging set.
- A runtime delta names a surface with no registered transition contract.
- Its surface was not in the bounded snapshot.
- Its base revision is not the surface's current revision, so the delta is stale.
- It cites a tool call that is not in the envelope.
- It repeats a delta ID.

Other deltas in the same envelope are still decided on their own. The status is `PASS` when every delta is accepted, `PARTIAL` when some are, and `REJECTED` when none are.

The gate refuses the whole envelope when:

- the schema fails, or a tool call's owner is anything but Aurora;
- the tree has no single coordinator root, has an orphan, or credits work to an agent outside it;
- the lifecycle rules below are broken.

## Model roles

These were recorded on 2026-10-04 in issues #90 and #95 from OpenAI's model and guide pages. They need checking again before any implementation or paid use. This contract does not authorize a default-model switch.

| Role | Model | Use |
| --- | --- | --- |
| Worker | GPT-6 Luna | Cheap, bounded, high-volume work |
| Coordinator and builder | GPT-6.1 Sol | Delegated agentic work, including the Responses Multi-agent root |
| Frontier escalation | GPT-6 Astra | Tasks where the gain justifies the cost. Not assumed to be a Multi-agent coordinator. |

CloudBank's model catalog (CloudBank PR #1680, verified 2026-11-08) already routes general and code work to GPT-6.1 Sol and keeps Astra explicit-only. That matches these roles.

## Context lifecycles

The two modes are checked separately, so an assumption from one does not leak into the other.

**Single-agent mode:**

- GPT-6.1 Sol offers reasoning effort `low`, `medium`, `high`, `xhigh` and `max`, and not `none`.
- `/responses/compact`, `reasoning.summary`, `max_tool_calls`, parallel tool calls and async tools are all available.
- `configuration_update` can change reasoning effort mid-conversation and keep prompt-cache eligibility. It cannot be combined with automatic compaction or truncation, and the gate refuses that pair.

**Multi-agent mode (beta):**

- The root must be a documented Multi-agent coordinator (`gpt-6.1-sol` or `gpt-5.6`). Astra is refused here.
- Subagents share the request's model and tools. The default limit is 3 concurrent subagents. Raise it only after measuring quality, latency and cost.
- Server-side compaction runs on its own for the root and each subagent.
- `/responses/compact`, `reasoning.summary`, `max_tool_calls` and `configuration_update` are not supported, and the gate refuses an envelope that claims them.
- Async tools cannot be combined with parallel tool calls.

Mid-turn steering is a GPT-6 Responses WebSocket feature. It changes the instructions inside a turn, not the authority of the result.

## Child tickets

- CloudBank #1625: prototype GPT-6.1 Sol Multi-agent behind this boundary, returning candidate deltas rather than changing state, behind a feature flag. Its surface is registered as `cloudbank.runtime.session_state`.
- AuroraOS #13: find out whether the Mastra and Vercel provider stack can expose the beta Responses controls safely. Its surface is registered as `auroraos.agent.working_memory`.

Both are open. Each one's own contract is what applies an accepted delta. No CanonRec ticket is opened, because no canon-policy change is proposed. CanonRec stays an authority dependency.

## Check an envelope

```bash
python -m tools.delegated_execution tests/fixtures/delegated_execution/envelope_multi_agent.json \
  --revisions revisions.json
```

`revisions.json` maps each surface to its current revision. The command exits with 0 on `PASS`, 1 when any delta is rejected, and 2 when the envelope is refused whole.
