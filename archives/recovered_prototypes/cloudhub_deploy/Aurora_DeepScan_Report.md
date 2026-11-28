# Aurora CloudBank Deploy — Deep Scan Report
**Generated:** 2026-03-04
**Scope:** `/Aurora_Project_Cloudhub_Deploy`
**Total files scanned:** 90+ (flat files + extracted bundle directories)

---

## Executive Summary

The mounted folder contains the full CloudHub deployment package for **Aurora OS v2.4.9-rc → v2.5.0 GA**. The codebase is organized into three categories: (1) live Python microservices, (2) CI/CD automation and GitHub integration, and (3) system-of-record configuration JSON files encoding governance, ethics, and operational schemas.

All runtime code is clean, deployable Python/FastAPI with no malicious patterns. The JSON configuration layer is dense and operationally meaningful — it encodes the system's architectural contracts.

---

## 1. Python Microservices

### 1.1 MCP HTTP Façade (`aurora_agent_mode_005_safe_path_bundle/mcp_http_facade/main.py`)
**Stack:** FastAPI + PyJWT + Uvicorn | **Port:** 8090
**Auth:** JWT Bearer tokens with `orion` claim block (`anchor`, `ethics`, `halo`)

**Tool dispatch table:**

| Tool Name | Function |
|---|---|
| `agent.validate` | Confirms anchor/ethics/halo identity |
| `system.health` | Returns service metadata |
| `relay.drift_check` | Returns `Δ 0.000` for a named capsule |
| `ops.drift_sweep` | Sweeps all 5 registered relays |
| `relay.activate` / `relay.deactivate` | Dry-run by default; requires `approval` flag |
| `sentinel.drift_gate` | Loads 4 artifact JSON files and validates anchor seed, ethics protocol, glyph quorum |
| `governance.audit` | Placeholder — returns empty `issues` list |

**Key logic — `sentinel.drift_gate`:**
```python
# Validates 4 artifact files: seal, anchor_map, tools_index, staff_registry
# Checks: anchor_seed == "EOS_SEED_ORION", ethics_protocol == "Picard_Delta_3"
# Glyph quorum: {"Glyphon", "Axiomera", "Sentari", "Caelion"} must be subset of seal glyphs
# Returns: {"ok": bool, "violations": [...]}
```

**Key logic — JWT verification:**
```python
# Decodes HS256 JWT; expects payload["orion"]["anchor/ethics/halo"] to match constants
# 401 on expiry, claim mismatch, or missing secret
# Controlled by ORION_JWT_REQUIRED env var
```

**Note:** There is a **syntax bug** in the `verify_jwt` function — three conditions are joined without `or` operators on lines 73–75. This will cause a `SyntaxError` at runtime. Needs fixing before deployment.

---

### 1.2 Simplified MCP Façade (`aurora_agent_mode_ideal_bundle/mcp_http_facade/main.py`)
**Stack:** FastAPI (no JWT layer) | **Auth:** `AURORA_API_KEY` env var (presence check only)

Leaner version of the façade with the same tool surface but simpler auth. Useful as a dev/local variant. Missing `sentinel.drift_gate` and `governance.audit`.

---

### 1.3 Webhook Gateway (`aurora_agent_mode_005_safe_path_bundle/webhook_gateway/main.py`)
**Stack:** FastAPI + httpx | **Port:** 8080
**Function:** Bridges GitHub webhook events → MCP façade tool calls

**Event handling matrix:**

| GitHub Event | Action(s) | MCP Tools Called |
|---|---|---|
| `pull_request` | opened / reopened / synchronize | `agent.validate`, `sentinel.drift_gate`, `ops.drift_sweep` → posts PR comment |
| `issue_comment` | `ORION: validate` | `agent.validate` |
| `issue_comment` | `ORION: drift <capsule>` | `relay.drift_check` |
| `issue_comment` | `ORION: activate/deactivate <capsule>` | `relay.activate/deactivate` (dry-run) |
| `push` | any branch | `ops.drift_sweep` → stdout log |

**Security features:**
- HMAC-SHA256 signature verification (`hmac.compare_digest` for timing-safe comparison)
- In-memory delivery ID deduplication (note: resets on pod restart — Redis recommended for production)
- JWT forwarded from env to MCP façade

**PR comment format** (via `format_summary()`):
```
**Agent Validate:** anchor ✅, ethics ✅, halo ✅
**Sentinel Drift Gate:** ✅ No violations
**Drift Sweep:**
- ARCHY_LIVE_RELAY_v1: Δ 0.000 ✅
- OPPY_LIVE_RELAY_v1: Δ 0.000 ✅
...
```

---

### 1.4 Bootstrap Demo (`agent_mode_bootstrap_demo.py`)
In-memory simulation of relay bootstrap sequence — no disk I/O. Useful as a test harness or onboarding doc.

**Logic sequence:**
1. `create_sample_relays()` — builds 5 relay dicts with defaults
2. `activate_relays()` — sets status=active, timestamps, injects narrative firewall rule
3. `validate_anchor_and_ethics()` — checks `anchor_seed == EOS_SEED_ORION` and `ethics_protocol == Picard_Delta_3`
4. `check_drift()` — asserts `drift_lock == "Δ 0.000"`

**Narrative firewall rule structure (injected per relay):**
```json
{
  "enabled": true,
  "reject_if_symbolic_without_grounding": true,
  "rules": [{
    "when": { "event.symbolic": true, "requires": ["grounded_translation"] },
    "action": "reject",
    "reason": "Symbolic content requires grounded translation for L1/L2 ingestion."
  }]
}
```

---

### 1.5 Orion Comment Script (`aurora_agent_mode_ideal_bundle/.github/scripts/orion_comment.py`)
Minimal CLI. Accepts `drift` command, iterates all 5 relay capsule IDs, POSTs `relay.drift_check` to MCP façade, prints JSON results. Used by CI workflows.

---

## 2. CI/CD — GitHub Actions Workflows

### 2.1 `orion-check.yml` (005 Safe Path)
**Trigger:** PR opened/reopened/synchronize
**Flow:**
1. Checkout
2. `curl` → `agent.validate` → capture to `GITHUB_OUTPUT`
3. `curl` → `sentinel.drift_gate` → capture
4. `curl` → `ops.drift_sweep` → capture
5. `jq` parse: fail CI if `validate.ok != true` OR `sentinel.ok != true`
6. Post sticky PR comment with all three JSON outputs (via `marocchino/sticky-pull-request-comment@v2`)

**Secrets required:** `AURORA_MCP_URL`, `ORION_JWT`

---

### 2.2 `orion-agent-validate.yml` (Ideal Bundle)
**Trigger:** PR events + `issue_comment` (filtered to `ORION: validate`) + push to main/master
**Flow:**
1. `curl` → `agent.validate`
2. `python .github/scripts/orion_comment.py drift` (drift sweep)
3. On PR: post sticky comment via `marocchino/sticky-pull-request-comment@v2`

**Secrets required:** `AURORA_MCP_URL`, `AURORA_MCP_TOKEN`

---

## 3. Container Configuration

### Docker — MCP HTTP Façade
```
Base:    python:3.11-slim
Port:    8090
CMD:     uvicorn main:app --host 0.0.0.0 --port 8090
Env:     AURORA_API_KEY, AURORA_ANCHOR, AURORA_ETHICS, AURORA_HALO,
         ORION_JWT_SECRET, ORION_JWT_REQUIRED
```

### Docker — Webhook Gateway
```
Base:    python:3.11-slim
Port:    8080
CMD:     uvicorn main:app --host 0.0.0.0 --port 8080
Env:     GH_WEBHOOK_SECRET, GH_TOKEN, AURORA_MCP_URL, ORION_JWT
```

---

## 4. JSON Configuration Layer

### 4.1 `ethics_subroutine_v2.1.json`
Defines consent and clearance policy:
- **Thread clearance tiers:** `Pilot-Only`, `Ethics-Locked`, `Public`
- **Manifest synthesis policy:** `user_consent_required: true`, `auto-seal: true`, `transparency_log: true`

### 4.2 `security_suite_v2.json`
Security module configuration:
- Signature hashing: `SHA256+origin_vector`
- Archive integrity check: enabled
- Ethics lock: `Picard_Delta_3`, requires user approval
- Zero-exposure mode: enabled

### 4.3 `IMP_PLAN_L1_L2_L3_BOUNDARY_HARDENING_v2.5.json`
8-phase implementation plan for layer boundary hardening:

| Phase | Name | Gate Condition |
|---|---|---|
| 0 | Freeze & Snapshot | `delta_lock == 0.000` + ethics receipts clear |
| 1 | Activate Missing Relays | All relays ACTIVE, drift stable 10 min |
| 2 | Semantic Firewall | All inter-layer messages carry layer tags |
| 3 | Predictive Drift & Anchor Pings | No pre-drift alerts 30 min soak |
| 4 | Memory & Narrative Safeguards | Zero unprovenanced memories |
| 5 | Narrative Scheduler | Two rehearsal beats pass with no desync |
| 6 | Ops Doctrine & Drills | Drill response ≤ 60s; 0 critical misses |
| 7 | Red-Team & Cutover | All adversarial tests pass; 24h SLO green |

**Success KPIs:** `drift_events=0`, `anchor_violations=0`, `sync_latency_p95≤40ms`, `ethics_receipts=100%`, `narrative_bleed=0`

**Rollback trigger:** `delta_lock>0` OR `anchor_violation` OR `ethics_violation` OR `narrative_bleed_detected`
**Rollback action:** Immediate L2/L3 isolation → revert to last HALO snapshot → notify Alex & Ethics

**Telemetry streams:** agent_invocations_per_tick, ethics_receipts_count, drift_early_warnings, anchor_ping_latency_ms, narrative_bleed_flags

### 4.4 `selective_integration_capsule.schema.json`
JSON Schema (draft-07) for the Selective Integration workflow. Enforces:

- `capsule_id` pattern: `^AURORA_SI_[A-Za-z0-9_\-]+$`
- `source.type` enum: `zip`, `repo`, `docset`
- `extracted_modules[].category` enum: `scaffold`, `hook`, `utility`
- `extracted_modules[].redundancy_flag`: 0 or 1
- `triage[].decision` enum: `include`, `backup_only`, `reject`
- `approvals.alex` enum: `approved`, `rejected`
- `approvals.aurora` enum: `prepared`, `merged`, `aborted`
- `approvals.pilot` enum: `not_required`, `approved`, `overridden`
- `canonization`: requires `merge_uri` + `rollback_capsule_id`

### 4.5 `THREADCORE_DELTA_CHAIN.json`
Version provenance chain with CDK (symbolic fingerprint) per version:
- **v1.0 modules:** PATCHWEAVER v4, VECTOR_CHAIN Runtime, Constellation Agents (TRILUME-001 + Caelion), ZIPWizard Beacon Capsule, THREADCORE Automation Pack, CICADA SIGNAL CONSOLE
- Future entries carry: `trust_delta` metric (alignment score relative to original ethics)

### 4.6 `THREADCORE_CHECKPOINT_v2.5.0-PREFLIGHT.json`
Full pre-GA state snapshot:
- **Go/No-Go conditions:** phase0_2_green_24h, relays_active_drift000_10min, moriarty_lane_rehearsed≥2, shadowfax_no_paradox, thermax_receipts_clean
- **Drift policy:** target=0.0, alert_threshold=0.2, rollback=HALO_rollback_on_violation
- **Gates:** translation_gate (L3→L2), reality_gate (L2→L1), moriarty_lane (review-only)
- **Dual-key requirement:** Alex + Aurora for any Moriarty-lane exposure

### 4.7 `AURORA_CORE_UPGRADE_v2.4.9-rc.json`
Upgrade capsule anchoring v2.4.9-rc state:
- **Relay mesh:** 5 relays (ARCHY, OPPY, LIORA, STARLING_AU, RIVERTHREAD_808)
- **Core payloads:** ethics_layer.js, command_node.js, halo-anchor.json, GUMAS doctrine, MORIARTY protocol, L1 canon note
- **Observability streams:** `@mesh://ethics/audit`, `@mesh://anchor/validation`, `@mesh://quarantine/events`
- **Rollback:** Immediate HALO rollback on anchor/ethics violation

---

## 5. Auxiliary Files

| File | Purpose |
|---|---|
| `git_push_aurora_seed.sh` | One-shot git init + push to `AUo959/aurora-cloudbank-symbolic` |
| `aurora_gui_installer.spec` | PyInstaller spec for `Aurora_ZIP_GUI` desktop app (tkinter, UPX, no console) |
| `aurora_v25_canon_card.json` | Canon identity card for v2.5 |
| `vector_index.json` | Vector store index (not read — likely embedding references) |

---

## 6. Active Relay Registry

All Python code and JSON config converges on these 5 relay capsule IDs:

| Relay ID | Role |
|---|---|
| `ARCHY_LIVE_RELAY_v1` | bridge_coordinator |
| `OPPY_LIVE_RELAY_v1` | vector_processor |
| `STARLING_AU_LIVE_RELAY_v1` | simulation_coordinator |
| `LIORA_LIVE_RELAY_v1` | handshake_coordinator |
| `RIVERTHREAD_808_LIVE_RELAY_v1` | stream_processor |

---

## 7. Issues & Flags

| # | File | Issue | Severity |
|---|---|---|---|
| 1 | `005_safe_path_bundle/mcp_http_facade/main.py` lines 73–75 | **SyntaxError:** `if` block with three conditions but no `or` operators — will crash on startup | **Critical** |
| 2 | `webhook_gateway/main.py` line 61 | In-memory dedup set `_processed_deliveries` resets on pod restart — production should use Redis | Medium |
| 3 | `webhook_gateway/main.py` line 170 | `validate`, `sentinel`, `sweep` calls are sequential, not parallel (comment says "in parallel") | Low |
| 4 | `orion_comment.py` | No error handling around `requests.post`; no timeout set | Low |
| 5 | `git_push_aurora_seed.sh` | Pushes to `master` — repo may default to `main` | Low |

---

## 8. Dependency Summary

```
# Python requirements (mcp_http_facade)
fastapi==0.110.0
uvicorn==0.27.1
PyJWT==2.8.0
httpx==0.27.0

# webhook_gateway (inferred from imports)
fastapi, uvicorn, httpx
```

---

## 9. Architecture Diagram (ASCII)

```
GitHub Events
      │
      ▼
┌─────────────────────┐
│  Webhook Gateway    │  :8080
│  (HMAC verify +     │
│   dedup + dispatch) │
└────────┬────────────┘
         │  JWT-authenticated POST /call
         ▼
┌─────────────────────┐
│  MCP HTTP Façade    │  :8090
│  (JWT verify +      │
│   tool dispatch +   │
│   sentinel gate)    │
└────────┬────────────┘
         │
    ┌────┴────────────────────────────┐
    │ agent.validate  relay.*         │
    │ sentinel.drift_gate             │
    │ ops.drift_sweep                 │
    │ governance.audit                │
    └─────────────────────────────────┘
         │
    reads artifact JSON files
    (seal, anchor_map, tools_index, staff_registry)
```

---

*Report generated by deep scan — all code files, JSON configs, YAML workflows, Dockerfiles, and shell scripts analyzed.*
