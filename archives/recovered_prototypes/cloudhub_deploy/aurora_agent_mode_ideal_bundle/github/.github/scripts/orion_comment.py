
import os, sys, json, httpx, re
from pathlib import Path

GITHUB_REPOSITORY = os.environ.get("GITHUB_REPOSITORY","")
GITHUB_EVENT_PATH = os.environ.get("GITHUB_EVENT_PATH")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN","")
AURORA_MCP_URL = os.environ.get("AURORA_MCP_URL","")

def gh_api(path, method="GET", json_body=None):
    import requests
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    url = f"https://api.github.com{path}"
    r = requests.request(method, url, headers=headers, json=json_body, timeout=30)
    r.raise_for_status()
    return r.json()

def post_comment(owner, repo, number, body):
    gh_api(f"/repos/{owner}/{repo}/issues/{number}/comments", "POST", {"body": body})

def call_mcp(tool, params=None):
    if not AURORA_MCP_URL:
        return {"ok": False, "reason": "AURORA_MCP_URL not set"}
    import requests
    r = requests.post(AURORA_MCP_URL.rstrip('/') + "/call", json={"tool": tool, "params": params or {}}, timeout=20)
    try:
        return r.json()
    except Exception:
        return {"ok": False, "status": r.status_code, "text": r.text[:200]}

def mcp_validate():
    r1 = call_mcp("agent.validate")
    r2 = call_mcp("system.health")
    drift = []
    for c in ["ARCHY_LIVE_RELAY_v1","OPPY_LIVE_RELAY_v1","STARLING_AU_LIVE_RELAY_v1","LIORA_LIVE_RELAY_v1","RIVERTHREAD_808_LIVE_RELAY_v1"]:
        drift.append(call_mcp("relay.drift_check", {"capsule": c}))
    Path("orion_result.json").write_text(json.dumps({"validate":r1,"health":r2,"drift":drift}, indent=2))

def post_summary():
    data = json.loads(Path("orion_result.json").read_text()) if Path("orion_result.json").exists() else {}
    val_ok = data.get("validate",{}).get("ok")
    hea_ok = data.get("health",{}).get("ok")
    drift = data.get("drift",[])
    drift_txt = ", ".join([f"{d.get('capsule','?')}: {d.get('drift_delta','?')}" for d in drift]) if drift else "n/a"
    owner, repo = GITHUB_REPOSITORY.split("/")
    ev = json.loads(Path(GITHUB_EVENT_PATH).read_text())
    number = (ev.get("pull_request") or ev.get("issue",{})).get("number") or ev.get("number")
    if not number:
        return
    body = f"**ORION Validation**\n- agent.validate: `{val_ok}`\n- system.health: `{hea_ok}`\n- drift: {drift_txt}"
    post_comment(owner, repo, int(number), body)

def dispatch_comment():
    owner, repo = GITHUB_REPOSITORY.split("/")
    ev = json.loads(Path(GITHUB_EVENT_PATH).read_text())
    number = ev["issue"]["number"]
    comment = ev["comment"]["body"].strip()
    m = re.match(r"(?i)^ORION:\s*(validate|drift|activate|deactivate)(?:\s+(\S+))?", comment)
    if not m:
        return
    cmd, arg = m.groups()
    if cmd.lower()=="validate":
        r = call_mcp("agent.validate")
        body = f"`agent.validate` => `{r}`"
    elif cmd.lower()=="drift":
        cap = arg or "ARCHY_LIVE_RELAY_v1"
        r = call_mcp("relay.drift_check", {"capsule": cap})
        body = f"`relay.drift_check {cap}` => `{r}`"
    elif cmd.lower()=="activate":
        cap = arg or "ARCHY_LIVE_RELAY_v1"
        r = call_mcp("relay.activate", {"capsule": cap})
        body = f"`relay.activate {cap}` => `{r}`"
    else:
        cap = arg or "ARCHY_LIVE_RELAY_v1"
        r = call_mcp("relay.deactivate", {"capsule": cap})
        body = f"`relay.deactivate {cap}` => `{r}`"
    post_comment(owner, repo, int(number), body)

if __name__=="__main__":
    mode = sys.argv[1] if len(sys.argv)>1 else ""
    if mode=="mcp-validate":
        mcp_validate()
    elif mode=="post-summary":
        post_summary()
    elif mode=="dispatch":
        dispatch_comment()
