
# MCP HTTP Facade

Exposes the same tool names your Copilot MCP server offers, but over HTTP.

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export AURORA_API_KEY=...  # required
uvicorn main:app --host 0.0.0.0 --port 8090
```
Endpoints:
- `GET /healthz`
- `POST /call` with JSON `{"tool":"agent.validate","params":{...}}`
