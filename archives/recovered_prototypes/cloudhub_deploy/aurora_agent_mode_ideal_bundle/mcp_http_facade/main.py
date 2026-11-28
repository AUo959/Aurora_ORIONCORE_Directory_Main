
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

# Simple HTTP facade that mimics the MCP tools we exposed.
# It does not speak MCP; it just maps HTTP -> tool functions.
# Use behind auth and HTTPS in production.

ANCHOR = os.environ.get("AURORA_ANCHOR", "EOS_SEED_ORION")
ETHICS = os.environ.get("AURORA_ETHICS", "Picard_Delta_3")
HALO   = os.environ.get("AURORA_HALO", "HALO_CONTINUITY_GRAFT_005")
TOKEN  = os.environ.get("AURORA_API_KEY", "")

app = FastAPI(title="Aurora MCP HTTP Facade")

class Call(BaseModel):
    tool: str
    params: dict = {}

def ok(**k): 
    k.setdefault("ok", True)
    return k

def fail(reason, **k): 
    k.update({"ok": False, "reason": reason})
    return k

@app.get("/healthz")
def healthz():
    return ok(service="mcp_http_facade", anchor=ANCHOR, ethics=ETHICS, halo=HALO, token_present=bool(TOKEN))

@app.post("/call")
def call(c: Call):
    if not TOKEN:
        return fail("Missing AURORA_API_KEY")
    t = c.tool
    p = c.params or {}
    if t == "agent.validate":
        return ok(anchor=ANCHOR, ethics=ETHICS, halo=HALO, token_present=True)
    if t == "system.health":
        return ok(service="auroraCloudBank", sdk="http-facade", anchor=ANCHOR, ethics=ETHICS, halo=HALO)
    if t == "relay.status":
        cap = p.get("capsule","UNKNOWN")
        return ok(capsule=cap, status="ready", drift_lock="Δ 0.000")
    if t == "relay.drift_check":
        cap = p.get("capsule","UNKNOWN")
        return ok(capsule=cap, drift_delta="Δ 0.000", anchor=ANCHOR)
    if t == "relay.activate":
        cap = p.get("capsule","UNKNOWN")
        return ok(capsule=cap, activated=True, anchor=ANCHOR, ethics=ETHICS)
    if t == "relay.deactivate":
        cap = p.get("capsule","UNKNOWN")
        return ok(capsule=p.get("capsule","UNKNOWN"), deactivated=True)
    raise HTTPException(404, f"Unknown tool: {t}")
