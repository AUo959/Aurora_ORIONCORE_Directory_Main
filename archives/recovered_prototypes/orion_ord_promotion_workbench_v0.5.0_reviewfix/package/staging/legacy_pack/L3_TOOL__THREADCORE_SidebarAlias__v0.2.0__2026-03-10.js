/**
 * L3_TOOL__THREADCORE_SidebarAlias__v0.2.0__2026-03-10.js
 * Normalized promotion-candidate recovery for THREADCORE sidebar alias generation.
 * Anchor: EOS_SEED_ORION
 * Ethics: Picard_Delta_3
 * Built for consistency, clarity, and care.
 */

const EMOJI_MAP = {
  memory: ["🧠", "🔮"],
  ethics: ["⚖️", "🛡️"],
  relay: ["🔄", "🌐"],
  planning: ["🗂️", "📝"],
  data: ["📊", "💾"],
  drift: ["🌊", "🌀"],
  simulation: ["🪐", "🛰️"],
  node: ["🧭", "🔗"],
  ai: ["🤖", "🧬"],
  archive: ["📦", "🗃️"],
  security: ["🔐", "🔒"],
  sovereignty: ["🔐", "🧬"],
  identity: ["🧬", "🧑‍💻"],
  default: ["🌐", "✨"],
};

function shortHash(meta = {}) {
  const text = JSON.stringify(meta);
  let value = 5381;
  for (let i = 0; i < text.length; i += 1) {
    value = ((value << 5) + value) ^ text.charCodeAt(i);
  }
  return Math.abs(value).toString(16).slice(0, 6);
}

function capitalizeWords(text = "", maxWords = 4) {
  return text
    .split(/[\s\-_]+/)
    .filter(Boolean)
    .slice(0, maxWords)
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

function legacyUpconvert(meta = {}) {
  const out = { ...meta };
  if (out.symbolic_tag && !out.topic) out.topic = String(out.symbolic_tag).split("::").pop().replaceAll("_", " ");
  if (out.anchor_code && !out.purpose) out.purpose = String(out.anchor_code).split("::").pop().replaceAll("_", " ");
  if (out.terminal_id && !out.node) out.node = String(out.terminal_id).split(".")[0].toUpperCase();
  if (out.threadcore_version && !out.version) out.version = out.threadcore_version;
  return out;
}

function extractThemeEmojis(metadata = {}) {
  const meta = legacyUpconvert(metadata);
  const glyphs = Array.isArray(meta.glyph_agents) ? meta.glyph_agents.join(" ") : String(meta.glyph_agents || "");
  const bag = [meta.topic, meta.purpose, meta.role, meta.symbolic_statement, meta.domain, glyphs]
    .filter(Boolean)
    .join(" ")
    .toLowerCase();
  for (const [key, emojis] of Object.entries(EMOJI_MAP)) {
    if (bag.includes(key)) return emojis;
  }
  return EMOJI_MAP.default;
}

function extractShortTitle(metadata = {}) {
  const meta = legacyUpconvert(metadata);
  for (const key of ["topic", "purpose", "symbolic_statement"]) {
    if (meta[key]) return capitalizeWords(String(meta[key]), 4);
  }
  if (meta.node) return `${capitalizeWords(String(meta.node), 3)} Node`;
  if (meta.role) return capitalizeWords(String(meta.role), 4);
  return "Aurora Capsule";
}

function coalesceHash(metadata = {}) {
  const meta = legacyUpconvert(metadata);
  let value = meta.anchor_hash || meta.thread_hash || meta.hash;
  if (!value && meta.capsule_id) value = String(meta.capsule_id).replace(/[^0-9a-zA-Z]/g, "");
  return value && String(value).length >= 5 ? String(value).slice(0, 6) : shortHash(meta);
}

function enforceMaxLength(text, limit = 60) {
  if (text.length <= limit) return text;
  for (const marker of [" – ", " — ", " · "]) {
    const idx = text.lastIndexOf(marker);
    if (idx > -1 && idx >= limit - 12) {
      text = text.slice(0, idx);
      break;
    }
  }
  return text.length > limit ? `${text.slice(0, limit - 1)}…` : text;
}

function ensureUniqueAlias(alias, usedAliases = new Set()) {
  let candidate = alias;
  let n = 2;
  while (usedAliases.has(candidate)) {
    candidate = `${alias} #${n}`;
    n += 1;
  }
  usedAliases.add(candidate);
  return candidate;
}

class ThreadCoreSidebarAlias {
  constructor({ version = "v0.2.0", maxLength = 60 } = {}) {
    this.version = version;
    this.maxLength = maxLength;
    this.usedAliases = new Set();
  }

  generate(metadata = {}) {
    const meta = legacyUpconvert(metadata);
    const [emoji] = extractThemeEmojis(meta);
    const title = extractShortTitle(meta);
    const node = meta.node ? capitalizeWords(String(meta.node), 3) : "";
    const digest = coalesceHash(meta);
    const version = meta.version || meta.threadcore_version || this.version;
    let alias = `${emoji} ${title}${node ? ` (${node})` : ""} — #${digest} · ${version}`;
    alias = enforceMaxLength(alias, this.maxLength);
    return ensureUniqueAlias(alias, this.usedAliases);
  }

  inject(threadRecord = {}, metadata = {}) {
    return { ...threadRecord, sidebar_alias: this.generate(metadata) };
  }
}

module.exports = {
  EMOJI_MAP,
  ThreadCoreSidebarAlias,
  coalesceHash,
  enforceMaxLength,
  ensureUniqueAlias,
  extractShortTitle,
  extractThemeEmojis,
  legacyUpconvert,
  shortHash,
};
