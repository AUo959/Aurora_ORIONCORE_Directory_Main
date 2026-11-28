
import json, pathlib
from dataclasses import dataclass, field
from typing import Dict, Any, Optional

@dataclass
class ContinuitySeal:
    seal_id: str
    issued_at: str
    authorized_by: str
    issued_for: str
    thread: str
    symbols: Dict[str, str]
    anchored_manifest: str
    signature_phrase: str
    layer_state: str

@dataclass
class ThreadCore:
    version: str = "v3.6_macrodrift_py"
    role: str = "Symbolic Constellation Loom + Reflection Module (Python)"
    drift_delta: float = 0.0
    anchors: Dict[str, Any] = field(default_factory=dict)
    continuity: Optional[ContinuitySeal] = None

    def load_continuity(self, path: str):
        d = json.loads(pathlib.Path(path).read_text())
        self.continuity = ContinuitySeal(**d); return self

    def load_anchor_map(self, path: str, limit: int | None = None):
        data = json.loads(pathlib.Path(path).read_text())
        items = data.get("anchors", data) if isinstance(data, dict) else data
        if limit: items = items[:limit]
        self.anchors = {str(i): a for i, a in enumerate(items)}; return self

def load_default_core() -> ThreadCore:
    c = ThreadCore()
    try: c.load_continuity("/mnt/data/Aurora_Continuity_Seal_v2.2.5.json")
    except Exception: pass
    try: c.load_anchor_map("/mnt/data/Aurora_GUMAS_Symbolic_Anchor_Map_v2.2.6_PATCHED.json", 128)
    except Exception: pass
    return c
