"""Offline source audit. Run from the repository root with pinned git objects."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

FILE = Path("catalog/ORION__EVIDENCE__CONSTELLATION_ARCHAEOLOGY__v1.0__2026-12-12.json")


def read(repo, rev, path):
    return subprocess.check_output(["git", "-C", repo, "show", rev + ":" + path])


def roster(register):
    chain = json.loads(register)["gumas_node_chain"]
    rows = chain["node_summary"]
    if (chain["total_nodes"], chain["orion_position"]) != (9, 7) or [
        r["node"] for r in rows
    ] != list(range(1, 10)):
        raise ValueError("chain ordering or size")
    return [str(r["node"]) + ". **" + r["name"] + "**" +
            ("" if r["node"] in (6, 8) else " – " + r["function"]) for r in rows]


def audit(data):
    blocks = {}
    for key, spec in data.items():
        repo = os.environ.get(spec["env"], spec["default"])
        blob = read(repo, spec["revision"], spec["path"])
        if hashlib.sha256(blob).hexdigest() != spec["sha256"]:
            raise ValueError(key)
        lines = blob.decode().splitlines()
        blocks[key] = [line.rstrip() for start, end in spec["ranges"]
                       for line in lines[start - 1:end]]
        if key == "register":
            expected = roster(blob)
    if not expected == blocks["appendix"] == blocks["august"]:
        raise ValueError("roster mismatch")
    return expected


if __name__ == "__main__":
    print(*audit(json.loads(FILE.read_text())), sep="\n")
