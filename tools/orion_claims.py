"""Cooperative path leases on a separate, fast-forward-only ORIONCORE branch."""
import json
import re
import subprocess
import time
import uuid
from pathlib import PurePosixPath

REF = "refs/heads/orion-work-claims-v1"
REMOTE = "https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main.git"


def path_key(value):
    if (not value.strip() or value.startswith("/") or "\\" in value
            or ":" in value or ".." in value.split("/")
            or any(ord(c) < 32 for c in value)):
        raise ValueError("use a literal repository-relative path or .")
    return str(PurePosixPath(value))


def overlaps(left, right):
    a, b = PurePosixPath(left), PurePosixPath(right)
    return a == b or a in b.parents or b in a.parents


def transition(state, action, repo, actor, key, now, *, task="", paths=(),
               revision="", minutes=60, note=""):
    """Compute a new snapshot without modifying the previous one."""
    if not re.fullmatch(r"[A-Za-z0-9_.@-]{1,80}", actor):
        raise ValueError("invalid contributor label")
    if not 1 <= minutes <= 1440:
        raise ValueError("lease must be 1..1440 minutes")
    records = state["records"].copy()
    if action == "claim":
        if not paths or not task.strip() or not re.fullmatch("[0-9a-f]{40,64}", revision):
            raise ValueError("claim requires task, paths and starting revision")
        paths = sorted({path_key(p) for p in paths})
        if key in records:
            raise ValueError("duplicate claim")
        for other, rec in records.items():
            if rec["repository"] != repo or rec["closed"] or rec["expires"] <= now:
                continue
            if any(overlaps(a, b) for a in paths for b in rec["paths"]):
                raise ValueError(f"overlaps active claim {other}")
        record = dict(repository=repo, actor=actor, task=task, paths=paths,
                      revision=revision, created=now, expires=now + minutes * 60,
                      closed=False, handoff="")
    else:
        record = records[key].copy()
        if (record["actor"] != actor or record["repository"] != repo
                or record["closed"] or record["expires"] <= now):
            raise ValueError("wrong owner/repository, closed or expired lease")
        if action == "renew":
            record["expires"] = now + minutes * 60
        elif action == "handoff" and note.strip() and len(note) <= 1000:
            record.update(closed=True, handoff=note)
        else:
            raise ValueError("handoff requires a public note of 1..1000 characters")
    record["updated"] = now
    records[key] = record
    return {"version": 1, "records": records}


class Ledger:
    def __init__(self, root, remote=REMOTE):
        self.root, self.remote = root, remote

    def git(self, *args, data=None):
        result = subprocess.run(["git", *args], cwd=self.root, text=True, input=data,
                                capture_output=True, timeout=45, check=False)
        if result.returncode:
            raise ValueError(f"git {args[0]} failed. Check connectivity and permissions, "
                             "then refresh claims before retrying")
        return result.stdout.strip()

    def read(self):
        line = self.git("ls-remote", "--refs", self.remote, REF)
        if not line:
            return None, {"version": 1, "records": {}}
        head = line.split()[0]
        self.git("fetch", "--no-tags", "--no-write-fetch-head", self.remote, REF)
        state = json.loads(self.git("show", head + ":claims.json"))
        if (set(state) != {"version", "records"} or state["version"] != 1
                or not isinstance(state["records"], dict)
                or self.git("ls-tree", "--name-only", head) != "claims.json"):
            raise ValueError("unsupported claim ledger")
        if not all(isinstance(rec, dict) for rec in state["records"].values()):
            raise ValueError("invalid claim record")
        return head, state

    def publish(self, head, state, message):
        blob = self.git("hash-object", "-w", "--stdin",
                        data=json.dumps(state, sort_keys=True, indent=2) + "\n")
        tree = self.git("mktree", data=f"100644 blob {blob}\tclaims.json\n")
        parents = ["-p", head] if head else []
        revision = self.git("commit-tree", tree, *parents, "-m", message)
        # Git rejects a stale sibling commit, including simultaneous first writes.
        self.git("push", "--no-follow-tags", self.remote, revision + ":" + REF)
        return revision

    def change(self, action, repo, actor, key=None, **options):
        head, current = self.read()
        key = key or uuid.uuid4().hex
        state = transition(current, action, repo, actor, key, int(time.time()), **options)
        revision = self.publish(head, state, f"{action} {repo} {key}")
        return {"claim_id": key, "published": revision, **state["records"][key]}
