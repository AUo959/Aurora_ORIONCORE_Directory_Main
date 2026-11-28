# THREADCORE v3.6_macrodrift+

⏱ 2025-09-22 20:17 UTC

An upgraded, drop‑in module for **sidebar alias generation** and **thread cohesion** with:

- Deterministic hashing (no Date.now)
- Length enforcement with smart truncation
- Format-aware alias builder (`THREADCORE.alias_generation.mode` = `dynamic` | `format`)
- Dual export (CJS + ESM)
- TypeScript declarations
- CLI for quick alias generation

## Files
- `THREADCORE_v3.6_macrodrift_plus.js`
- `THREADCORE_v3.6_macrodrift_plus.d.ts`
- `threadcore-cli.mjs`
- `example.meta.json`
- `test.mjs`

## Quick Start

```bash
# ESM usage
node test.mjs

# CLI usage
node threadcore-cli.mjs generate-alias --meta example.meta.json
node threadcore-cli.mjs generate-alias --meta example.meta.json --mode format --max 48
```

## API

```ts
import api, { THREADCORE, generateSidebarAlias, embedAliasIntoThread } from "./THREADCORE_v3.6_macrodrift_plus.js";

const alias = generateSidebarAlias({
  topic: "Memory Drift Harmonization",
  node: "ARCHY",
  anchor_hash: "a9f4bdc20e",
  version: "v3.6.1",
  symbolic_tagline: "Constellation Sync"
});

// Embed into an existing object
const thread = embedAliasIntoThread({}, { node: "ARCHY", topic: "Harmonization" });
```

## Notes
- Honors PD3 ethics and symbolic continuity assumptions through metadata hooks.
- No external I/O; safe to run in air‑gapped environments.
- Fully compatible with v3.x ThreadCore consumers.
