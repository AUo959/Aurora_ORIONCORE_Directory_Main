# working_group_engine.py
"""
Aurora Working Group Engine (v1.0)
Status: Staged for Review — Not auto-executed on import
Anchor: EOS_SEED_ORION | Ethics: Picard_Delta_3
Role: Create, manage, and dissolve collaborative working groups of staff, agents, or GPT nodes for missions, innovation, or incidents.
"""

import json
import time
from ethics_layer import EthicsAgent

class WorkingGroupEngine:
    def __init__(self, storage_path="working_groups.json", ethics_protocol="Picard_Delta_3"):
        self.ethics = EthicsAgent(protocol=ethics_protocol)
        self.path = storage_path
        self.groups = []
        self.load()

    def load(self):
        try:
            with open(self.path, "r") as f:
                self.groups = json.load(f)
        except Exception:
            self.groups = []

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.groups, f, indent=2)

    def create_group(self, name, members, purpose, initiator, meta=None):
        group = {
            "id": f"{name.lower().replace(' ','_')}_{int(time.time())}",
            "name": name,
            "members": members,  # List of staff/agent IDs
            "purpose": purpose,
            "initiator": initiator,
            "created": time.time(),
            "meta": meta or {},
            "history": [],
            "status": "active"
        }
        self.groups.append(group)
        self.ethics.audit("create_working_group", group)
        self.save()
        return group

    def add_member(self, group_id, member_id, adder):
        for group in self.groups:
            if group["id"] == group_id and group["status"] == "active":
                group["members"].append(member_id)
                group["history"].append({"action": "add_member", "member": member_id, "by": adder, "timestamp": time.time()})
                self.ethics.audit("add_member", {"group": group_id, "member": member_id})
                self.save()
                return True
        return False

    def remove_member(self, group_id, member_id, remover):
        for group in self.groups:
            if group["id"] == group_id and group["status"] == "active":
                if member_id in group["members"]:
                    group["members"].remove(member_id)
                    group["history"].append({"action": "remove_member", "member": member_id, "by": remover, "timestamp": time.time()})
                    self.ethics.audit("remove_member", {"group": group_id, "member": member_id})
                    self.save()
                    return True
        return False

    def dissolve_group(self, group_id, dissolver, note=None):
        for group in self.groups:
            if group["id"] == group_id and group["status"] == "active":
                group["status"] = "dissolved"
                group["history"].append({"action": "dissolve", "by": dissolver, "timestamp": time.time(), "note": note or ""})
                self.ethics.audit("dissolve_group", {"group": group_id, "by": dissolver})
                self.save()
                return True
        return False

    def get_group(self, group_id):
        for group in self.groups:
            if group["id"] == group_id:
                return group
        return None

    def list_active_groups(self):
        return [g for g in self.groups if g["status"] == "active"]

    def __repr__(self):
        return f"<WorkingGroupEngine [{len(self.groups)} groups]>"

# Usage (staged example, not auto-run):
# wge = WorkingGroupEngine()
# wge.create_group("Research Team Alpha", ["thorne", "shepard", "aurora"], "Galactic Union theory refinement", "thorne")
# wge.add_member(group_id, "oppy", "aurora")
# wge.remove_member(group_id, "shepard", "thorne")
# wge.dissolve_group(group_id, "thorne", "Mission completed.")