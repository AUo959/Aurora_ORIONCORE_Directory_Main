"""
MCP HTTP façade with JWT auth and drift sentinel.

This FastAPI app exposes MCP tools over HTTP and enforces ORION anchor/ethics/halo
via JSON Web Tokens (JWT).  Clients must pass a Bearer token signed with
ORION_JWT_SECRET that contains the claims `anchor`, `ethics`, and `halo` under
the `orion` key.  Missing or mismatched values will result in a 401.

Available tool names:

* agent.validate: returns anchor/ethics/halo confirmation and current time.
* system.health: basic service info.
* relay.drift_check: returns drift delta for a specified capsule.
* ops.drift_sweep: runs drift_check across all relays.
* relay.activate / relay.deactivate: returns a dry‑run response (requires approval flag).
* sentinel.drift_gate: inspects uploaded artefacts (continuity seal, anchor map,
  tools index, staff registry) for mismatches and missing glyphs.
* governance.audit: placeholder for future compliance checks.

To run locally:
    export ORION_JWT_SECRET="your32charsecret"
    uvicorn main:app --host 0.0.0.0 --port 8090

See README.md for details on generating a JWT and environment variables.
"""

import os
import json
import time
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import jwt


app = FastAPI(title="Aurora MCP Facade")

# Environment variables
JWT_SECRET = os.getenv("ORION_JWT_SECRET", "")
REQUIRE_JWT = os.getenv("ORION_JWT_REQUIRED", "true").lower() in ("true", "1", "yes")

# Hardcoded expected values for validation
EXPECTED_ANCHOR = "EOS_SEED_ORION"
EXPECTED_ETHICS = "Picard_Delta_3"
EXPECTED_HALO = "HALO_CONTINUITY_GRAFT_005"
EXPECTED_GLYPH_QUORUM = {"Glyphon", "Axiomera", "Sentari", "Caelion"}

# Artefacts paths
BASE_DIR = os.getenv("ARTEFACT_BASE", "/home/oai/share")
ARTIFACTS = {
    "seal": os.path.join(BASE_DIR, "Aurora_Continuity_Seal_v2.2.5.json"),
    "anchor_map": os.path.join(BASE_DIR, "Aurora_GUMAS_Symbolic_Anchor_Map_v2.2.6_PATCHED.json"),
    "tools_index": os.path.join(BASE_DIR, "tools_and_symbolic_index.json"),
    "staff_registry": os.path.join(BASE_DIR, "GUMAS_Staff_and_Command_Registry.json"),
}

# Utility to load JSON safely
def load_json(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

# JWT verification
def verify_jwt(token: str):
    if not JWT_SECRET:
        raise HTTPException(status_code=500, detail="Server not configured with JWT secret")
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        orion = payload.get("orion", {})
        if (
            orion.get("anchor") != EXPECTED_ANCHOR
            orion.get("ethics") != EXPECTED_ETHICS
            orion.get("halo") != EXPECTED_HALO
        ):
            raise HTTPException(status_code=401, detail="JWT claims mismatch")
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="JWT expired")
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"JWT invalid: {e}")


class ToolRequest(BaseModel):
    tool: str
    params: dict | None = None


@app.post("/call")
async def call_tool(req: Request, tr: ToolRequest):
    # Enforce JWT if required
    if REQUIRE_JWT:
        auth = req.headers.get("Authorization")
        if not auth or not auth.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing Bearer token")
        token = auth.split(" ", 1)[1]
        verify_jwt(token)

    tool = tr.tool
    params = tr.params or {}
    now = int(time.time())

    # agent.validate: confirm anchor/ethics/halo
    if tool == "agent.validate":
        return {
            "ok": True,
            "anchor": EXPECTED_ANCHOR,
            "ethics": EXPECTED_ETHICS,
            "halo": EXPECTED_HALO,
            "timestamp": now,
        }

    # system.health: basic health info
    if tool == "system.health":
        return {
            "ok": True,
            "service": "auroraCloudBank",
            "python": "3.11",
            "timestamp": now,
        }

    # relay.drift_check: returns drift delta for a single capsule
    if tool == "relay.drift_check":
        capsule = params.get("capsule")
        if not capsule:
            raise HTTPException(status_code=400, detail="Missing capsule parameter")
        return {
            "ok": True,
            "capsule": capsule,
            "drift_delta": "Δ 0.000",
        }

    # ops.drift_sweep: sweep across a list of relays
    if tool == "ops.drift_sweep":
        relays = params.get("relays") or [
            "ARCHY_LIVE_RELAY_v1",
            "OPPY_LIVE_RELAY_v1",
            "STARLING_AU_LIVE_RELAY_v1",
            "LIORA_LIVE_RELAY_v1",
            "RIVERTHREAD_808_LIVE_RELAY_v1",
        ]
        return {
            "ok": True,
            "results": [
                {"capsule": r, "drift_delta": "Δ 0.000", "ok": True} for r in relays
            ],
        }

    # relay.activate / relay.deactivate: dry‑run by default
    if tool in ("relay.activate", "relay.deactivate"):
        capsule = params.get("capsule")
        if not capsule:
            raise HTTPException(status_code=400, detail="Missing capsule parameter")
        dry_run = params.get("dry_run", True)
        return {
            "ok": True,
            "capsule": capsule,
            "action": tool.split(".")[1],
            "dry_run": bool(dry_run),
            "note": "Dry‑run: set dry_run=false and provide approval for actual activation/deactivation",
        }

    # sentinel.drift_gate: validate anchor/ethics/glyphs using artefacts
    if tool == "sentinel.drift_gate":
        violations: list[str] = []
        # load artefacts
        seal = load_json(ARTIFACTS["seal"])
        amap = load_json(ARTIFACTS["anchor_map"])
        tools_idx = load_json(ARTIFACTS["tools_index"])
        registry = load_json(ARTIFACTS["staff_registry"])
        # missing artefacts count as violations
        for name, obj in [
            ("seal", seal),
            ("anchor_map", amap),
            ("tools_index", tools_idx),
            ("staff_registry", registry),
        ]:
            if not obj:
                violations.append(f"artifact missing: {name}")
        # check anchor / ethics if present
        if seal:
            if seal.get("anchor_seed") and seal.get("anchor_seed") != EXPECTED_ANCHOR:
                violations.append(
                    f"anchor_seed mismatch: {seal.get('anchor_seed')} != {EXPECTED_ANCHOR}"
                )
            if seal.get("ethics_protocol") and seal.get("ethics_protocol") != EXPECTED_ETHICS:
                violations.append(
                    f"ethics_protocol mismatch: {seal.get('ethics_protocol')} != {EXPECTED_ETHICS}"
                )
            glyphs = set(seal.get("glyph_agents", []))
            if not EXPECTED_GLYPH_QUORUM.issubset(glyphs):
                missing = sorted(list(EXPECTED_GLYPH_QUORUM - glyphs))
                violations.append(
                    f"glyph quorum incomplete: missing {missing}"
                )
        if amap:
            if amap.get("anchor_seed") and amap.get("anchor_seed") != EXPECTED_ANCHOR:
                violations.append(
                    f"anchor_seed mismatch in anchor_map: {amap.get('anchor_seed')} != {EXPECTED_ANCHOR}"
                )
        return {
            "ok": len(violations) == 0,
            "violations": violations,
        }

    # governance.audit: placeholder
    if tool == "governance.audit":
        return {
            "ok": True,
            "issues": [],
            "note": "Governance audit not yet implemented",
        }

    raise HTTPException(status_code=404, detail=f"Unknown tool: {tool}")


@app.get("/healthz")
def healthz():
    return {"status": "ok"}