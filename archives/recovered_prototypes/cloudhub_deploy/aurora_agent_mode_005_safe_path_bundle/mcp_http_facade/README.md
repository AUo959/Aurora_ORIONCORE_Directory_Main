# MCP HTTP Façade

This directory contains a standalone HTTP façade for the Aurora Cloudbank
**Agent Mode** system.  The façade exposes a simple HTTP API around
MCP tools, providing a bridge between webhook events, continuous
integration pipelines and other systems that cannot talk to the
underlying MCP through the standard stdin/stdout protocol.  It
implements a subset of the MCP endpoints in Python using FastAPI.

## Features

* **JWT authentication** – All incoming requests must include a
  Bearer token in the `Authorization` header.  The token is
  validated with the secret defined in the `ORION_JWT_SECRET`
  environment variable.  Claims for `anchor`, `ethics`, and `halo`
  are verified against environment variables (defaults provided).
* **Anchor, ethics and HALO enforcement** – The façade rejects
  requests if the embedded claims do not match the configured
  constants.  This ensures that every tool invocation upholds
  continuity and ethical constraints.
* **Tool dispatch** – The façade currently implements the following
  tools:
  - `agent.validate` — return anchor, ethics, halo and token presence.
  - `system.health` — report basic environment health.
  - `relay.status` — placeholder for per‑relay status checks.
  - `relay.drift_check` — report drift for a relay capsule.
  - `ops.drift_sweep` — run drift checks across all relays.
  - `relay.activate` / `relay.deactivate` — dry‑run activation hooks.
  - `sentinel.drift_gate` — read the continuity seal and anchor map
    from the repository to detect any violations.
  - `governance.audit` — placeholder for future compliance checks.

## Usage

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Set environment variables.  At minimum you must set
   `ORION_JWT_SECRET` to a strong, random string.  The default anchor
   seed, ethics protocol and HALO graft can be overridden if your
   deployment uses custom values.  For example:

   ```bash
   export AURORA_API_KEY="<your-api-key>"
   export ORION_JWT_SECRET="$(openssl rand -hex 32)"
   export ORION_JWT_REQUIRED=true
   ```

3. Run the server using Uvicorn:

   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8090
   ```

4. Generate a JWT with the necessary claims (anchor, ethics, halo) and
   sign it using the same `ORION_JWT_SECRET`.  Include this token in
   the `Authorization` header as `Bearer <token>` when making requests.

5. Send POST requests to the `/call` endpoint with a JSON body
   containing a `tool` name and an optional `params` object, e.g.:

   ```bash
   curl -X POST \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"tool":"agent.validate","params":{}}' \
     http://localhost:8090/call
   ```

The façade will respond with structured JSON.  Consult `main.py` for
detailed behaviours of each tool.

## Docker

To build and run the façade in a container:

```bash
docker build -t aurora-mcp-facade .
docker run -p 8090:8090 \
  -e AURORA_API_KEY=... \
  -e ORION_JWT_SECRET=... \
  aurora-mcp-facade
```

## Disclaimer

This example is provided as a starting point.  You should extend
`main.py` to dispatch to your real MCP backend and handle any
additional tools required by your environment.  Always enforce
appropriate authentication and authorisation when exposing endpoints to
untrusted networks.