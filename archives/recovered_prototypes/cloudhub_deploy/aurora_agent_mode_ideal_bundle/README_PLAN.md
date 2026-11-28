
# Agent Mode – Ideal Implementation Plan

Components:
1. MCP stdio server (inside Copilot): see /mnt/data/scripts/aurora_mcp_server.py
2. MCP HTTP facade (this folder) for webhooks/CI
3. Webhook gateway (previously created in /mnt/data/webhook_gateway)
4. GitHub Action (this bundle)

Flow:
- Copilot uses stdio MCP.
- Webhooks & Actions call the HTTP facade to run the same tools.
- All paths enforce anchor/ethics/halo via env and start flags.

Secrets to set:
- Copilot: COPILOT_MCP_AURORA_API_KEY
- Actions: AURORA_MCP_URL, AURORA_MCP_TOKEN (if you put auth in front of the facade)
- Webhook gateway: GH_WEBHOOK_SECRET, GH_TOKEN, AURORA_MCP_URL
