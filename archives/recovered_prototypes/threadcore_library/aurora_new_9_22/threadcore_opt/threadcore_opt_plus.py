
import json, re
from dataclasses import dataclass, field
from typing import Dict, Any, Set, List

EMOJI_MAP = {
    "memory": ["🧠", "🔮"],
    "ethics": ["⚖️", "🛡️"],
    "relay": ["🔄", "🌐"],
    "planning": ["🗂️", "📝"],
    "data": ["📊", "💾"],
    "drift": ["🌊", "🌀"],
    "simulation": ["🪐", "🛰️"],
    "node": ["🧭", "🔗"],
    "ai": ["🤖", "🧬"],
    "archive": ["📦", "🗃️"],
    "security": ["🔐", "🔒"],
    "sovereignty": ["🔐", "🧬"],
    "identity": ["🧬", "🧑‍💻"],
    "default": ["🌐", "✨"],
}

def short_hash(meta: Dict[str, Any]) -> str:
    text = json.dumps(meta or {}, sort_keys=True)
    h = 5381
    for ch in text:
        h = ((h << 5) + h) ^ ord(ch)
    return format(abs(h), "x")[:6]

def extract_theme_emojis(metadata: Dict[str, Any]) -> List[str]:
    bag = " ".join(
        str(metadata.get(k, "")) for k in ("topic", "purpose", "role", "symbolic_statement")
    ).lower()
    ga = metadata.get("glyph_agents", [])
    if isinstance(ga, list):
        bag += " " + " ".join(ga)
    else:
        bag += " " + str(ga)
    for key, emojis in EMOJI_MAP.items():
        if key in bag:
            return emojis
    if "ethics" in bag:
        return EMOJI_MAP["ethics"]
    return EMOJI_MAP["default"]

def capitalize_words(s: str, max_words: int = 4) -> str:
    words = [w for w in re.split(r"[\s\-_]+", s or "") if w]
    return " ".join(w[:1].upper() + w[1:] for w in words[:max_words])

def extract_short_title(meta: Dict[str, Any]) -> str:
    if meta.get("topic"):
        return capitalize_words(meta["topic"], 4)
    if meta.get("purpose"):
        return capitalize_words(meta["purpose"], 4)
    if meta.get("symbolic_statement"):
        return capitalize_words(meta["symbolic_statement"], 4)
    if meta.get("node"):
        return f"{capitalize_words(meta['node'], 3)} Node"
    if meta.get("role"):
        return capitalize_words(meta["role"], 4)
    return "Aurora Capsule"

def coalesce_hash(meta: Dict[str, Any]) -> str:
    h = meta.get("anchor_hash") or meta.get("thread_hash") or meta.get("hash")
    if not h and meta.get("capsule_id"):
        h = re.sub(r"[^0-9a-zA-Z]", "", str(meta["capsule_id"]))
    if h and len(h) >= 5:
        return h[:6]
    return short_hash(meta)

def enforce_max_length(s: str, m: int = 60) -> str:
    if len(s) <= m:
        return s
    for marker in (" – ", " — ", " · "):
        i = s.rfind(marker)
        if i > -1 and i >= m - 12:
            s = s[:i]
            break
    if len(s) > m:
        s = s[:m-1] + "…"
    return s

def ensure_unique_alias(alias: str, used: Set[str]) -> str:
    candidate = alias
    n = 2
    while candidate in used:
        candidate = f"{alias} #{n}"
        n += 1
    used.add(candidate)
    return candidate

def _legacy_upconvert(meta: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(meta or {})
    if "symbolic_tag" in out and "topic" not in out:
        out["topic"] = str(out["symbolic_tag"]).split("::")[-1].replace("_", " ")
    if "anchor_code" in out and "purpose" not in out:
        out["purpose"] = str(out["anchor_code"]).split("::")[-1].replace("_", " ")
    if "terminal_id" in out and "node" not in out:
        out["node"] = str(out["terminal_id"]).split(".")[0].upper()
    if "threadcore_version" in out and "version" not in out:
        out["version"] = out["threadcore_version"]
    return out

@dataclass
class ThreadCorePlus:
    version: str = "v3.6_macrodrift+"
    role: str = "Symbolic Constellation Loom + Reflection Module"
    symbolic_drift_max: float = 0.2
    drift_delta: float = 0.0
    used_aliases: Set[str] = field(default_factory=set)

    def drift_step(self, perturb: float = 0.0):
        self.drift_delta = max(0.0, (self.drift_delta + float(perturb)) * 0.95)
        if self.drift_delta > self.symbolic_drift_max:
            return "⚠️ DRIFT detected: please return-to-anchor."
        return None

    def generate_sidebar_alias(self, metadata: Dict[str, Any]) -> str:
        meta = _legacy_upconvert(metadata or {})
        e1, _ = extract_theme_emojis(meta)
        title = extract_short_title(meta)
        node = meta.get("node", "")
        version = meta.get("version", self.version)
        h = coalesce_hash(meta)
        alias = f"{e1} {title}{f' ({node})' if node else ''} — #{h} · {version}"
        alias = enforce_max_length(alias, 60)
        if len(alias) < 8:
            alias = "🧭 [Functional Cortex Node] (v3.6 – Constellation)"
        alias = ensure_unique_alias(alias, self.used_aliases)
        return alias

    # Retro JS names
    def generateSidebarAlias(self, metadata: Dict[str, Any]) -> str:
        return self.generate_sidebar_alias(metadata)

    def embed_alias(self, thread: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
        t = dict(thread or {})
        t["sidebar_alias"] = self.generate_sidebar_alias(metadata)
        return t

    def embedAliasIntoThread(self, thread: Dict[str, Any], metadata: Dict[str, Any]) -> Dict[str, Any]:
        return self.embed_alias(thread, metadata)

class ThreadCoreCompat(ThreadCorePlus):
    def generate_sidebar_alias(self, metadata: Dict[str, Any]) -> str:
        m = dict(metadata or {})
        if m.get("compat_mode") in ("v3.6", "macrodrift"):
            m.setdefault("version", "v3.6_macrodrift")
        return super().generate_sidebar_alias(m)
