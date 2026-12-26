"""Read-only ORIONCORE entry audit. Local files only. No Git or network writes."""
import argparse
import json
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTROL = "AUo959/Aurora_ORIONCORE_Directory_Main"
DISCOVERY = ".aurora/control-plane.json"
MANIFEST = ".aurora/constellation.json"


def read(base, name):
    path = (base / name).resolve()
    if not path.is_relative_to(base):
        raise ValueError("path outside checkout")
    return path.read_text(encoding="utf-8")


def inputs(root):
    schema = json.loads(read(root, "catalog/ocp/control-plane.schema.json"))
    jsonschema.Draft202012Validator.check_schema(schema)
    route = schema["properties"]["control_plane"]["const"]
    policy = yaml.safe_load(read(root, "catalog/repo_authority_policy.yaml"))
    owner = policy["workspace_root_repo"]
    if (route["repository"] != CONTROL or owner["role"] != "control_plane"
            or owner["name"] != CONTROL.split("/")[1]
            or route["registry"] != policy["registration_model"]["registry_file"]):
        raise ValueError("control plane disagrees with policy")
    for key in ("entrypoint", "registry", "authority", "session_state", "protocol"):
        if not read(root, route[key]).strip():
            raise ValueError(f"empty route: {key}")
    rows = yaml.safe_load(read(root, route["registry"]))["repos"]
    registered = {}
    for row in rows:
        url = row["remote_url"].rstrip("/").removesuffix(".git")
        name = url.removeprefix("https://github.com/")
        if name == url or name.count("/") != 1 or name in registered:
            raise ValueError(f"invalid or duplicate registry entry: {url}")
        registered[name] = row
    if registered[CONTROL]["path"] != ".":
        raise ValueError("invalid root registration")
    templates = {name: read(root, "catalog/ocp/" + src).strip() for name, src in
                 (("README.md", "README.md"), ("AGENTS.md", "AGENTS.md.in"))}
    return registered, jsonschema.Draft202012Validator(schema), templates


def inspect(base, name, row, validator, templates):
    findings = []
    optional = ("CLAUDE.md", ".github/copilot-instructions.md")
    role = (row.get("constellation") or {}).get("topology_role")
    outside = role == "outside_constellation_topology"
    for file in [DISCOVERY, MANIFEST, *templates, *optional]:
        try:
            content = read(base, file)
            if file == DISCOVERY:
                doc = json.loads(content)
                if not validator.is_valid(doc):
                    findings.append("invalid:" + file)
                elif doc["repository"] != name:
                    findings.append("identity:" + file)
            elif file == MANIFEST:
                node = json.loads(content)["node"]
                if node["repo"] != name.split("/")[1]:
                    findings.append("identity:" + file)
                if role and role != "unknown" and node["role"] != role:
                    findings.append("topology:" + file)
            else:
                block = templates.get(file, templates["AGENTS.md"])
                if (not block or block not in content
                        or content.count("<!-- ORIONCORE:BEGIN") != 1
                        or content.count("<!-- ORIONCORE:END -->") != 1):
                    findings.append("drift:" + file)
        except FileNotFoundError:
            if file not in optional and not (file == MANIFEST and outside):
                findings.append("missing:" + file)
        except (OSError, UnicodeError):
            findings.append("unreadable:" + file)
        except (KeyError, TypeError, ValueError):
            findings.append("invalid:" + file)
    return findings


def audit(root, overrides):
    registered, validator, templates = inputs(root)
    if set(overrides) - registered.keys() or CONTROL in overrides:
        raise ValueError("only registered non-root overrides are allowed")
    results = []
    for name, row in sorted(registered.items()):
        path = row["path"]
        base = overrides.get(name)
        if base is None and path != "~remote~":
            base = (root / path).resolve()
            if not base.is_relative_to(root):
                raise ValueError("registry path outside workspace")
        result = {"repository": name, "status": "unverified", "findings": []}
        if base and base.is_dir():
            issues = inspect(base, name, row, validator, templates)
            result.update(status="gaps" if issues else "aligned", findings=issues)
        results.append(result)
    return {"scope": "local snapshots only", "repositories": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", action="append", default=[], metavar="OWNER/REPO=DIR")
    parser.add_argument("--strict", action="store_true", help="fail on gaps or unverified rows")
    args = parser.parse_args()
    overrides = {}
    try:
        for spec in args.checkout:
            name, path = spec.split("=", 1)
            if not path or name in overrides:
                raise ValueError("empty or duplicate checkout")
            overrides[name] = Path(path).resolve()
        report = audit(ROOT, overrides)
    except (OSError, KeyError, TypeError, ValueError, AttributeError,
            yaml.YAMLError, jsonschema.SchemaError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(args.strict and any(r["status"] != "aligned" for r in report["repositories"]))


if __name__ == "__main__":
    raise SystemExit(main())
