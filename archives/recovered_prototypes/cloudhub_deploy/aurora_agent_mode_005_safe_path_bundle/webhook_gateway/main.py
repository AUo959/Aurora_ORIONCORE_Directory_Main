"""
Webhook Gateway for Aurora Cloudbank
===================================

This FastAPI application acts as a bridge between GitHub webhook events
and the Aurora MCP façade.  It verifies incoming webhook signatures,
deduplicates events by delivery ID, and then calls the MCP façade
tools such as `agent.validate`, `sentinel.drift_gate` and
`ops.drift_sweep` in response to pull request or push events.  It also
listens to issue comments and allows operators to trigger actions via
commands in the form `ORION: <command>`.

Environment variables:

* **GH_WEBHOOK_SECRET** – shared secret used to validate GitHub
  webhook payload signatures.  Required.
* **GH_TOKEN** – GitHub token (personal access token or GitHub App
  installation token) with permission to comment on pull requests.
  Optional: if unset, the gateway logs the result to stdout rather
  than writing comments.
* **AURORA_MCP_URL** – Base URL of the MCP HTTP façade.  Required.
* **ORION_JWT** – JWT used for authenticating calls to the MCP façade.
  Required.

The gateway responds to the following GitHub events:

* **pull_request** – on `opened`, `reopened`, or `synchronize` it
  triggers a validation and drift sweep and posts a summary as a
  comment.  On `closed` it does nothing.
* **issue_comment** – when a comment body starts with `ORION:` it
  parses the command and dispatches the appropriate tool call.  For
  example, `ORION: validate` will run `agent.validate` and post the
  result; `ORION: drift ARCHY_LIVE_RELAY_v1` will call
  `relay.drift_check` for that capsule.  Unknown commands are
  ignored.
* **push** – triggers a repository-wide drift sweep and logs the
  results.  Optionally, it can be extended to open issues or PR
  comments.

The gateway ensures each delivery ID is processed only once by
maintaining an in-memory set.  For production use you should
externalise this deduplication into Redis or another durable store.
"""

import hashlib
import hmac
import json
import os
import re
from typing import Any, Dict, List, Optional

import httpx
from fastapi import FastAPI, Header, HTTPException, Request, status
from fastapi.responses import JSONResponse


app = FastAPI(title="Aurora Webhook Gateway")

# In-memory deduplication for delivery IDs.  In production this should
# be replaced with a persistent store to avoid losing state on restart.
_processed_deliveries: set[str] = set()


def verify_signature(secret: str, body: bytes, signature: str) -> bool:
    """Verify the HMAC SHA-256 signature of a GitHub webhook body."""
    mac = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    expected = f"sha256={mac}"
    # Use constant‑time comparison to avoid timing attacks.
    return hmac.compare_digest(expected, signature)


async def call_mcp(tool: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Call a tool on the Aurora MCP façade and return the JSON response."""
    mcp_url = os.getenv("AURORA_MCP_URL")
    jwt_token = os.getenv("ORION_JWT")
    if not mcp_url or not jwt_token:
        raise RuntimeError("AURORA_MCP_URL and ORION_JWT must be set")
    payload = {"tool": tool, "params": params or {}}
    headers = {
        "Authorization": f"Bearer {jwt_token}",
        "Content-Type": "application/json",
    }
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{mcp_url}/call",
            json=payload,
            headers=headers,
            timeout=30.0,
        )
        resp.raise_for_status()
        return resp.json()


async def post_pr_comment(owner: str, repo: str, pr_number: int, body: str) -> None:
    """Post a comment to a pull request using the GH_TOKEN."""
    token = os.getenv("GH_TOKEN")
    if not token:
        # If no token is provided, log to stdout and return.
        print(f"Would post comment on PR #{pr_number}: {body}")
        return
    url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "aurora-webhook-gateway/1.0",
    }
    async with httpx.AsyncClient() as client:
        resp = await client.post(url, json={"body": body}, headers=headers)
        if resp.status_code >= 400:
            print(f"Failed to post PR comment: {resp.status_code} {resp.text}")


def format_summary(validate: Dict[str, Any], sentinel: Dict[str, Any], sweep: List[Dict[str, Any]]) -> str:
    """Format the results of validation and drift sweeps into a human‑readable summary."""
    status_lines = []
    anchor_ok = validate.get("anchor") == os.getenv("AURORA_ANCHOR", "EOS_SEED_ORION")
    ethics_ok = validate.get("ethics") == os.getenv("AURORA_ETHICS", "Picard_Delta_3")
    halo_ok = validate.get("halo") == os.getenv("AURORA_HALO", "HALO_CONTINUITY_GRAFT_005")
    status_lines.append(f"**Agent Validate:** anchor {'✅' if anchor_ok else '❌'}, ethics {'✅' if ethics_ok else '❌'}, halo {'✅' if halo_ok else '❌'}")
    if not sentinel.get("ok", False):
        violations = ", ".join(sentinel.get("violations", []))
        status_lines.append(f"**Sentinel Drift Gate:** ❌ Violations: {violations}")
    else:
        status_lines.append("**Sentinel Drift Gate:** ✅ No violations")
    status_lines.append("**Drift Sweep:**")
    for item in sweep:
        capsule = item.get("capsule")
        drift = item.get("drift_delta")
        ok = item.get("ok")
        status_lines.append(f"- {capsule}: {drift} {'✅' if ok else '❌'}")
    return "\n".join(status_lines)


@app.post("/webhooks/github")
async def github_webhook(
    request: Request,
    x_github_event: str = Header(...),
    x_hub_signature_256: str = Header(""),
    x_github_delivery: str = Header(""),
):
    """Entry point for GitHub webhook events."""
    secret = os.getenv("GH_WEBHOOK_SECRET")
    if not secret:
        raise HTTPException(status_code=500, detail="GH_WEBHOOK_SECRET not configured")
    body = await request.body()

    # Deduplication
    delivery_id = x_github_delivery or ""
    if delivery_id:
        if delivery_id in _processed_deliveries:
            # Already processed
            return JSONResponse(status_code=202, content={"detail": "Duplicate delivery ignored"})
        _processed_deliveries.add(delivery_id)

    # Signature verification
    if not verify_signature(secret, body, x_hub_signature_256):
        raise HTTPException(status_code=401, detail="Invalid signature")
    payload = json.loads(body.decode("utf-8"))

    # Process events
    if x_github_event == "pull_request":
        action = payload.get("action")
        if action in {"opened", "reopened", "synchronize"}:
            pr = payload.get("pull_request", {})
            repo = payload.get("repository", {})
            owner = repo.get("owner", {}).get("login")
            name = repo.get("name")
            number = pr.get("number")
            # Run tools in parallel
            validate, sentinel, sweep = await call_mcp("agent.validate"), await call_mcp("sentinel.drift_gate"), await call_mcp("ops.drift_sweep")
            summary = format_summary(validate, sentinel, sweep)
            await post_pr_comment(owner, name, number, summary)
    elif x_github_event == "issue_comment":
        action = payload.get("action")
        if action == "created":
            comment = payload.get("comment", {})
            body = comment.get("body", "")
            match = re.match(r"^ORION:\s*(\S+)(.*)$", body.strip(), re.IGNORECASE)
            if match:
                command = match.group(1).lower()
                args = match.group(2).strip().split()
                repo = payload.get("repository", {})
                owner = repo.get("owner", {}).get("login")
                name = repo.get("name")
                issue = payload.get("issue", {})
                number = issue.get("number")
                response = None
                if command == "validate":
                    response = await call_mcp("agent.validate")
                elif command == "drift" and args:
                    capsule = args[0]
                    response = await call_mcp("relay.drift_check", {"capsule": capsule})
                elif command == "activate" and args:
                    capsule = args[0]
                    response = await call_mcp("relay.activate", {"capsule": capsule, "dry_run": True})
                elif command == "deactivate" and args:
                    capsule = args[0]
                    response = await call_mcp("relay.deactivate", {"capsule": capsule, "dry_run": True})
                # Add more commands here as required
                if response is not None:
                    await post_pr_comment(owner, name, number, f"**ORION:** {json.dumps(response, indent=2)}")
    elif x_github_event == "push":
        # On push events we run a drift sweep and log the results.  This could
        # also open an issue or PR comment if drift is detected.
        sweep = await call_mcp("ops.drift_sweep")
        print(f"Drift sweep on push: {sweep}")

    return JSONResponse(status_code=202, content={"detail": "Processed"})