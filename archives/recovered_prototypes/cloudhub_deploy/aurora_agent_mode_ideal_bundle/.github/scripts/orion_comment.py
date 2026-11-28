
import os, json, sys, requests

MCP = os.environ.get("AURORA_MCP_URL")
TOK = os.environ.get("AURORA_MCP_TOKEN")
HEAD = {"Content-Type":"application/json"}
if TOK:
    HEAD["Authorization"] = f"Bearer {TOK}"

RELAYS = os.environ.get("AURORA_RELAYS","ARCHY_LIVE_RELAY_v1,OPPY_LIVE_RELAY_v1,STARLING_AU_LIVE_RELAY_v1,LIORA_LIVE_RELAY_v1,RIVERTHREAD_808_LIVE_RELAY_v1").split(",")

cmd = sys.argv[1] if len(sys.argv)>1 else "drift"
if cmd=="drift":
    results = []
    for cap in RELAYS:
        r = requests.post(f"{MCP}/call", headers=HEAD, json={"tool":"relay.drift_check","params":{"capsule":cap}})
        try:
            results.append(r.json())
        except Exception:
            results.append({"capsule":cap,"ok":False,"error":r.text})
    print(json.dumps({"drift_results":results}, indent=2))
else:
    print("unknown command", file=sys.stderr)
    sys.exit(1)
