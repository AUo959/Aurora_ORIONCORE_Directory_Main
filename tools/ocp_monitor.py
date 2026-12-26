"""Observe published entry files at pinned revisions. Never execute remote code."""
import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

if __package__:
    from . import ocp
else:
    import ocp


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def api(path):
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    request = urllib.request.Request("https://api.github.com/repos/" + path,
                                     headers=headers)
    with urllib.request.build_opener(NoRedirect).open(request, timeout=15) as stream:
        return json.load(stream)


def head(name, branch):
    sha = api(f"{name}/commits/{urllib.parse.quote(branch, safe='')}")["sha"]
    if not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("invalid revision")
    return sha


def content(name, sha, path):
    try:
        data = api(f"{name}/contents/{path}?ref={sha}")
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise
    if data["type"] != "file" or data["encoding"] != "base64":
        raise ValueError("unexpected file response")
    return base64.b64decode(data["content"].replace("\n", ""), validate=True)


def observe(name, row, validator, templates, resolve=head, fetch=content):
    result = {"repository": name, "status": "unverified", "findings": []}
    try:
        if not re.fullmatch(r"AUo959/[A-Za-z0-9_.-]+", name):
            raise ValueError("outside registered owner")
        revision = resolve(name, row["branch"])
        result["revision"] = revision
        pin = row.get("head_sha", "")
        result["pin"] = ("self" if name == ocp.CONTROL else
                         "unrecorded" if not re.fullmatch("[a-f0-9]{40}", str(pin)) else
                         "current" if revision == pin else "different")
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            paths = [ocp.DISCOVERY, ocp.MANIFEST, *templates, "CLAUDE.md",
                     ".github/copilot-instructions.md"]
            for path in paths:
                raw = fetch(name, revision, path)
                if raw is not None:
                    (base / path).parent.mkdir(parents=True, exist_ok=True)
                    (base / path).write_bytes(raw)
            issues = ocp.inspect(base, name, row, validator, templates)
        if resolve(name, row["branch"]) != revision:
            result["reason"] = "head moved during observation"
        else:
            result.update(status="gaps" if issues else "aligned", findings=issues)
    except (OSError, KeyError, TypeError, ValueError) as exc:
        result["reason"] = type(exc).__name__
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--enforce", action="store_true", help="fail on gaps or uncertainty")
    args = parser.parse_args()
    rows, validator, templates = ocp.inputs(ocp.ROOT)
    results = [observe(name, row, validator, templates) for name, row in sorted(rows.items())]
    now = dt.datetime.now(dt.timezone.utc)
    print(json.dumps({"observed_at": now.isoformat(),
                      "review_by": (now + dt.timedelta(hours=36)).isoformat(),
                      "repositories": results}, indent=2))
    for item in results:
        if item["status"] != "aligned" or item.get("pin") in ("different", "unrecorded"):
            print("::warning::" + item["repository"] + " entry=" + item["status"]
                  + " pin=" + item.get("pin", "unknown"), file=sys.stderr)
    return int(args.enforce and any(r["status"] != "aligned" for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
