# PK-03 | OPAL2 Treasure Map — Cloudbank Repo Navigation
**Repo:** `AUo959/aurora-cloudbank-symbolic` | **Generated:** 2026-02-20

OPAL2 is the **symbolic rendering and interface layer** of the Aurora runtime. It handles glyph generation/caching, Aurora diff integration, immersive web (WebXR), plugin architecture, config management, and external API surface. Distinct from OPAL1 in that it introduces a plugin bus, structured glyph cache, and full Aurora diff/optimizer integration.

---

## Primary Module Directory — `modules/opal2/`

| File | Role | Link |
|------|------|------|
| `__init__.py` | Package init, top-level imports | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/__init__.py) |
| `base_component.py` | Abstract base class for all OPAL2 components | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/base_component.py) |
| `glyph_core.py` | Core glyph generation — **start here for rendering** | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/glyph_core.py) |
| `glyph_cache.py` | Performance caching layer over `glyph_core` | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/glyph_cache.py) |
| `config_manager.py` | YAML config loader and runtime config interface | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/config_manager.py) |
| `interface_layers.py` | Interface abstraction stack (input/output layers) | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/interface_layers.py) |
| `immersive_web_core.py` | WebXR / immersive web scaffolding | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/immersive_web_core.py) |
| `aurora_diff_integration.py` | Hooks into Aurora runtime diff system | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/aurora_diff_integration.py) |
| `aurora_diff_optimizer.py` | Optimization pass over Aurora diffs | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/aurora_diff_optimizer.py) |
| `README.md` | Module-level README — **read first for module context** | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/README.md) |

### Plugin Subdirectory — `modules/opal2/plugins/`

| File | Role | Link |
|------|------|------|
| `base_plugin.py` | Abstract plugin interface — all OPAL2 plugins extend this | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/plugins/base_plugin.py) |

### API Subdirectory — `modules/opal2/api/`

| File | Role | Link |
|------|------|------|
| `opal2_api.py` | Primary external API entrypoint for OPAL2 | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/modules/opal2/api/opal2_api.py) |

---

## Configuration

**`config/opal2_graphics.yaml`** — Governs rendering parameters (resolution, pipeline settings). Consumed by `config_manager.py`. Start here for glyph rendering behavior changes.
[link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/config/opal2_graphics.yaml)

---

## Documentation

| File | Type | Link |
|------|------|------|
| `docs/operational/guides/OPAL2_EXPANSION_PLAN.md` | **Canonical planning doc** — forward-looking roadmap | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/operational/guides/OPAL2_EXPANSION_PLAN.md) |
| `docs/operational/archived/OPAL2_EXPANSION_PROGRESS.md` | Historical progress log from expansion sprint | [link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/operational/archived/OPAL2_EXPANSION_PROGRESS.md) |

---

## Tooling

**`tools/fixers/fix_opal2_lint.py`** — Lint fixer for OPAL2 codebase.
[link](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/tools/fixers/fix_opal2_lint.py)

---

## Navigation Decision Tree

| Goal | Start Here |
|------|-----------|
| Understand rendering pipeline | `glyph_core.py` → `glyph_cache.py` |
| Change rendering parameters | `config/opal2_graphics.yaml` → `config_manager.py` |
| Build or modify a plugin | `plugins/base_plugin.py` |
| Call OPAL2 from external system | `api/opal2_api.py` |
| Aurora diff behavior | `aurora_diff_integration.py` → `aurora_diff_optimizer.py` |
| WebXR / immersive rendering | `immersive_web_core.py` |
| Plan future OPAL2 work | `docs/operational/guides/OPAL2_EXPANSION_PLAN.md` |
| Understand input/output abstraction | `interface_layers.py` |
