"""L3_TOOL__THREADCORE_SidebarAlias__v0.2.0__2026-03-10.py

Normalized promotion-candidate recovery for THREADCORE sidebar alias generation.
This module preserves the recovered behavior while aligning naming and safety notes
with current staging conventions.

Anchor: EOS_SEED_ORION
Ethics: Picard_Delta_3
Status: promotion_candidate
Built for consistency, clarity, and care.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, MutableSet, Optional, Set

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
    value = 5381
    for ch in text:
        value = ((value << 5) + value) ^ ord(ch)
    return format(abs(value), "x")[:6]


def capitalize_words(value: str, max_words: int = 4) -> str:
    words = [w for w in re.split(r"[\s\-_]+", value or "") if w]
    return " ".join(w[:1].upper() + w[1:] for w in words[:max_words])


def legacy_upconvert(meta: Dict[str, Any]) -> Dict[str, Any]:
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


def extract_theme_emojis(metadata: Dict[str, Any]) -> List[str]:
    meta = legacy_upconvert(metadata)
    bag = " ".join(
        str(meta.get(key, ""))
        for key in ("topic", "purpose", "role", "symbolic_statement", "domain")
    ).lower()
    glyph_agents = meta.get("glyph_agents", [])
    if isinstance(glyph_agents, list):
        bag += " " + " ".join(str(item) for item in glyph_agents)
    else:
        bag += " " + str(glyph_agents)
    for key, emojis in EMOJI_MAP.items():
        if key in bag:
            return emojis
    return EMOJI_MAP["default"]


def extract_short_title(meta: Dict[str, Any]) -> str:
    m = legacy_upconvert(meta)
    for key in ("topic", "purpose", "symbolic_statement"):
        if m.get(key):
            return capitalize_words(str(m[key]), 4)
    if m.get("node"):
        return f"{capitalize_words(str(m['node']), 3)} Node"
    if m.get("role"):
        return capitalize_words(str(m["role"]), 4)
    return "Aurora Capsule"


def coalesce_hash(meta: Dict[str, Any]) -> str:
    m = legacy_upconvert(meta)
    value = m.get("anchor_hash") or m.get("thread_hash") or m.get("hash")
    if not value and m.get("capsule_id"):
        value = re.sub(r"[^0-9a-zA-Z]", "", str(m["capsule_id"]))
    if value and len(str(value)) >= 5:
        return str(value)[:6]
    return short_hash(m)


def enforce_max_length(text: str, limit: int = 60) -> str:
    if len(text) <= limit:
        return text
    for marker in (" – ", " — ", " · "):
        idx = text.rfind(marker)
        if idx > -1 and idx >= limit - 12:
            text = text[:idx]
            break
    if len(text) > limit:
        text = text[: limit - 1] + "…"
    return text


def ensure_unique_alias(alias: str, used: MutableSet[str]) -> str:
    candidate = alias
    n = 2
    while candidate in used:
        candidate = f"{alias} #{n}"
        n += 1
    used.add(candidate)
    return candidate


@dataclass
class ThreadCoreSidebarAlias:
    version: str = "v0.2.0"
    max_length: int = 60
    used_aliases: Set[str] = field(default_factory=set)

    def generate(self, metadata: Optional[Dict[str, Any]] = None) -> str:
        meta = legacy_upconvert(metadata or {})
        emoji, _ = extract_theme_emojis(meta)
        title = extract_short_title(meta)
        node = capitalize_words(str(meta.get("node", "")), 3)
        version = str(meta.get("version") or meta.get("threadcore_version") or self.version)
        digest = coalesce_hash(meta)
        alias = f"{emoji} {title}{f' ({node})' if node else ''} — #{digest} · {version}"
        alias = enforce_max_length(alias, self.max_length)
        return ensure_unique_alias(alias, self.used_aliases)

    def inject(self, thread_record: Dict[str, Any], metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        updated = dict(thread_record)
        updated["sidebar_alias"] = self.generate(metadata)
        return updated


__all__ = [
    "EMOJI_MAP",
    "ThreadCoreSidebarAlias",
    "coalesce_hash",
    "enforce_max_length",
    "ensure_unique_alias",
    "extract_short_title",
    "extract_theme_emojis",
    "legacy_upconvert",
    "short_hash",
]
