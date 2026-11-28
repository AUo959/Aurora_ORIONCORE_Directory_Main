# Aurora Webhook Gateway

This directory contains a simple webhook gateway for the Aurora
Cloudbank project.  The gateway listens for GitHub webhook events,
verifies their authenticity, deduplicates them, and dispatches
appropriate actions to the Aurora MCP façade.  It is written in
Python using FastAPI and supports asynchronous calls to the façade and
to the GitHub API for posting comments.

## Features

* **Signature verification** – Webhooks are validated using the
  HMAC‑SHA256 signature provided by GitHub in the
  `X-Hub-Signature-256` header.  The secret is configured via the
  `GH_WEBHOOK_SECRET` environment variable.
* **Deduplication** – Each delivery ID is processed only once.  The
  current implementation uses an in-memory set; you can replace
  `_processed_deliveries` with a Redis or database store for
  persistence across restarts.
* **Command routing** – Supports basic commands via issue comments,
  such as:
    - `ORION: validate` → run `agent.validate`
    - `ORION: drift <capsule>` → run `relay.drift_check` for a specific
      relay
    - `ORION: activate <capsule>` / `deactivate <capsule>` → run
      activation/deactivation in dry-run mode
  Additional commands can be added by extending the `elif` chain in
  the `issue_comment` handler.
* **Pull request checks** – On PR open/reopen/synchronize events, the
  gateway calls `agent.validate`, `sentinel.drift_gate` and
  `ops.drift_sweep`, then posts a summary as a PR comment.  This
  provides immediate feedback on the state of the anchor, ethics
  protocol, HALO graft, and symbolic drift across relays.

## Deployment

To run the gateway locally:

1. Install dependencies using the provided `requirements.txt`:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Set the required environment variables:

   ```bash
   export GH_WEBHOOK_SECRET="<github-webhook-secret>"
   export GH_TOKEN="<github-token-with-repo-scope>"
   export AURORA_MCP_URL="http://localhost:8090"
   export ORION_JWT="<jwt-with-anchor-ethics-halo-claims>"
   ```

   The GitHub token should have permission to create comments on
   issues and pull requests.  If you omit `GH_TOKEN`, the gateway
   prints the comment text to stdout instead of making API calls.

3. Start the server:

   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8080
   ```

4. In your GitHub repository settings, add a webhook with:

   - **Payload URL**: `https://your-host/webhooks/github`
   - **Content type**: `application/json`
   - **Secret**: the same value as `GH_WEBHOOK_SECRET`
   - **Events**: select `pull_request`, `issue_comment`, and `push`

5. Test by opening a pull request.  You should see an `ORION Check`
   comment appear with details about anchor, ethics, halo and drift
   across all configured relays.

## Docker

Build and run the gateway in a container:

```bash
docker build -t aurora-webhook-gateway .
docker run -p 8080:8080 \
  -e GH_WEBHOOK_SECRET=... \
  -e GH_TOKEN=... \
  -e AURORA_MCP_URL=... \
  -e ORION_JWT=... \
  aurora-webhook-gateway
```

## Extending the Gateway

To handle additional commands or events, modify the `github_webhook`
function in `main.py`.  For example, you can add support for
scheduled sweeps on `pull_request` labels or respond to `workflow_run`
events.  The gateway currently sends three MCP calls on PR events
(`agent.validate`, `sentinel.drift_gate`, `ops.drift_sweep`), but you
can adjust this list or replace the summary formatting as needed.