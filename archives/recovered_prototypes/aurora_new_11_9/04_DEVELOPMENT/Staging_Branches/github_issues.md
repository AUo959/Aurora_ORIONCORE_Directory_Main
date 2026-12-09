# Aurora Cloudbank Symbolic – Issue Drafts

This document outlines a series of proposed GitHub issues to address the gaps identified in the recent external review of the **aurora‑cloudbank‑symbolic** repository.  Each issue is formatted for direct copy/paste into GitHub.

## 1. Integrate OPPY v2.1, HR Module v3.0 and Quantum Forge into the MCP / FastAPI

**Summary**

The OPPY v2.1 navigator, advanced HR module and Quantum Forge integration exist in the codebase but are not currently accessible via the main FastAPI application or the MCP command router.  This results in fragmentation and limits system demonstration.

**Tasks**

1. Expose new endpoints for each module in `api/aurora_gui_cloudhub_fastapi.py` (e.g. `/oppy`, `/hr`, `/quantum`) that forward requests to the appropriate module functions.
2. Update `mcp_command_router.py` to register these modules as capsules within the MCP bridge and handle commands accordingly.
3. Assign each module a capsule ID and ensure they are included in the ZIPWIZ handshake and anchor/ethics enforcement.
4. Write integration tests to confirm the modules respond correctly via FastAPI and that requests flow through MCP and ZIPWIZ layers.

**Acceptance Criteria**

- New FastAPI routes exist and return module data in JSON format.
- Modules are registered with MCP and visible in the bridge health check.
- Basic e2e test passes for each new endpoint.

## 2. Consolidate ThreadCore Payloads and Unify State Management

**Summary**

Multiple THREADCORE bundles (e.g. `macroready`, `driftpulse`, versions v3.3–v3.4) are present in the repository.  This increases complexity and can cause drift between symbolic state machines.

**Tasks**

1. Create a `threadcore_registry.json` that lists all valid THREADCORE payloads and their versions.
2. Use `scripts/threadcore_classifier.py` to classify existing payloads and mark deprecated or drifted versions.
3. Consolidate all core functionalities into a single canonical `threadcore_v3.5.1` payload; update references throughout the code to use this canonical version.
4. Add documentation describing how to update or extend the canonical ThreadCore.

**Acceptance Criteria**

- Registry file exists and defines a single canonical payload.
- All modules refer to the canonical payload.
- Deprecated payloads are removed or archived with clear warning.

## 3. Consolidate MCP Bridge Logic into a Single Configuration

**Summary**

The current MCP bridge logic is split across multiple files (`mcp_security.py`, `mcp_command_router.py`, `mcp_bridge_core.json`).  There is no single authoritative source of truth for capsules and their security context.

**Tasks**

1. Centralize capsule definitions and security settings in `modules/symbolic_core/mcp_bridge_core.json`.
2. Refactor `mcp_command_router.py` and `mcp_security.py` to read configuration from this single file.
3. Include anchor seed and ethics protocol enforcement in the centralized configuration.
4. Write a loader function (e.g. `load_mcp_configuration()`) to be reused across modules.

**Acceptance Criteria**

- A single JSON file defines all capsule IDs, anchor seeds and ethics protocols.
- Router and security modules read from this file without duplication.
- MCP bridge health endpoint displays consolidated information.

## 4. Add RBAC and OAuth2 Authentication

**Summary**

The current security middleware uses custom CSRF tokens and WebSocket secrets but lacks role-based access control (RBAC) and federated authentication.  Implementing a standard authentication and authorization layer will support enterprise deployment.

**Tasks**

1. Define role models (e.g. `admin`, `relay_operator`, `observer`) in a new `security_roles.py` module.
2. Integrate `fastapi_users` or another OAuth2 library to provide login and token management.
3. Decorate sensitive FastAPI routes with role requirements; ensure public routes remain accessible with proper rate limiting.
4. Update the configuration to support environment-based OAuth credentials (client IDs, secrets).

**Acceptance Criteria**

- Users can authenticate via OAuth2 and receive JWT or session tokens.
- Routes enforce RBAC policies; unauthorized requests return HTTP 403.
- Documentation is updated with guidance on setting up OAuth credentials.

## 5. Activate Telemetry and Observability

**Summary**

Although telemetry utilities (`src/observability/telemetry.py`) and OpenTelemetry documentation exist, they are not actively wired into the FastAPI application.

**Tasks**

1. Call `get_telemetry()` in the FastAPI app startup to initialize metrics and tracing exporters.
2. Add a `/metrics` endpoint via Prometheus integration to expose telemetry data.
3. Instrument critical parts of the code (e.g. relay handlers, MCP router) using `trace_operation()` and `record_feature_usage()`.
4. Ensure logs and metrics capture ZIPWIZ beacon stats, drift locks and anchor sync latency.

**Acceptance Criteria**

- Telemetry exports metrics and traces; Prometheus can scrape them.
- Key operations are instrumented with traces.
- Health dashboards reflect drift and anchor metrics.

## 6. Implement Kubernetes & CI Deployment Pipeline

**Summary**

The repository contains Kubernetes manifests and a README but lacks automation to deploy the system as part of the CI/CD pipeline.

**Tasks**

1. Write shell scripts (e.g. `k8s/deploy_relays.sh`, `k8s/deploy_firewall.sh`) to deploy relay pods, firewall, and MCP services using the existing manifests.
2. Configure GitHub Actions or other CI tooling to run tests and deploy to a staging namespace on each merge.
3. Include steps for building container images, pushing to a registry and applying Kubernetes manifests.
4. Validate that relay pods emit logs for ZIPWIZ handshakes, anchor syncs and drift status; surface these logs in CI.

**Acceptance Criteria**

- Merge commits automatically trigger test and deployment jobs.
- A staging environment is updated with new code after CI passes.
- Logs show successful initialization of relays with zero drift.

## 7. Mark Quantum Forge as Experimental and Defer Integration

**Summary**

Quantum Forge is still in research mode and should not be integrated into the production pipeline until the core system is stable.

**Tasks**

1. Add notes to the README and module docstrings marking `modules/quantum_forge` as experimental.
2. Introduce a feature flag (e.g. `quantum_ready`) that defaults to `false`; block command routing to Quantum Forge unless the flag is explicitly set.
3. Log any invocation attempts for later analysis without affecting core behavior.

**Acceptance Criteria**

- Quantum Forge code remains accessible but is clearly labeled as experimental.
- Requests to Quantum Forge endpoints return an informative message when the feature flag is disabled.

## 8. Provide a Developer & Deployment Guide

**Summary**

Developers need consolidated documentation that outlines system architecture, layer separation, relay configuration and operational procedures.

**Tasks**

1. Use the “Implementation & Deployment Guide” created earlier as a basis for a new file `docs/aurora_deployment_reference.md`.
2. Link this guide from `README.md` and other entry points (e.g. CI scripts) so developers can find it easily.
3. Keep the guide up to date with any changes to schemas, relays, or deployment pipelines.

**Acceptance Criteria**

- The new reference file exists in the repository and includes a summary of architecture, relay roles, message flow, and deployment steps.
- `README.md` includes a link to the deployment reference.
