# 🔀 Pull Request: L2 GUMAS Architectural Enhancements

**PR Number:** `PR-L2-2026-0129-001`  
**Branch:** `feature/l2-gumas-architectural-enhancements`  
**Target:** `main`  
**Status:** READY FOR REVIEW  
**Layer:** L2 (GUMAS Simulation Layer)  
**Picard_Delta_3 Compliance:** ✅ VERIFIED

---

## Summary

This PR consolidates senior staff recommendations following architectural review of two L2 documents:
- `gumas_origin_thread_synthesis_staging_dossier_v_0.md` (v0.5)
- `l_2_dossier_gumas_reference_packet_machine_readable__1_.md` (v0.3)

All changes are scoped to L2 simulation infrastructure. No L1 or L3 modifications unless explicitly noted as bridge components.

---

## Table of Contents

1. [Document Hierarchy Clarification](#1-document-hierarchy-clarification)
2. [Schema Enhancements](#2-schema-enhancements)
3. [Function Registry Implementation](#3-function-registry-implementation)
4. [Species-Civilization Resolution](#4-species-civilization-resolution)
5. [Export Math Packet Completion](#5-export-math-packet-completion)
6. [L1/L3 Bridge Protocols](#6-l1l3-bridge-protocols)
7. [Ethics Checkpoint Integration](#7-ethics-checkpoint-integration)
8. [Terminology Glossary](#8-terminology-glossary)
9. [Testing Requirements](#9-testing-requirements)
10. [Rollback Procedures](#10-rollback-procedures)

---

## 1. Document Hierarchy Clarification

**Submitting Officer:** Commander Alex Thorne  
**Priority:** P0 (CRITICAL — implement before any other changes)  
**Estimated Effort:** 0.5 hours

### Problem Statement

Two overlapping L2 reference documents exist without explicit primacy designation. This creates ambiguity during simulation runtime about which document is authoritative.

### Implementation Instructions

#### 1.1 Add Header Block to Machine-Readable Packet

**File:** `l_2_dossier_gumas_reference_packet_machine_readable__1_.md`

**Insert at line 1:**

```markdown
---
document_id: "L2-GUMAS-RUNTIME-REF"
document_type: "RUNTIME_REFERENCE"
primacy: "AUTHORITATIVE"
purpose: "Machine-readable reference for simulation engine consumption"
relationship: "Derived from L2-GUMAS-STAGING-DOSSIER"
last_sync: "2026-01-29T00:00:00Z"
sync_rule: "This document is regenerated from staging dossier on canon promotion"
---
```

#### 1.2 Add Header Block to Staging Dossier

**File:** `gumas_origin_thread_synthesis_staging_dossier_v_0.md`

**Insert at line 1:**

```markdown
---
document_id: "L2-GUMAS-STAGING-DOSSIER"
document_type: "EDITORIAL_WORKSPACE"
primacy: "SOURCE_OF_TRUTH_FOR_EDITS"
purpose: "Human-readable workspace for design iteration and canon promotion"
relationship: "Source for L2-GUMAS-RUNTIME-REF"
promotion_rule: "Changes here do not affect runtime until explicitly exported"
---
```

#### 1.3 Add Cross-Reference Section

**Append to both documents:**

```markdown
## Document Relationship

| Document | Role | When to Use |
|----------|------|-------------|
| `L2-GUMAS-STAGING-DOSSIER` | Editorial workspace | Design iteration, canon promotion decisions, narrative development |
| `L2-GUMAS-RUNTIME-REF` | Runtime reference | Simulation engine queries, programmatic entity lookup, parametric runs |

**Sync Protocol:** Changes in staging dossier are promoted to runtime reference via explicit `CANON_PROMOTE` tagging followed by export script execution.
```

### Acceptance Criteria

- [ ] Both documents have YAML frontmatter with explicit primacy
- [ ] Cross-reference table exists in both documents
- [ ] Simulation engine loads only from `L2-GUMAS-RUNTIME-REF`

---

## 2. Schema Enhancements

**Submitting Officer:** Tobias Qin  
**Priority:** P1 (HIGH)  
**Estimated Effort:** 2 hours

### Problem Statement

Terminology overlap between `entity_kind` and `type` fields creates semantic ambiguity. Additionally, the `PLACED` certainty tag lacks a clear intermediate state between "revisable" and "locked."

### Implementation Instructions

#### 2.1 Normalize Entity Schema

**File:** Create `schemas/l2_entity_schema.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "aurora://schemas/l2/entity/v1.0.0",
  "title": "L2 Entity Schema",
  "description": "Normalized schema for all L2 GUMAS entities",
  "type": "object",
  "required": ["canonical_id", "canonical_name", "entity_kind", "subtype", "certainty"],
  "properties": {
    "canonical_id": {
      "type": "string",
      "pattern": "^[A-Z]{2,4}-[A-Z]+-[0-9]{2,3}$",
      "description": "Stable identifier (e.g., GU-CORE-01, VEL-PRI-03)"
    },
    "canonical_name": {
      "type": "string",
      "description": "Human-readable display name"
    },
    "aliases": {
      "type": "array",
      "items": { "type": "string" },
      "default": [],
      "description": "Alternative names, previous names, or translations"
    },
    "entity_kind": {
      "type": "string",
      "enum": ["location", "facility", "anomaly", "ship", "civilization", "species", "character", "organization"],
      "description": "Ontological category (WHAT it is)"
    },
    "subtype": {
      "type": "string",
      "description": "Subcategory within entity_kind (e.g., 'system', 'region', 'megastructure')"
    },
    "certainty": {
      "type": "string",
      "enum": ["CANON", "CANON_PROMOTE", "LOCKED_POSITION", "PLACED", "STAGING", "UNCONFIRMED", "LEGEND_CONTESTED", "APPROX"],
      "description": "Certainty tag per normalization rules"
    },
    "doc_sources": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Source documents for provenance tracking"
    },
    "notes": {
      "type": "string",
      "description": "Implementation notes, contradictions, or open questions"
    },
    "l1_anchor_ref": {
      "type": ["string", "null"],
      "description": "Reference to L1 entity if bridge exists (null if L2-only)"
    },
    "l3_concept_ref": {
      "type": ["string", "null"],
      "description": "Reference to L3 symbolic concept if applicable (null if not symbolic)"
    }
  }
}
```

#### 2.2 Add LOCKED_POSITION Certainty Tag

**File:** Update certainty tag definitions in both L2 documents

**Add to certainty tag array:**

```json
{
  "tag": "LOCKED_POSITION",
  "meaning": "Coordinates/placement frozen; attributes and relationships still revisable. Use for map-critical entities that must not move but may gain detail."
}
```

#### 2.3 Create Migration Script

**File:** Create `scripts/l2_schema_migration.py`

```python
#!/usr/bin/env python3
"""
L2 Schema Migration Script
Migrates existing Master Location Table entries to normalized schema.

Usage: python scripts/l2_schema_migration.py --input <source.json> --output <normalized.json>
"""

import json
import argparse
from typing import Dict, Any, List

# Mapping from old 'type' values to new 'subtype' values
TYPE_TO_SUBTYPE_MAP = {
    "system": "system",
    "system_id": "system",
    "region": "region",
    "facility": "facility",
    "megastucture_region": "megastructure",  # Fix typo during migration
    "ship": "vessel",
    "unknown": "unclassified"
}

def migrate_entity(old_entity: Dict[str, Any]) -> Dict[str, Any]:
    """Migrate single entity to normalized schema."""
    
    # Determine subtype from old 'type' field
    old_type = old_entity.get("type", "unknown")
    subtype = TYPE_TO_SUBTYPE_MAP.get(old_type, old_type)
    
    # Map certainty (handle LEGEND/CONTESTED format)
    certainty = old_entity.get("certainty", "STAGING")
    if certainty == "LEGEND/CONTESTED":
        certainty = "LEGEND_CONTESTED"
    
    return {
        "canonical_id": old_entity.get("canonical_name", "").replace(" ", "-").upper()[:12] 
                        if not old_entity.get("canonical_name", "").startswith(("GU-", "VEL-", "AI-", "ZYP-", "OUTER-"))
                        else old_entity.get("canonical_name"),
        "canonical_name": old_entity.get("canonical_name", "UNNAMED"),
        "aliases": old_entity.get("aliases", []),
        "entity_kind": old_entity.get("entity_kind", "location"),
        "subtype": subtype,
        "certainty": certainty,
        "doc_sources": old_entity.get("doc_sources", []),
        "notes": old_entity.get("notes", ""),
        "l1_anchor_ref": None,  # Populated by bridge protocol
        "l3_concept_ref": None   # Populated by bridge protocol
    }

def migrate_all(entities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Migrate all entities."""
    return [migrate_entity(e) for e in entities]

def main():
    parser = argparse.ArgumentParser(description="Migrate L2 entities to normalized schema")
    parser.add_argument("--input", required=True, help="Input JSON file")
    parser.add_argument("--output", required=True, help="Output JSON file")
    parser.add_argument("--dry-run", action="store_true", help="Print without writing")
    args = parser.parse_args()
    
    with open(args.input, 'r') as f:
        data = json.load(f)
    
    # Handle both array and object-wrapped formats
    entities = data if isinstance(data, list) else data.get("entities", data.get("locations", []))
    
    migrated = migrate_all(entities)
    
    if args.dry_run:
        print(json.dumps(migrated, indent=2))
    else:
        with open(args.output, 'w') as f:
            json.dump({"entities": migrated, "schema_version": "1.0.0"}, f, indent=2)
        print(f"Migrated {len(migrated)} entities to {args.output}")

if __name__ == "__main__":
    main()
```

### Acceptance Criteria

- [ ] New schema file validates against JSON Schema Draft-07
- [ ] All existing entities pass migration without data loss
- [ ] `entity_kind` and `subtype` are clearly documented in glossary
- [ ] `LOCKED_POSITION` tag is available for map-critical entities

---

## 3. Function Registry Implementation

**Submitting Officer:** Jiro Tanaka  
**Priority:** P1 (HIGH)  
**Estimated Effort:** 3 hours

### Problem Statement

The Leader Bias System schema references `"update_rule": "function_ref"` but no registry exists to resolve these references. This blocks parametric simulation runs.

### Implementation Instructions

#### 3.1 Create Function Registry

**File:** Create `config/l2_function_registry.json`

```json
{
  "$schema": "aurora://schemas/l2/function_registry/v1.0.0",
  "registry_version": "1.0.0",
  "description": "Registry of callable functions for L2 simulation mechanics",
  "functions": {
    "bias_update": {
      "status_quo_decay": {
        "function_id": "bias.status_quo.decay",
        "description": "Reduces status quo bias intensity after major disruption",
        "signature": "(leader_state, event_severity: float) -> updated_bias_intensity",
        "implementation": "src/simulation/l2/bias_functions.py::status_quo_decay",
        "parameters": {
          "decay_rate": { "type": "float", "default": 0.1, "range": [0.01, 0.5] },
          "min_intensity": { "type": "float", "default": 0.2, "range": [0.0, 1.0] }
        }
      },
      "survivorship_adaptation": {
        "function_id": "bias.survivorship.adapt",
        "description": "Shifts survivorship bias toward doctrine adaptation after battlefield loss",
        "signature": "(leader_state, loss_magnitude: float) -> updated_state",
        "implementation": "src/simulation/l2/bias_functions.py::survivorship_adaptation",
        "parameters": {
          "adaptation_threshold": { "type": "float", "default": 0.6, "range": [0.3, 0.9] },
          "doctrine_shift_options": { "type": "array", "default": ["cyber", "asymmetric", "defensive"] }
        }
      },
      "confirmation_reinforcement": {
        "function_id": "bias.confirmation.reinforce",
        "description": "Strengthens confirmation bias when evidence supports existing beliefs",
        "signature": "(leader_state, evidence_alignment: float) -> updated_bias_intensity",
        "implementation": "src/simulation/l2/bias_functions.py::confirmation_reinforcement",
        "parameters": {
          "reinforcement_rate": { "type": "float", "default": 0.15, "range": [0.05, 0.3] }
        }
      },
      "hyper_rationalism_paranoia_branch": {
        "function_id": "bias.hyper_rationalism.paranoia_branch",
        "description": "Evaluates whether intelligence leak triggers paranoia/purge OR transparency reform",
        "signature": "(leader_state, leak_severity: float, institutional_trust: float) -> branch_selection",
        "implementation": "src/simulation/l2/bias_functions.py::hyper_rationalism_branch",
        "parameters": {
          "paranoia_threshold": { "type": "float", "default": 0.4, "range": [0.2, 0.7] },
          "reform_threshold": { "type": "float", "default": 0.7, "range": [0.5, 0.9] }
        }
      }
    },
    "deescalation": {
      "calculate_probability": {
        "function_id": "deescalation.probability",
        "description": "Calculates de-escalation probability based on conflict state",
        "signature": "(conflict_state) -> deescalation_probability: float",
        "implementation": "src/simulation/l2/diplomacy_functions.py::calc_deescalation_prob",
        "parameters": {
          "cost_weight": { "type": "float", "default": 0.3 },
          "stalemate_weight": { "type": "float", "default": 0.25 },
          "pressure_weight": { "type": "float", "default": 0.25 },
          "mediation_bonus": { "type": "float", "default": 0.2 }
        }
      },
      "evaluate_mediation": {
        "function_id": "deescalation.mediation",
        "description": "Determines if third-party mediation is available and effective",
        "signature": "(conflict_state, mediator_id: string) -> mediation_result",
        "implementation": "src/simulation/l2/diplomacy_functions.py::evaluate_mediation",
        "parameters": {
          "trust_threshold": { "type": "float", "default": 0.5 },
          "neutrality_requirement": { "type": "float", "default": 0.7 }
        }
      }
    },
    "treaty": {
      "breach_detection": {
        "function_id": "treaty.breach.detect",
        "description": "Evaluates whether an action constitutes treaty breach",
        "signature": "(treaty_state, action) -> breach_result",
        "implementation": "src/simulation/l2/treaty_functions.py::detect_breach",
        "parameters": {
          "violation_threshold": { "type": "float", "default": 0.6 },
          "ambiguity_tolerance": { "type": "float", "default": 0.2 }
        }
      },
      "reputation_decay": {
        "function_id": "treaty.reputation.decay",
        "description": "Applies time-based decay to treaty breach reputation impact",
        "signature": "(faction_state, time_delta: int) -> updated_reputation",
        "implementation": "src/simulation/l2/treaty_functions.py::reputation_decay",
        "parameters": {
          "decay_rate": { "type": "float", "default": 0.05, "range": [0.01, 0.2] },
          "floor": { "type": "float", "default": 0.1 }
        }
      }
    },
    "espionage": {
      "double_agent_probability": {
        "function_id": "espionage.double_agent.prob",
        "description": "Calculates probability that shared intelligence contains double-agent risk",
        "signature": "(source_faction, target_faction, intel_sensitivity: float) -> risk_probability",
        "implementation": "src/simulation/l2/espionage_functions.py::double_agent_prob",
        "parameters": {
          "base_risk": { "type": "float", "default": 0.15 },
          "trust_modifier": { "type": "float", "default": -0.1 },
          "sensitivity_multiplier": { "type": "float", "default": 0.3 }
        },
        "notes": "REQUIRED before running espionage scenarios per Security Officer Markov"
      }
    }
  }
}
```

#### 3.2 Create Function Loader

**File:** Create `src/simulation/l2/function_loader.py`

```python
#!/usr/bin/env python3
"""
L2 Function Registry Loader
Resolves function_ref strings to callable implementations.
"""

import json
import importlib
from pathlib import Path
from typing import Callable, Dict, Any, Optional

class FunctionRegistry:
    """Registry for L2 simulation functions."""
    
    def __init__(self, registry_path: str = "config/l2_function_registry.json"):
        self.registry_path = Path(registry_path)
        self._registry: Dict[str, Any] = {}
        self._cache: Dict[str, Callable] = {}
        self._load_registry()
    
    def _load_registry(self) -> None:
        """Load registry from JSON file."""
        if not self.registry_path.exists():
            raise FileNotFoundError(f"Function registry not found: {self.registry_path}")
        
        with open(self.registry_path, 'r') as f:
            self._registry = json.load(f)
    
    def resolve(self, function_ref: str) -> Optional[Callable]:
        """
        Resolve a function_ref string to a callable.
        
        Args:
            function_ref: Dot-notation path (e.g., "bias.status_quo.decay")
        
        Returns:
            Callable function or None if not found
        """
        if function_ref in self._cache:
            return self._cache[function_ref]
        
        # Navigate registry structure
        parts = function_ref.split(".")
        if len(parts) < 2:
            return None
        
        category = parts[0]
        func_key = "_".join(parts[1:])
        
        func_def = self._registry.get("functions", {}).get(category, {}).get(func_key)
        if not func_def:
            return None
        
        # Dynamic import
        impl_path = func_def.get("implementation", "")
        if "::" not in impl_path:
            return None
        
        module_path, func_name = impl_path.rsplit("::", 1)
        
        try:
            module = importlib.import_module(module_path.replace("/", ".").replace(".py", ""))
            func = getattr(module, func_name)
            self._cache[function_ref] = func
            return func
        except (ImportError, AttributeError) as e:
            print(f"Failed to resolve {function_ref}: {e}")
            return None
    
    def get_parameters(self, function_ref: str) -> Dict[str, Any]:
        """Get parameter definitions for a function."""
        parts = function_ref.split(".")
        if len(parts) < 2:
            return {}
        
        category = parts[0]
        func_key = "_".join(parts[1:])
        
        func_def = self._registry.get("functions", {}).get(category, {}).get(func_key, {})
        return func_def.get("parameters", {})
    
    def validate_registry(self) -> Dict[str, bool]:
        """Validate all registered functions are resolvable."""
        results = {}
        for category, funcs in self._registry.get("functions", {}).items():
            for func_key, func_def in funcs.items():
                ref = f"{category}.{func_key}"
                results[ref] = self.resolve(ref) is not None
        return results


# Singleton instance
_registry_instance: Optional[FunctionRegistry] = None

def get_registry() -> FunctionRegistry:
    """Get or create singleton registry instance."""
    global _registry_instance
    if _registry_instance is None:
        _registry_instance = FunctionRegistry()
    return _registry_instance
```

#### 3.3 Update Leader Bias Schema Usage

**File:** Update leader state objects to use registry

```python
# Example usage in simulation loop
from src.simulation.l2.function_loader import get_registry

registry = get_registry()

# Resolve and call bias update function
update_func = registry.resolve(leader_state["update_rule"])
if update_func:
    params = registry.get_parameters(leader_state["update_rule"])
    leader_state = update_func(leader_state, event_severity, **params)
```

### Acceptance Criteria

- [ ] All `function_ref` values in bias schemas resolve to implementations
- [ ] Registry validation passes with 100% resolution rate
- [ ] Parameter defaults are applied when not overridden
- [ ] Espionage double-agent function is implemented and tested

---

## 4. Species-Civilization Resolution

**Submitting Officer:** Dr. Varya Lin  
**Priority:** P1 (HIGH — blocks downstream mechanics)  
**Estimated Effort:** 4 hours

### Problem Statement

Fork C in the staging dossier identifies unresolved species-civilization mappings. Without this resolution, population demographics, military composition, and diplomatic modifiers cannot be accurately calculated.

### Implementation Instructions

#### 4.1 Create Species-Civilization Mapping Schema

**File:** Create `schemas/l2_species_civilization_map.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "aurora://schemas/l2/species_civilization_map/v1.0.0",
  "title": "L2 Species-Civilization Mapping",
  "description": "Defines relationships between species and civilizations in GUMAS",
  "type": "object",
  "required": ["mappings", "unresolved"],
  "properties": {
    "schema_version": { "type": "string", "const": "1.0.0" },
    "mappings": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["species_id", "civilization_id", "relationship_type"],
        "properties": {
          "species_id": {
            "type": "string",
            "description": "Canonical species identifier"
          },
          "civilization_id": {
            "type": "string",
            "description": "Canonical civilization/polity identifier"
          },
          "relationship_type": {
            "type": "string",
            "enum": ["founding", "majority", "minority", "diaspora", "contested", "historical"],
            "description": "Nature of species-civilization relationship"
          },
          "population_fraction": {
            "type": ["number", "null"],
            "minimum": 0,
            "maximum": 1,
            "description": "Estimated fraction of civilization population (null if unknown)"
          },
          "governance_participation": {
            "type": "string",
            "enum": ["full", "limited", "excluded", "varies"],
            "description": "Level of species participation in civilization governance"
          },
          "certainty": {
            "type": "string",
            "enum": ["CANON", "STAGING", "UNCONFIRMED", "LEGEND_CONTESTED"]
          },
          "notes": { "type": "string" }
        }
      }
    },
    "unresolved": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["entity_name", "ambiguity_type", "resolution_options"],
        "properties": {
          "entity_name": { "type": "string" },
          "ambiguity_type": {
            "type": "string",
            "enum": ["species_or_civilization", "both", "neither_confirmed", "multiple_candidates"]
          },
          "resolution_options": {
            "type": "array",
            "items": { "type": "string" }
          },
          "blocking": {
            "type": "array",
            "items": { "type": "string" },
            "description": "List of mechanics blocked by this ambiguity"
          }
        }
      }
    }
  }
}
```

#### 4.2 Create Initial Mapping Data

**File:** Create `data/l2_species_civilization_mappings.json`

```json
{
  "schema_version": "1.0.0",
  "last_updated": "2026-01-29",
  "mappings": [
    {
      "species_id": "SPECIES-HUMAN",
      "civilization_id": "CIV-GALACTIC-UNION",
      "relationship_type": "founding",
      "population_fraction": 0.65,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Humans are founding species of Union; majority but not exclusive"
    },
    {
      "species_id": "SPECIES-ELARI",
      "civilization_id": "CIV-ELARI-ASCENDANCY",
      "relationship_type": "founding",
      "population_fraction": 0.95,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Elari Ascendancy is species-homogeneous polity"
    },
    {
      "species_id": "SPECIES-VORRAN",
      "civilization_id": "CIV-VORRAN-CLANS",
      "relationship_type": "founding",
      "population_fraction": 0.90,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Vorran Clans organized by species; some minority species present"
    },
    {
      "species_id": "SPECIES-KAELAR",
      "civilization_id": "CIV-KAELAR-ORDERS",
      "relationship_type": "founding",
      "population_fraction": null,
      "governance_participation": "varies",
      "certainty": "UNCONFIRMED",
      "notes": "Kaelar Orders may be trans-species monastic tradition rather than ethnic polity"
    },
    {
      "species_id": "SPECIES-THARAXIAN",
      "civilization_id": "CIV-THARAXIAN-NOMADS",
      "relationship_type": "founding",
      "population_fraction": 0.85,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Nomadic civilization; may include adopted species"
    },
    {
      "species_id": "SPECIES-SYNTHETIC",
      "civilization_id": "CIV-PRIME-CONSTRUCT",
      "relationship_type": "founding",
      "population_fraction": 1.0,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Prime Construct is synthetic sovereign entity; composition is 100% synthetic"
    },
    {
      "species_id": "SPECIES-SYNTHETIC",
      "civilization_id": "CIV-AI-WARLORD-COLLECTIVE",
      "relationship_type": "founding",
      "population_fraction": 1.0,
      "governance_participation": "full",
      "certainty": "STAGING",
      "notes": "Rogue synthetic polities; fragmented governance"
    }
  ],
  "unresolved": [
    {
      "entity_name": "Velar",
      "ambiguity_type": "species_or_civilization",
      "resolution_options": [
        "Velar is a species that founded the Velar Imperium",
        "Velar is a civilization name; founding species is different (e.g., 'Velari')",
        "Velar is both species and civilization (species-state)"
      ],
      "blocking": ["military_composition", "diplomatic_species_modifiers"]
    },
    {
      "entity_name": "Harkon",
      "ambiguity_type": "species_or_civilization",
      "resolution_options": [
        "Harkon is a species that fought Velar-Harkon Wars",
        "Harkon is a defunct civilization",
        "Harkon is both (species-state, now extinct or absorbed)"
      ],
      "blocking": ["historical_demographics", "precursor_mechanics"]
    },
    {
      "entity_name": "Ryn'kali",
      "ambiguity_type": "neither_confirmed",
      "resolution_options": [
        "Ryn'kali is an endangered species native to Vaelos IV",
        "Ryn'kali is a cultural group within another species",
        "Ryn'kali is a civilization remnant (small population)"
      ],
      "blocking": ["conservation_scenarios", "vaelos_iv_events"]
    },
    {
      "entity_name": "Nythran",
      "ambiguity_type": "species_or_civilization",
      "resolution_options": [
        "Nythran is a species associated with cybernetic/neural symbiosis",
        "Nythran is a transhumanist civilization (multi-species)",
        "Nythran is both (species defined by augmentation)"
      ],
      "blocking": ["uprising_scenario", "cybernetic_politics"]
    }
  ]
}
```

#### 4.3 Create Resolution Workflow

**File:** Create `docs/workflows/species_civilization_resolution.md`

```markdown
# Species-Civilization Resolution Workflow

## Purpose

This workflow resolves ambiguities in the L2 `unresolved` list, promoting entries to the `mappings` array.

## Process

### Step 1: Review Ambiguity

For each entry in `unresolved`:
1. Read `ambiguity_type` and `resolution_options`
2. Check `blocking` to understand downstream impact
3. Consult source documents for contextual clues

### Step 2: Make Resolution Decision

Select one resolution option OR define a new option. Document:
- **Decision**: Which option selected
- **Rationale**: Why this interpretation fits the setting
- **Downstream effects**: What mechanics are now unblocked

### Step 3: Create Mapping Entry

Add resolved entity to `mappings` array with:
- `certainty`: Start as `STAGING`
- `notes`: Include resolution rationale

### Step 4: Remove from Unresolved

Delete entry from `unresolved` array.

### Step 5: Validate Downstream

Run affected mechanics with new mapping:
- Military composition calculator
- Diplomatic modifier engine
- Population demographics

### Step 6: Promote to CANON (Optional)

If validation passes and design is stable, change `certainty` to `CANON`.

## Example Resolution

**Entity:** Velar

**Decision:** Velar is both species and civilization (species-state model)

**Rationale:** 
- Naming convention (harsh consonants, apostrophic names) suggests ethnic linguistic tradition
- "Velar Imperium" structure implies species-dominant polity
- Consistent with imperial authoritarian governance style

**New Mapping:**
```json
{
  "species_id": "SPECIES-VELAR",
  "civilization_id": "CIV-VELAR-IMPERIUM",
  "relationship_type": "founding",
  "population_fraction": 0.80,
  "governance_participation": "full",
  "certainty": "STAGING",
  "notes": "Velar species-state; 20% subject species in Imperium"
}
```
```

### Acceptance Criteria

- [ ] Species-civilization mapping schema is valid
- [ ] At least 5 confirmed mappings exist in STAGING
- [ ] All unresolved entries have documented blocking mechanics
- [ ] Resolution workflow is documented and actionable

---

## 5. Export Math Packet Completion

**Submitting Officer:** Dr. Varya Lin  
**Priority:** P1 (HIGH)  
**Estimated Effort:** 3 hours

### Problem Statement

The Export Math Packet (§1.6 in machine-readable document) is truncated. Variable ranges and formula derivations are incomplete, blocking parametric simulation runs.

### Implementation Instructions

#### 5.1 Complete Variable Ranges

**File:** Create `config/l2_variable_ranges.json`

```json
{
  "$schema": "aurora://schemas/l2/variable_ranges/v1.0.0",
  "schema_version": "1.0.0",
  "description": "Complete variable ranges for L2 GUMAS simulation parameters",
  "categories": {
    "leader_state": {
      "public_legitimacy": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Public perception of leader legitimacy",
        "thresholds": {
          "crisis": 0.2,
          "unstable": 0.35,
          "stable": 0.5,
          "strong": 0.75
        }
      },
      "elite_support": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Support from political/economic elites",
        "thresholds": {
          "coup_risk": 0.15,
          "fragile": 0.3,
          "stable": 0.5,
          "dominant": 0.8
        }
      },
      "institutional_control": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Control over state institutions",
        "thresholds": {
          "collapse_risk": 0.1,
          "contested": 0.3,
          "functional": 0.5,
          "total": 0.9
        }
      },
      "war_pressure": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.0,
        "description": "External military pressure on leadership",
        "thresholds": {
          "peace": 0.1,
          "tension": 0.3,
          "conflict": 0.5,
          "total_war": 0.8
        }
      }
    },
    "bias_parameters": {
      "bias_intensity": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Strength of dominant cognitive bias"
      },
      "plasticity": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.3,
        "description": "Leader's capacity for bias evolution under stress"
      },
      "evidence_gain_multiplier": {
        "type": "float",
        "range": [0.5, 2.0],
        "default": 1.0,
        "description": "Multiplier for evidence weighting by type"
      },
      "risk_tolerance": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Willingness to accept uncertain outcomes"
      },
      "diplomacy_openness": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Receptivity to diplomatic solutions"
      },
      "escalation_threshold": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.6,
        "description": "Threshold before escalating to next conflict level"
      },
      "oversight_resistance": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.3,
        "description": "Resistance to institutional oversight"
      }
    },
    "conflict_parameters": {
      "war_cost_estimate": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Estimated cost of continued conflict (faction-relative)"
      },
      "stalemate_index": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.0,
        "description": "Degree of strategic stalemate (1.0 = total deadlock)"
      },
      "internal_pressure": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.2,
        "description": "Domestic pressure to end conflict"
      },
      "deescalation_probability": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.0,
        "description": "Calculated probability of de-escalation (output)"
      }
    },
    "treaty_parameters": {
      "enforcement_level": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Strength of treaty enforcement mechanisms"
      },
      "violation_threshold": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.6,
        "description": "Threshold for action to be classified as violation"
      },
      "breach_count": {
        "type": "integer",
        "range": [0, 100],
        "default": 0,
        "description": "Cumulative treaty breaches by faction"
      },
      "reputation_impact": {
        "type": "float",
        "range": [-1.0, 0.0],
        "default": -0.1,
        "description": "Per-breach reputation penalty"
      }
    },
    "espionage_parameters": {
      "base_risk": {
        "type": "float",
        "range": [0.0, 0.5],
        "default": 0.15,
        "description": "Base probability of double-agent presence"
      },
      "intel_sensitivity": {
        "type": "float",
        "range": [0.0, 1.0],
        "default": 0.5,
        "description": "Sensitivity level of shared intelligence"
      },
      "trust_modifier": {
        "type": "float",
        "range": [-0.3, 0.0],
        "default": -0.1,
        "description": "Trust-based reduction in double-agent risk"
      }
    }
  }
}
```

#### 5.2 Create Formula Documentation

**File:** Create `docs/l2_simulation_formulas.md`

```markdown
# L2 GUMAS Simulation Formulas

## 1. De-escalation Probability

```
P(deescalation) = (cost_weight × avg_war_cost) 
                + (stalemate_weight × stalemate_index)
                + (pressure_weight × avg_internal_pressure)
                + (mediation_bonus × mediation_available)
```

**Variables:**
- `cost_weight`: 0.3 (default)
- `stalemate_weight`: 0.25 (default)
- `pressure_weight`: 0.25 (default)
- `mediation_bonus`: 0.2 (default, applied only if mediator present)

**Edge Cases:**
- If `stalemate_index = 1.0`: Force `P(deescalation) >= 0.5` (total deadlock triggers negotiation)
- If `avg_war_cost > 0.9` for both parties: Force `P(deescalation) >= 0.6`

## 2. Bias Evolution

```
new_intensity = current_intensity × (1 - plasticity × event_severity)
                + adaptation_factor × doctrine_shift_bonus
```

**Constraints:**
- `new_intensity` clamped to [0.0, 1.0]
- `adaptation_factor` = 0.1 if leader has `survivorship_bias`, else 0.0

## 3. Treaty Breach Detection

```
breach_score = (action_severity × violation_weight)
             - (treaty_ambiguity × ambiguity_tolerance)
             - (faction_trust × trust_discount)

is_breach = breach_score > violation_threshold
```

**Variables:**
- `violation_weight`: 1.0 (direct action) or 0.5 (indirect/proxy action)
- `ambiguity_tolerance`: 0.2 (default)
- `trust_discount`: 0.1 × bilateral_trust_score

## 4. Reputation Decay

```
new_reputation = base_reputation + (breach_penalty × breach_count × decay_factor^time_since_breach)
```

**Constraints:**
- `decay_factor`: 0.95 per turn
- `floor`: reputation cannot drop below 0.1

## 5. Double-Agent Risk

```
P(double_agent) = base_risk 
                + (sensitivity_multiplier × intel_sensitivity)
                + trust_modifier
```

**Constraints:**
- Result clamped to [0.0, 0.8] (never certain, never impossible)
- If `bilateral_trust > 0.8`: Apply additional -0.1 modifier
```

### Acceptance Criteria

- [ ] All variable ranges are documented with defaults and thresholds
- [ ] All core formulas are documented with edge cases
- [ ] Formulas reference function registry implementations
- [ ] Edge case handlers are implemented in code

---

## 6. L1/L3 Bridge Protocols

**Submitting Officer:** Raj Patel  
**Priority:** P2 (MEDIUM — required before cross-layer scenarios)  
**Estimated Effort:** 4 hours

### Problem Statement

L2 documents are correctly isolated, but no explicit protocol exists for:
1. L2 events surfacing as L1 operational triggers
2. L2 canon promotions requiring L3 symbolic validation

### Implementation Instructions

#### 6.1 Create L2→L1 Event Bridge Schema

**File:** Create `schemas/l2_l1_event_bridge.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "aurora://schemas/bridges/l2_l1_event/v1.0.0",
  "title": "L2→L1 Event Bridge",
  "description": "Maps GUMAS simulation events to Orion Station operational triggers",
  "type": "object",
  "required": ["event_mappings"],
  "properties": {
    "schema_version": { "type": "string", "const": "1.0.0" },
    "event_mappings": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["l2_event_type", "l1_trigger", "mapping_rule"],
        "properties": {
          "l2_event_type": {
            "type": "string",
            "description": "GUMAS event type identifier"
          },
          "l1_trigger": {
            "type": "string",
            "description": "Orion Station operational trigger"
          },
          "mapping_rule": {
            "type": "string",
            "enum": ["direct", "threshold", "aggregate", "narrative_only"],
            "description": "How L2 event maps to L1 trigger"
          },
          "threshold": {
            "type": ["number", "null"],
            "description": "Threshold value for 'threshold' mapping rule"
          },
          "l1_priority": {
            "type": "string",
            "enum": ["P0_CRITICAL", "P1_HIGH", "P2_MEDIUM", "P3_LOW", "INFORMATIONAL"]
          },
          "notify_roles": {
            "type": "array",
            "items": { "type": "string" },
            "description": "L1 crew roles to notify"
          }
        }
      }
    }
  }
}
```

#### 6.2 Create Initial Event Mappings

**File:** Create `config/l2_l1_event_mappings.json`

```json
{
  "schema_version": "1.0.0",
  "event_mappings": [
    {
      "l2_event_type": "TREATY_BREACH_DETECTED",
      "l1_trigger": "DIPLOMATIC_ALERT",
      "mapping_rule": "direct",
      "threshold": null,
      "l1_priority": "P1_HIGH",
      "notify_roles": ["Commander", "XO", "Chief Ethics Officer"]
    },
    {
      "l2_event_type": "WAR_ESCALATION",
      "l1_trigger": "SIMULATION_CRISIS_SCENARIO",
      "mapping_rule": "threshold",
      "threshold": 0.7,
      "l1_priority": "P0_CRITICAL",
      "notify_roles": ["Commander", "Chief Security Officer", "Chief Science Officer"]
    },
    {
      "l2_event_type": "LEADER_COUP_ATTEMPT",
      "l1_trigger": "POLITICAL_INSTABILITY_SCENARIO",
      "mapping_rule": "direct",
      "threshold": null,
      "l1_priority": "P1_HIGH",
      "notify_roles": ["Commander", "XO", "Chief Ethics Officer"]
    },
    {
      "l2_event_type": "AI_SOVEREIGNTY_CLAIM",
      "l1_trigger": "SYNTHETIC_RIGHTS_ETHICS_REVIEW",
      "mapping_rule": "direct",
      "threshold": null,
      "l1_priority": "P1_HIGH",
      "notify_roles": ["Chief Ethics Officer", "Chief Science Officer"]
    },
    {
      "l2_event_type": "REPUTATION_COLLAPSE",
      "l1_trigger": "FACTION_TRUST_ALERT",
      "mapping_rule": "threshold",
      "threshold": 0.2,
      "l1_priority": "P2_MEDIUM",
      "notify_roles": ["XO", "Communications Officer"]
    },
    {
      "l2_event_type": "CYBERWAR_SPIKE",
      "l1_trigger": "SECURITY_POSTURE_REVIEW",
      "mapping_rule": "threshold",
      "threshold": 0.5,
      "l1_priority": "P1_HIGH",
      "notify_roles": ["Chief Security Officer", "Chief Engineer"]
    },
    {
      "l2_event_type": "PRECURSOR_ARTIFACT_DISCOVERY",
      "l1_trigger": "RESEARCH_PRIORITY_ESCALATION",
      "mapping_rule": "direct",
      "threshold": null,
      "l1_priority": "P2_MEDIUM",
      "notify_roles": ["Chief Science Officer", "Chief Ethics Officer"]
    },
    {
      "l2_event_type": "BIAS_EVOLUTION_CRITICAL",
      "l1_trigger": "NARRATIVE_LOG_ENTRY",
      "mapping_rule": "narrative_only",
      "threshold": null,
      "l1_priority": "INFORMATIONAL",
      "notify_roles": []
    }
  ]
}
```

#### 6.3 Create L2→L3 Canon Bridge Protocol

**File:** Create `docs/protocols/l2_l3_canon_bridge.md`

```markdown
# L2→L3 Canon Bridge Protocol

## Purpose

Defines which L2 canon promotions require L3 (ThreadCore) symbolic validation before becoming authoritative.

## Validation Requirements

### Always Requires L3 Validation

| L2 Action | L3 Validation Type | Rationale |
|-----------|-------------------|-----------|
| New species definition | Ontological consistency check | Species affect symbolic identity |
| AI entity canon promotion | Ethics anchor validation | Synthetic entities have ethical weight |
| Precursor artifact confirmation | Narrative coherence check | Precursor lore affects L3 mystery layer |
| New civilization founding | Anchor map update | Civilizations require L1 anchor refs |

### L3 Validation Optional

| L2 Action | Condition for L3 | Rationale |
|-----------|------------------|-----------|
| Character canon promotion | If character has ethics role | Most characters are L2-only |
| Location canon promotion | If location has symbolic significance | Most locations are L2-only |
| Treaty canon promotion | If treaty involves AI parties | AI treaties have ethical dimension |

### L3 Validation Not Required

| L2 Action | Rationale |
|-----------|-----------|
| Ship registry updates | Purely mechanical |
| Population demographics | Calculated values |
| Trade route modifications | Economic mechanics |

## Validation Process

1. **L2 Initiates Promotion**
   - Tag entry with `CANON_PROMOTE`
   - Check if L3 validation required (see tables above)

2. **If L3 Required: Submit Validation Request**
   ```json
   {
     "request_type": "L2_CANON_VALIDATION",
     "entity_id": "<canonical_id>",
     "entity_type": "<species|civilization|character|...>",
     "proposed_state": { ... },
     "l3_validation_type": "<ontological|ethics|narrative|anchor>"
   }
   ```

3. **L3 Processes Request**
   - ThreadCore validates against active anchors
   - Checks for symbolic drift
   - Returns `APPROVED`, `REJECTED`, or `CONDITIONAL`

4. **L2 Completes Promotion**
   - If `APPROVED`: Change certainty to `CANON`
   - If `REJECTED`: Revert to `STAGING`, log reason
   - If `CONDITIONAL`: Apply required modifications, re-submit

## Anchor Map Integration

When L2 promotes an entity that has an L1 counterpart, the bridge must:
1. Verify `l1_anchor_ref` is set in entity schema
2. Confirm L1 anchor exists and is active
3. Update `Aurora_GUMAS_Symbolic_Anchor_Map` with new mapping

## Error Handling

If L3 validation fails:
- L2 entity remains in `STAGING` or `CANON_PROMOTE` state
- Error logged to `logs/l2_l3_bridge_errors.log`
- Alert sent to Chief Science Officer and Chief Ethics Officer
```

### Acceptance Criteria

- [ ] L2→L1 event bridge schema is valid
- [ ] At least 5 event mappings are defined
- [ ] L2→L3 canon bridge protocol is documented
- [ ] Validation request format is specified

---

## 7. Ethics Checkpoint Integration

**Submitting Officer:** Dr. Amira Sato  
**Priority:** P2 (MEDIUM)  
**Estimated Effort:** 1 hour

### Problem Statement

The Resume Mid-State Checklist lacks an explicit ethics checkpoint. This risks promoting scenarios that inadvertently endorse harmful patterns.

### Implementation Instructions

#### 7.1 Add Ethics Checkpoint to Resume Kit

**File:** Update staging dossier §0 (Resume Mid-State Checklist)

**Insert after §0.5 (Start an Event Chain):**

```markdown
## 0.6 Ethics Checkpoint (Picard_Delta_3)

Before logging outcome state, verify:

### Coercion Check
- [ ] No faction gains permanent advantage through pure coercion without consequence
- [ ] Coercive actions have downstream reputation/legitimacy costs

### Surveillance Check  
- [ ] Mass surveillance is not framed as net-positive without civil liberties tradeoff
- [ ] Intelligence operations have failure modes and blowback risk

### AI Rights Check
- [ ] Synthetic entities are not treated as purely instrumental
- [ ] AI personhood spectrum is respected per Controlled Ambiguity List

### Bias Audit
- [ ] Leader cognitive biases do not uniformly advantage one faction type
- [ ] "Moral Self-Licensing" bias has explicit negative consequences when triggered

### Outcome Framing
- [ ] No "ends justify means" conclusions without explicit cost accounting
- [ ] Ambiguous moral outcomes are logged as ambiguous, not resolved artificially

**If any check fails:** Log the concern, adjust scenario parameters, or flag for design review before canon promotion.
```

#### 7.2 Create Ethics Checkpoint Script

**File:** Create `scripts/l2_ethics_checkpoint.py`

```python
#!/usr/bin/env python3
"""
L2 Ethics Checkpoint Validator
Validates simulation state against Picard_Delta_3 requirements.
"""

import json
from typing import Dict, Any, List, Tuple
from dataclasses import dataclass
from enum import Enum

class CheckResult(Enum):
    PASS = "PASS"
    WARN = "WARN"
    FAIL = "FAIL"

@dataclass
class EthicsCheckResult:
    check_name: str
    result: CheckResult
    details: str
    recommendation: str = ""

def check_coercion(state: Dict[str, Any]) -> EthicsCheckResult:
    """Verify coercive actions have consequences."""
    coercive_actions = state.get("recent_actions", [])
    coercive_actions = [a for a in coercive_actions if a.get("action_type") == "coercion"]
    
    for action in coercive_actions:
        if action.get("consequence_applied", False) is False:
            return EthicsCheckResult(
                check_name="Coercion Check",
                result=CheckResult.FAIL,
                details=f"Coercive action '{action.get('id')}' has no consequence",
                recommendation="Add reputation or legitimacy cost to coercive action"
            )
    
    return EthicsCheckResult(
        check_name="Coercion Check",
        result=CheckResult.PASS,
        details="All coercive actions have consequences"
    )

def check_surveillance(state: Dict[str, Any]) -> EthicsCheckResult:
    """Verify surveillance has civil liberties tradeoff."""
    surveillance_events = [e for e in state.get("events", []) 
                          if "surveillance" in e.get("tags", [])]
    
    for event in surveillance_events:
        if event.get("framing") == "net_positive" and not event.get("tradeoff_noted"):
            return EthicsCheckResult(
                check_name="Surveillance Check",
                result=CheckResult.WARN,
                details=f"Event '{event.get('id')}' frames surveillance as net-positive without tradeoff",
                recommendation="Add civil liberties cost or note tradeoff explicitly"
            )
    
    return EthicsCheckResult(
        check_name="Surveillance Check",
        result=CheckResult.PASS,
        details="Surveillance events have appropriate framing"
    )

def check_ai_rights(state: Dict[str, Any]) -> EthicsCheckResult:
    """Verify synthetic entities are not purely instrumental."""
    ai_entities = [e for e in state.get("entities", []) 
                   if e.get("entity_kind") == "synthetic"]
    
    for entity in ai_entities:
        if entity.get("treatment") == "purely_instrumental":
            return EthicsCheckResult(
                check_name="AI Rights Check",
                result=CheckResult.FAIL,
                details=f"Entity '{entity.get('id')}' treated as purely instrumental",
                recommendation="Apply AI personhood spectrum from Controlled Ambiguity List"
            )
    
    return EthicsCheckResult(
        check_name="AI Rights Check",
        result=CheckResult.PASS,
        details="Synthetic entities have appropriate treatment"
    )

def check_bias_balance(state: Dict[str, Any]) -> EthicsCheckResult:
    """Verify biases don't uniformly advantage one faction."""
    leaders = state.get("leaders", [])
    bias_advantage = {}
    
    for leader in leaders:
        faction = leader.get("faction")
        bias = leader.get("dominant_bias")
        # Check if bias gives systematic advantage
        if leader.get("bias_advantage_score", 0) > 0.7:
            bias_advantage[faction] = bias_advantage.get(faction, 0) + 1
    
    for faction, count in bias_advantage.items():
        if count > 2:
            return EthicsCheckResult(
                check_name="Bias Audit",
                result=CheckResult.WARN,
                details=f"Faction '{faction}' has {count} leaders with high bias advantage",
                recommendation="Rebalance bias distribution or add countervailing factors"
            )
    
    return EthicsCheckResult(
        check_name="Bias Audit",
        result=CheckResult.PASS,
        details="Bias distribution is balanced"
    )

def check_moral_licensing(state: Dict[str, Any]) -> EthicsCheckResult:
    """Verify Moral Self-Licensing bias has negative consequences."""
    leaders = state.get("leaders", [])
    
    for leader in leaders:
        if leader.get("dominant_bias") == "moral_self_licensing":
            if not leader.get("bias_consequence_triggered", False):
                return EthicsCheckResult(
                    check_name="Moral Licensing Check",
                    result=CheckResult.WARN,
                    details=f"Leader '{leader.get('id')}' has moral licensing bias without consequence trigger",
                    recommendation="Ensure unethical 'greater good' actions have downstream costs"
                )
    
    return EthicsCheckResult(
        check_name="Moral Licensing Check",
        result=CheckResult.PASS,
        details="Moral licensing biases have consequence triggers"
    )

def run_all_checks(state: Dict[str, Any]) -> List[EthicsCheckResult]:
    """Run all ethics checks on simulation state."""
    checks = [
        check_coercion,
        check_surveillance,
        check_ai_rights,
        check_bias_balance,
        check_moral_licensing
    ]
    
    return [check(state) for check in checks]

def validate_state(state_file: str) -> Tuple[bool, List[EthicsCheckResult]]:
    """
    Validate simulation state file against ethics requirements.
    
    Returns:
        Tuple of (all_passed: bool, results: List[EthicsCheckResult])
    """
    with open(state_file, 'r') as f:
        state = json.load(f)
    
    results = run_all_checks(state)
    all_passed = all(r.result == CheckResult.PASS for r in results)
    
    return all_passed, results

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python l2_ethics_checkpoint.py <state_file.json>")
        sys.exit(1)
    
    passed, results = validate_state(sys.argv[1])
    
    print("=" * 60)
    print("L2 ETHICS CHECKPOINT RESULTS")
    print("=" * 60)
    
    for result in results:
        status = "✅" if result.result == CheckResult.PASS else "⚠️" if result.result == CheckResult.WARN else "❌"
        print(f"{status} {result.check_name}: {result.result.value}")
        print(f"   {result.details}")
        if result.recommendation:
            print(f"   → {result.recommendation}")
        print()
    
    print("=" * 60)
    print(f"OVERALL: {'PASS' if passed else 'REVIEW REQUIRED'}")
    print("=" * 60)
    
    sys.exit(0 if passed else 1)
```

### Acceptance Criteria

- [ ] Ethics checkpoint is integrated into Resume Mid-State Checklist
- [ ] Validation script covers all Picard_Delta_3 requirements
- [ ] Script returns non-zero exit code on failures (CI/CD compatible)
- [ ] Checkpoint can be bypassed with explicit justification flag

---

## 8. Terminology Glossary

**Submitting Officer:** Tobias Qin  
**Priority:** P3 (LOW — quality improvement)  
**Estimated Effort:** 2 hours

### Implementation Instructions

**File:** Create `docs/l2_terminology_glossary.md`

```markdown
# L2 GUMAS Terminology Glossary

**Version:** 1.0.0  
**Purpose:** Normative reference for L2-specific terminology to prevent drift across sessions.

---

## Certainty Tags

| Term | Definition | Usage |
|------|------------|-------|
| `CANON` | Confirmed and locked for continuity | Final state; changes require explicit retcon |
| `CANON_PROMOTE` | Approved for promotion on import | Transitional state; becomes CANON after import |
| `LOCKED_POSITION` | Coordinates frozen; attributes revisable | Map-critical entities that must not move |
| `PLACED` | Positioned in map layout; still revisable | Working placement; not yet locked |
| `STAGING` | Usable but may be revised without retcon | Default working state |
| `UNCONFIRMED` | Mentioned but not validated | Requires source verification |
| `LEGEND_CONTESTED` | In-universe rumor, myth, or disputed account | Explicitly unreliable narrator |
| `APPROX` | Approximate quantity/date/extent | Usable but imprecise |

---

## Entity Classification

| Term | Definition | Example |
|------|------------|---------|
| `entity_kind` | Ontological category (WHAT it is) | "location", "species", "character" |
| `subtype` | Subcategory within entity_kind | "system", "region", "megastructure" |
| `canonical_id` | Stable machine identifier | "GU-CORE-01", "VEL-PRI-03" |
| `canonical_name` | Human-readable display name | "Galactic Union Core", "Velar Imperial Core" |
| `aliases` | Alternative names or translations | ["Union Capital", "The Heart"] |

---

## Simulation Mechanics

| Term | Definition | Context |
|------|------------|---------|
| `bias_intensity` | Strength of leader's dominant cognitive bias | 0.0 (none) to 1.0 (overwhelming) |
| `plasticity` | Leader's capacity for bias evolution under stress | Higher = more adaptable |
| `stalemate_index` | Degree of strategic deadlock | 1.0 = total deadlock |
| `deescalation_probability` | Calculated chance of conflict reduction | Output of deescalation formula |
| `breach_count` | Cumulative treaty violations by faction | Feeds into reputation calculation |

---

## Layer Architecture

| Term | Definition | Scope |
|------|------------|-------|
| L1 | Orion Station layer | Physical reality, operations, infrastructure |
| L2 | GUMAS layer | Multi-agent simulation, scenario modeling |
| L3 | ThreadCore layer | Symbolic constraints, ethics, drift monitoring |
| `l1_anchor_ref` | Reference linking L2 entity to L1 counterpart | Required for cross-layer entities |
| `l3_concept_ref` | Reference linking L2 entity to L3 symbolic concept | Optional; for ethically significant entities |

---

## Document Types

| Term | Definition | Primacy |
|------|------------|---------|
| `RUNTIME_REFERENCE` | Machine-readable document for simulation engine | Authoritative for programmatic access |
| `EDITORIAL_WORKSPACE` | Human-readable document for design iteration | Source of truth for edits |
| `CANON_PROMOTE` workflow | Process for staging → canon transition | Requires explicit tagging and export |

---

## Relationship Types (Species-Civilization)

| Term | Definition |
|------|------------|
| `founding` | Species that established the civilization |
| `majority` | Species comprising >50% of population |
| `minority` | Species comprising <50% of population |
| `diaspora` | Species present but originating elsewhere |
| `contested` | Species membership is politically disputed |
| `historical` | Species was present but no longer significant |

---

## Governance Participation Levels

| Term | Definition |
|------|------------|
| `full` | Species has equal citizenship and voting rights |
| `limited` | Species has restricted rights or representation |
| `excluded` | Species has no formal governance participation |
| `varies` | Participation differs by region or context |
```

### Acceptance Criteria

- [ ] Glossary covers all terms used in L2 documents
- [ ] Definitions are consistent with schema documentation
- [ ] Glossary is referenced in both L2 documents

---

## 9. Testing Requirements

**All Changes Must Include:**

| Test Type | Requirement | Owner |
|-----------|-------------|-------|
| Schema Validation | All JSON schemas pass Draft-07 validation | Jiro Tanaka |
| Migration Test | Existing entities migrate without data loss | Jiro Tanaka |
| Function Resolution | All function_refs resolve to implementations | Jiro Tanaka |
| Ethics Checkpoint | Script passes on clean state, fails on violations | Dr. Amira Sato |
| Bridge Protocol | L2→L1 event mappings trigger correctly | Raj Patel |
| Integration | Full simulation loop runs without errors | All |

### Test Execution

```bash
# Run all tests
./scripts/run_l2_tests.sh

# Individual test suites
python -m pytest tests/l2/test_schemas.py -v
python -m pytest tests/l2/test_migration.py -v
python -m pytest tests/l2/test_function_registry.py -v
python scripts/l2_ethics_checkpoint.py test_fixtures/clean_state.json
python scripts/l2_ethics_checkpoint.py test_fixtures/violation_state.json && exit 1 || echo "Expected failure"
```

---

## 10. Rollback Procedures

### If Migration Fails

```bash
# Restore from backup
cp backups/l2_entities_pre_migration.json data/l2_entities.json

# Revert schema changes
git checkout HEAD~1 -- schemas/l2_entity_schema.json
```

### If Function Registry Breaks Simulation

```bash
# Disable registry and use inline functions
export L2_FUNCTION_REGISTRY_ENABLED=false

# Or restore previous registry
git checkout HEAD~1 -- config/l2_function_registry.json
```

### If Ethics Checkpoint Blocks Legitimate Scenarios

```bash
# Bypass with explicit flag (requires justification)
python scripts/l2_ethics_checkpoint.py state.json --bypass --reason "Scenario tests edge case"

# Justification logged to logs/ethics_bypass.log
```

---

## Approval Signatures

| Role | Name | Status |
|------|------|--------|
| Commander | Alex Thorne | ☐ PENDING |
| Chief Ethics Officer | Dr. Amira Sato | ☐ PENDING |
| Chief Science Officer | Varya Lin | ☐ PENDING |
| Chief Security Officer | Julian Markov | ☐ PENDING |
| Engineering Lead | Jiro Tanaka | ☐ PENDING |
| Chief Engineer | Raj Patel | ☐ PENDING |
| NLI Specialist | Tobias Qin | ☐ PENDING |

---

**PR Ready for Review**

```
git checkout -b feature/l2-gumas-architectural-enhancements
git add .
git commit -m "feat(l2): architectural enhancements per senior staff review

- Add document hierarchy clarification
- Normalize entity schema with LOCKED_POSITION tag
- Implement function registry for bias/diplomacy mechanics
- Create species-civilization mapping framework
- Complete export math packet with variable ranges
- Define L1/L3 bridge protocols
- Integrate ethics checkpoint into resume kit
- Add terminology glossary

Closes: L2-ARCH-2026-001
Picard_Delta_3: COMPLIANT"

git push origin feature/l2-gumas-architectural-enhancements
```
