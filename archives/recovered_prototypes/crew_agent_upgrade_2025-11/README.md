# Crew agent upgrade, November 2025 (recovered)

Status: archived design source. Not canon, not runtime code, not an approval to activate anything.

## Where it came from

Seven files, byte for byte, from CloudBank commit `03f7c4f8a08f95e99d4076b9007ad2867002b261` (2025-11-24).
The branch `claude/review-recent-agents-01JLVAkok774R7ERR7XjN6hS` never had a pull request and no longer exists.
The commits were found on 2026-12-26 in a local clone with no branch pointing to them. GitHub still serves them by
commit ID. `MANIFEST_SHA256.txt` pins the files under `original/`.

| Commit | Content |
| --- | --- |
| `b5ea8957` | Package files and UTC fixes (the crew package init landed on main separately) |
| `2cc04bb2` | Five-phase integration plan, enhanced base agent, Martinez example, demo |
| `49bc1920` | Review summary |
| `e3ec183f` | Model definitions for Claude 4.5 and GPT 5.1 (superseded, not copied) |
| `03f7c4f8` | Institutional architecture v2.0.0 |

## What it proposed

Turn the 35 mock crew agents in `src/agents/crew/` into agents with model reasoning, memory, tools, coordination,
ethics checks and learning. Only a phase 1 proof of concept was written.

## Checked on 2026-12-26

- The code does not run as committed. At `03f7c4f8` importing it fails because `AIModel.GPT_5_CODEX` is missing.
- On CloudBank main at `e46d5068` the base module imports, but `example_martinez.py` uses `List` without importing it.
  With that fixed, constructing the agent fails because `AIModel.CLAUDE_45_SONNET` is missing.
- It calls `R2AgentTelemetry(agent_id=...)`, which does not match the current constructor.
- By reading the code: `_ethics_precheck` returns no violation when the engine is missing or raises, so the check fails open.
- By reading the code: tool calls are plain HTTP requests with no credentials or permission check.
- By reading the code: each agent creates its own memory manager without a storage path.

## How it relates to current work

This mapping was made from the documents and pull requests on 2026-12-26. It is a proposal for the owners of that work.

| 2025 phase | Current work | Use the 2025 material for |
| --- | --- | --- |
| 1. Reasoning and memory | CloudBank `simulation/l1_runtime.py`, #1920, #1926 | The task flow: check, recall, reason, act, check, record |
| 2. Tools | #1926 plans an evidence-scoped tool gateway; OPAL2 tool policy | The list of tools per role, as requirements only |
| 3. Coordination | ORIONCORE #420 (watch handoff) | Delegation, peer review, knowledge sharing and consensus with dissent recorded |
| 4. Ethics | ORIONCORE #406, #413 | The idea of checks before and after an action |
| 5. Learning | CloudBank #1921 | Outcome tracking per task |

The architecture document also has a three-level authority table with escalation triggers, which #1926 and #420 do not have.

## Do not carry over

- The code. Build on the L1 runtime, which already keeps individual knowledge, delivery and restart state.
- Crew members operating real CloudBank deployments and security. The 2025 text mixes the station's crew with the
  software project's infrastructure.
- Role prompts as proof of judgment. COG-001 says no role, biography or prompt should prescribe an answer.
- The performance targets. No measurement supports them.
- Personal details, titles and authority levels as facts about crew. Those come from CanonRec only.
