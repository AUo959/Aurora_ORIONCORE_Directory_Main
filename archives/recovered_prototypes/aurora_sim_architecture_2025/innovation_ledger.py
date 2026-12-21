# innovation_ledger.py
"""
Aurora Innovation Ledger (v1.0)
Status: Staged for Review — Not auto-executed on import
Anchor: EOS_SEED_ORION | Ethics: Picard_Delta_3
Role: Persistent, auditable log for all innovation proposals, working group activity, and emergent module ideas.
"""

import json
import time
from ethics_layer import EthicsAgent

class InnovationLedger:
    def __init__(self, storage_path="innovation_ledger.json", ethics_protocol="Picard_Delta_3"):
        self.ethics = EthicsAgent(protocol=ethics_protocol)
        self.path = storage_path
        self.log = []
        self.load()

    def load(self):
        try:
            with open(self.path, "r") as f:
                self.log = json.load(f)
        except Exception:
            self.log = []

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.log, f, indent=2)

    def propose(self, title, description, proposer, capsule_type, team=None, meta=None):
        entry = {
            "timestamp": time.time(),
            "anchor_seed": "EOS_SEED_ORION",
            "ethics_protocol": self.ethics.protocol,
            "status": "proposed",
            "title": title,
            "description": description,
            "proposer": proposer,
            "capsule_type": capsule_type,
            "team": team or [],
            "meta": meta or {},
            "approval_log": [],
            "merge_log": []
        }
        self.log.append(entry)
        self.ethics.audit("propose_innovation", entry)
        self.save()
        return entry

    def approve(self, entry_idx, approver, note=None):
        if entry_idx < 0 or entry_idx >= len(self.log):
            raise IndexError("Invalid ledger index")
        entry = self.log[entry_idx]
        approval = {
            "timestamp": time.time(),
            "approver": approver,
            "note": note or "",
        }
        entry.setdefault("approval_log", []).append(approval)
        entry["status"] = "approved"
        self.ethics.audit("approve_innovation", approval)
        self.save()

    def merge(self, entry_idx, committer, final_capsule_hash, note=None):
        if entry_idx < 0 or entry_idx >= len(self.log):
            raise IndexError("Invalid ledger index")
        entry = self.log[entry_idx]
        merge = {
            "timestamp": time.time(),
            "committer": committer,
            "final_capsule_hash": final_capsule_hash,
            "note": note or "",
        }
        entry.setdefault("merge_log", []).append(merge)
        entry["status"] = "merged"
        self.ethics.audit("merge_innovation", merge)
        self.save()

    def get_by_status(self, status):
        return [e for e in self.log if e.get("status") == status]

    def all_entries(self):
        return self.log

    def __repr__(self):
        return f"<InnovationLedger [{len(self.log)} entries]>"

# Usage (staged example, not auto-run):
# ledger = InnovationLedger()
# ledger.propose("New Drift Heuristic", "A smarter drift filter for PATCHWEAVER.", "jane.smith", "module", team=["aurora", "glyphon"])
# ledger.approve(0, "alex.thorne", "Great idea! Ready for merge.")
# ledger.merge(0, "cmd.thorne", "HASH1234abcd", note="Merged to master capsule.")