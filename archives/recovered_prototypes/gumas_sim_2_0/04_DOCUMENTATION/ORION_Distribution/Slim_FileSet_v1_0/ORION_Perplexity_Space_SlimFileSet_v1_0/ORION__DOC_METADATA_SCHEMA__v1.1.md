---
title: ORION Document Metadata Schema
doc_id: ORION.GOV.METASCHEMA.0001
doc_type: schema
version: 1.1.0
last_updated: 2026-02-07
authority: canonical
layer: L3
domain: governance
tags:
  - yaml
  - metadata
  - schema
summary: YAML frontmatter contract for ORION docs; tuned for stable retrieval.
ad_code: AD-100
topic_type: Reference
audience: mixed
status: active
storage: perplexity_space
---
# ORION Document Metadata Schema (v1.1.0)

## Required keys
```yaml
title:
doc_id:
doc_type:
version:
last_updated:
authority: canonical | primary | reference | draft | run_output | deprecated
layer: L1 | L2 | L3
domain:
tags:
summary:
```

## Recommended keys
```yaml
ad_code: AD-200
topic_type: Task | Concept | Reference
audience: operator | dev | narrative | mixed
related_docs:
depends_on:
supersedes:
contradicts:
status: active | staging | archived
storage: perplexity_space | github | export_zip | other
```

---
Built for consistency, clarity, and care.
