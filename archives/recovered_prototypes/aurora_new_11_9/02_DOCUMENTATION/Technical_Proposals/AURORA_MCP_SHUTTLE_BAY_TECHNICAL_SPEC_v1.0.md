# Aurora MCP Shuttle Bay Integration
## Technical Specification v1.0

**Document:** `AURORA_MCP_SHUTTLE_BAY_TECHNICAL_SPEC_v1.0`  
**Companion Document:** `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md`  
**Status:** Reference Design Draft  
**Date:** 2025-11-29  
**Author:** Aurora Platform Development  
**Classification:** Internal Technical Specification

---

> **Alignment note (2026-03-09):** The current repo-grounded source of truth
> for implemented Shuttle Bay behavior is
> `Aurora_Sim_Architecture/aurora-cloudbank-symbolic-main/docs/MCP_SHUTTLE_BAY_CANONICAL_ARCHITECTURE.md`.
> This document describes a proposed mission-controller architecture and
> proposed deliverables. It should not be read as evidence that the listed
> files, personnel systems, drone systems, or shuttle-to-tool mappings already
> exist in the current repo runtime.

## Document Relationship

This Technical Specification is the **proposed implementation companion** to
`AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md`.

| Document | Purpose | Audience |
|----------|---------|----------|
| **Proposal (v1.0)** | Architecture overview, rationale, roadmap | Stakeholders, reviewers, project leads |
| **Technical Spec (v1.0)** | Proposed implementation details, code, algorithms, data | Engineers, integrators, maintainers |

Read the canonical architecture note first for current implemented behavior,
then read the Proposal for conceptual direction, then use this spec as a design
reference for future implementation work.

---

## Table of Contents

1. [File Manifest](#1-file-manifest)
2. [Core Data Structures](#2-core-data-structures)
3. [Authorization System](#3-authorization-system)
4. [Drone Dispatch System](#4-drone-dispatch-system)
5. [Crew Assignment Engine](#5-crew-assignment-engine)
6. [Mission Controller](#6-mission-controller)
7. [Personnel Registry](#7-personnel-registry)
8. [Complete Crew Roster](#8-complete-crew-roster)
9. [Certification Matrices](#9-certification-matrices)
10. [MCP Server Expertise Matrix](#10-mcp-server-expertise-matrix)
11. [Example Mission Flows](#11-example-mission-flows)
12. [Integration Code](#12-integration-code)

---

## 1. File Manifest

This section describes proposed Shuttle Bay deliverables, not the current repo
inventory.

### 1.1 Proposed Deliverable Files

```
aurora_mcp_shuttle_bay/
├── AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md      # Companion proposal
├── AURORA_MCP_SHUTTLE_BAY_TECHNICAL_SPEC_v1.0.md # This document
├── staff_registry_expansion.json                 # 32 new personnel (JSON)
├── hr_module_mcp_personnel.py                    # HR Module integration (Python)
├── docs/
│   └── EXPANDED_CREW_ROSTER.md                   # Roster documentation
└── src/
    └── orchestration/
        ├── authorization.py                      # Authorization chain
        ├── drone_dispatch.py                     # Drone dispatch logic
        ├── crew_assignment_v2.py                 # Crew assignment engine
        ├── crew_roster_expanded.py               # Full roster data
        └── mission_controller.py                 # Mission orchestration
```

### 1.2 Proposed Repository Integration Points

| File | Merges With | Action |
|------|-------------|--------|
| `staff_registry_expansion.json` | `staff_registry.json` | Merge `human_staff` entries |
| `hr_module_mcp_personnel.py` | `aurora_hr_module_advanced_v3.py` | Import and call `register_mcp_personnel()` |
| `authorization.py` | New file | Add to `src/orchestration/` |
| `drone_dispatch.py` | New file | Add to `src/orchestration/` |
| `crew_assignment_v2.py` | New file | Add to `src/orchestration/` |
| `mission_controller.py` | New file | Add to `src/orchestration/` |

---

## 2. Core Data Structures

### 2.1 Enumerations

```python
from enum import Enum

class ToolDomain(Enum):
    """MCP tool operation domains mapped to shuttle assignments."""
    SEARCH_DISCOVERY = "search_discovery"           # ORS-01 Helios
    DATA_EXTRACTION = "data_extraction"             # ORS-02 Liora
    CODE_OPERATIONS = "code_operations"             # ORS-03 Archimedes
    WRITE_OPERATIONS = "write_operations"           # ORS-03 Archimedes
    DESTRUCTIVE_OPERATIONS = "destructive_operations"  # ORS-03 + Ethics
    COMMUNICATION = "communication"                 # ORS-05 Lacewing
    SECURITY_SENSITIVE = "security_sensitive"       # Requires Security review
    EMERGENCY = "emergency"                         # ORS-04 Pioneer
    MCP_PROTOCOL = "mcp_protocol"                   # Protocol-level operations
    QUANTUM_TRANSPORT = "quantum_transport"         # ORD-4 Wisp operations
    BACKUP_RECOVERY = "backup_recovery"             # Pre-destructive snapshots
    EXTERNAL_API = "external_api"                   # Third-party integrations
    REAL_TIME_MONITORING = "real_time_monitoring"   # Live telemetry
    DATA_PIPELINE = "data_pipeline"                 # ETL, transformation
    SHUTTLE_OPERATIONS = "shuttle_operations"       # Fleet management
    DRONE_OPERATIONS = "drone_operations"           # Drone coordination
    FORENSICS = "forensics"                         # Post-incident analysis
    COMPLIANCE = "compliance"                       # Regulatory operations


class ClearanceLevel(Enum):
    """Security clearance levels for personnel and operations."""
    L1_GENERAL = 1
    L2_OPERATIONAL = 2
    L3_SENSITIVE = 3
    L4_SECURITY = 4
    L5_COMMAND = 5


class AuthorizationLevel(Enum):
    """Authorization levels mapped to risk thresholds."""
    AUTOMATIC = "automatic"           # Risk 0.0-0.2
    EXECUTIVE = "executive"           # Risk 0.2-0.4
    DIVISION_LEAD = "division_lead"   # Risk 0.4-0.6
    SECURITY_REVIEW = "security"      # Risk 0.6+ or SECURITY_SENSITIVE
    ETHICS_REVIEW = "ethics"          # DESTRUCTIVE operations
    DUAL_REVIEW = "dual"              # Risk 0.6+ AND DESTRUCTIVE
    COMMAND = "command"               # Risk 0.8+ or EMERGENCY


class MissionStatus(Enum):
    """Mission lifecycle states."""
    PENDING = "pending"
    AUTHORIZED = "authorized"
    DENIED = "denied"
    CREW_ASSIGNED = "crew_assigned"
    PRE_FLIGHT = "pre_flight"
    IN_PROGRESS = "in_progress"
    POST_FLIGHT = "post_flight"
    COMPLETED = "completed"
    FAILED = "failed"
    ABORTED = "aborted"


class DroneType(Enum):
    """Drone designations and functions."""
    GAMMA_SWARM = "ORD-1"      # Sanitization
    DELTA_SCOUT = "ORD-2"      # Pre-flight reconnaissance
    SHADOWFAX = "ORD-3"        # Post-flight inspection
    WISP = "ORD-4"             # Secure quantum transport


class ShuttleRegistry(Enum):
    """Shuttle designations and primary domains."""
    HELIOS = "ORS-01"          # Search & Discovery
    LIORA = "ORS-02"           # Data Extraction
    ARCHIMEDES = "ORS-03"      # Write & Construction
    PIONEER = "ORS-04"         # Emergency Operations
    LACEWING = "ORS-05"        # Communication


class MCPServerType(Enum):
    """MCP server types for expertise tracking."""
    GITHUB = "github"
    FILESYSTEM = "filesystem"
    SLACK = "slack"
    POSTGRES = "postgres"
    PUPPETEER = "puppeteer"
    BRAVE_SEARCH = "brave_search"
    MEMORY = "memory"
    SEQUENTIAL_THINKING = "sequential_thinking"
    CUSTOM = "custom"
```

### 2.2 Core Data Classes

```python
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime

@dataclass
class MCPToolCall:
    """Represents an incoming MCP tool invocation."""
    tool_name: str
    parameters: Dict[str, Any]
    source: str                          # Requesting entity
    timestamp: datetime = field(default_factory=datetime.utcnow)
    session_id: Optional[str] = None
    
    # Computed fields (populated during processing)
    tool_domain: Optional[ToolDomain] = None
    mcp_server: Optional[MCPServerType] = None
    base_risk: float = 0.0
    computed_risk: float = 0.0
    is_destructive: bool = False
    is_external: bool = False


@dataclass
class Mission:
    """A complete MCP mission lifecycle container."""
    id: str
    tool_call: MCPToolCall
    status: MissionStatus = MissionStatus.PENDING
    
    # Authorization
    authorization_level: Optional[AuthorizationLevel] = None
    authorized_by: Optional[str] = None
    authorization_conditions: List[str] = field(default_factory=list)
    authorization_timestamp: Optional[datetime] = None
    
    # Assignment
    shuttle: Optional[ShuttleRegistry] = None
    pilot: Optional[str] = None
    specialists: List[str] = field(default_factory=list)
    ethics_observer: Optional[str] = None
    security_officer: Optional[str] = None
    mcp_specialist: Optional[str] = None
    drone_operators: List[str] = field(default_factory=list)
    
    # Drones
    pre_flight_drones: List[DroneType] = field(default_factory=list)
    post_flight_drones: List[DroneType] = field(default_factory=list)
    
    # Execution
    pre_flight_results: Dict[str, Any] = field(default_factory=dict)
    execution_result: Optional[Any] = None
    post_flight_results: Dict[str, Any] = field(default_factory=dict)
    
    # Telemetry
    dlp_tag: Optional[str] = None
    flight_recorder_id: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Scores
    collaboration_score: float = 0.0
    expertise_score: float = 0.0


@dataclass 
class CrewAssignment:
    """Result of crew assignment process."""
    mission_id: str
    pilot: str
    specialists: List[str]
    ethics_observer: Optional[str]
    security_officer: Optional[str]
    mcp_specialist: Optional[str]
    drone_operators: List[str]
    shuttle: ShuttleRegistry
    assigned_by: str
    timestamp: datetime
    assignment_rationale: Dict[str, str]
    collaboration_score: float
    total_expertise_score: float


@dataclass
class DroneDispatchResult:
    """Result of drone dispatch operations."""
    drone_type: DroneType
    operator: str
    target: str
    dispatch_time: datetime
    status: str                          # "deployed", "completed", "failed"
    findings: Dict[str, Any] = field(default_factory=dict)
    threat_score: float = 0.0
    contamination_detected: bool = False
    recommendations: List[str] = field(default_factory=list)
```

### 2.3 Tool-to-Domain Mapping

```python
TOOL_DOMAIN_MAP: Dict[str, ToolDomain] = {
    # Search & Discovery (Helios)
    "search_code": ToolDomain.SEARCH_DISCOVERY,
    "search_repositories": ToolDomain.SEARCH_DISCOVERY,
    "search_issues": ToolDomain.SEARCH_DISCOVERY,
    "search_users": ToolDomain.SEARCH_DISCOVERY,
    "brave_search": ToolDomain.SEARCH_DISCOVERY,
    "list_directory": ToolDomain.SEARCH_DISCOVERY,
    "get_directory_tree": ToolDomain.SEARCH_DISCOVERY,
    
    # Data Extraction (Liora)
    "get_file_contents": ToolDomain.DATA_EXTRACTION,
    "read_file": ToolDomain.DATA_EXTRACTION,
    "read_multiple_files": ToolDomain.DATA_EXTRACTION,
    "fetch_url": ToolDomain.DATA_EXTRACTION,
    "get_issue": ToolDomain.DATA_EXTRACTION,
    "get_pull_request": ToolDomain.DATA_EXTRACTION,
    "list_commits": ToolDomain.DATA_EXTRACTION,
    "query": ToolDomain.DATA_EXTRACTION,
    "select": ToolDomain.DATA_EXTRACTION,
    
    # Write Operations (Archimedes)
    "create_branch": ToolDomain.WRITE_OPERATIONS,
    "create_or_update_file": ToolDomain.WRITE_OPERATIONS,
    "push_files": ToolDomain.WRITE_OPERATIONS,
    "create_pull_request": ToolDomain.WRITE_OPERATIONS,
    "create_issue": ToolDomain.WRITE_OPERATIONS,
    "write_file": ToolDomain.WRITE_OPERATIONS,
    "edit_file": ToolDomain.WRITE_OPERATIONS,
    "insert": ToolDomain.WRITE_OPERATIONS,
    "update": ToolDomain.WRITE_OPERATIONS,
    
    # Destructive Operations (Archimedes + Ethics)
    "delete_file": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "delete_branch": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "merge_pull_request": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "close_issue": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "delete": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "drop_table": ToolDomain.DESTRUCTIVE_OPERATIONS,
    "truncate": ToolDomain.DESTRUCTIVE_OPERATIONS,
    
    # Communication (Lacewing)
    "add_issue_comment": ToolDomain.COMMUNICATION,
    "update_issue": ToolDomain.COMMUNICATION,
    "request_reviewers": ToolDomain.COMMUNICATION,
    "send_message": ToolDomain.COMMUNICATION,
    "post_message": ToolDomain.COMMUNICATION,
    
    # Special domains
    "fork_repository": ToolDomain.SECURITY_SENSITIVE,
    "update_pull_request_branch": ToolDomain.CODE_OPERATIONS,
    "screenshot": ToolDomain.DATA_EXTRACTION,
    "click": ToolDomain.EXTERNAL_API,
    "type": ToolDomain.EXTERNAL_API,
    "navigate": ToolDomain.EXTERNAL_API,
}

TOOL_MCP_SERVER_MAP: Dict[str, MCPServerType] = {
    # GitHub MCP Server
    "search_code": MCPServerType.GITHUB,
    "search_repositories": MCPServerType.GITHUB,
    "search_issues": MCPServerType.GITHUB,
    "get_file_contents": MCPServerType.GITHUB,
    "create_branch": MCPServerType.GITHUB,
    "create_or_update_file": MCPServerType.GITHUB,
    "push_files": MCPServerType.GITHUB,
    "create_pull_request": MCPServerType.GITHUB,
    "create_issue": MCPServerType.GITHUB,
    "add_issue_comment": MCPServerType.GITHUB,
    "fork_repository": MCPServerType.GITHUB,
    "get_issue": MCPServerType.GITHUB,
    "get_pull_request": MCPServerType.GITHUB,
    "list_commits": MCPServerType.GITHUB,
    "merge_pull_request": MCPServerType.GITHUB,
    
    # Filesystem MCP Server
    "read_file": MCPServerType.FILESYSTEM,
    "read_multiple_files": MCPServerType.FILESYSTEM,
    "write_file": MCPServerType.FILESYSTEM,
    "edit_file": MCPServerType.FILESYSTEM,
    "list_directory": MCPServerType.FILESYSTEM,
    "get_directory_tree": MCPServerType.FILESYSTEM,
    "delete_file": MCPServerType.FILESYSTEM,
    
    # Postgres MCP Server
    "query": MCPServerType.POSTGRES,
    "select": MCPServerType.POSTGRES,
    "insert": MCPServerType.POSTGRES,
    "update": MCPServerType.POSTGRES,
    "delete": MCPServerType.POSTGRES,
    
    # Puppeteer MCP Server
    "fetch_url": MCPServerType.PUPPETEER,
    "screenshot": MCPServerType.PUPPETEER,
    "click": MCPServerType.PUPPETEER,
    "type": MCPServerType.PUPPETEER,
    "navigate": MCPServerType.PUPPETEER,
    
    # Brave Search MCP Server
    "brave_search": MCPServerType.BRAVE_SEARCH,
    
    # Slack MCP Server
    "send_message": MCPServerType.SLACK,
    "post_message": MCPServerType.SLACK,
    
    # Memory MCP Server
    "store_memory": MCPServerType.MEMORY,
    "retrieve_memory": MCPServerType.MEMORY,
    
    # Sequential Thinking MCP Server
    "think_step": MCPServerType.SEQUENTIAL_THINKING,
    "reason": MCPServerType.SEQUENTIAL_THINKING,
}
```

### 2.4 Shuttle-to-Domain Mapping

```python
SHUTTLE_DOMAIN_MAP: Dict[ToolDomain, ShuttleRegistry] = {
    ToolDomain.SEARCH_DISCOVERY: ShuttleRegistry.HELIOS,
    ToolDomain.DATA_EXTRACTION: ShuttleRegistry.LIORA,
    ToolDomain.CODE_OPERATIONS: ShuttleRegistry.ARCHIMEDES,
    ToolDomain.WRITE_OPERATIONS: ShuttleRegistry.ARCHIMEDES,
    ToolDomain.DESTRUCTIVE_OPERATIONS: ShuttleRegistry.ARCHIMEDES,
    ToolDomain.COMMUNICATION: ShuttleRegistry.LACEWING,
    ToolDomain.EMERGENCY: ShuttleRegistry.PIONEER,
    ToolDomain.BACKUP_RECOVERY: ShuttleRegistry.PIONEER,
    ToolDomain.SECURITY_SENSITIVE: ShuttleRegistry.ARCHIMEDES,
    ToolDomain.MCP_PROTOCOL: ShuttleRegistry.ARCHIMEDES,
    ToolDomain.QUANTUM_TRANSPORT: ShuttleRegistry.PIONEER,
    ToolDomain.EXTERNAL_API: ShuttleRegistry.LIORA,
    ToolDomain.REAL_TIME_MONITORING: ShuttleRegistry.HELIOS,
    ToolDomain.DATA_PIPELINE: ShuttleRegistry.LIORA,
    ToolDomain.FORENSICS: ShuttleRegistry.PIONEER,
    ToolDomain.COMPLIANCE: ShuttleRegistry.LACEWING,
}
```

---

## 3. Authorization System

### 3.1 Risk Assessment Algorithm

```python
# Base risk scores by tool category
BASE_RISK_SCORES: Dict[ToolDomain, float] = {
    ToolDomain.SEARCH_DISCOVERY: 0.1,
    ToolDomain.DATA_EXTRACTION: 0.2,
    ToolDomain.CODE_OPERATIONS: 0.3,
    ToolDomain.WRITE_OPERATIONS: 0.35,
    ToolDomain.COMMUNICATION: 0.25,
    ToolDomain.DESTRUCTIVE_OPERATIONS: 0.5,
    ToolDomain.SECURITY_SENSITIVE: 0.4,
    ToolDomain.EMERGENCY: 0.6,
    ToolDomain.MCP_PROTOCOL: 0.3,
    ToolDomain.QUANTUM_TRANSPORT: 0.4,
    ToolDomain.BACKUP_RECOVERY: 0.3,
    ToolDomain.EXTERNAL_API: 0.35,
    ToolDomain.REAL_TIME_MONITORING: 0.2,
    ToolDomain.DATA_PIPELINE: 0.25,
    ToolDomain.SHUTTLE_OPERATIONS: 0.3,
    ToolDomain.DRONE_OPERATIONS: 0.3,
    ToolDomain.FORENSICS: 0.4,
    ToolDomain.COMPLIANCE: 0.3,
}

# Trusted domains that reduce risk
TRUSTED_DOMAINS: List[str] = [
    "api.github.com",
    "github.com",
    "api.anthropic.com",
    "claude.ai",
    "localhost",
    "127.0.0.1",
]

def compute_risk_score(tool_call: MCPToolCall) -> float:
    """
    Compute final risk score for a tool call.
    
    Formula:
        risk = base_risk
             + 0.10 if external_destination
             + 0.10 if untrusted_source
             + 0.15 if destructive_operation
             + 0.10 if sensitive_data_involved
             - 0.05 if trusted_domain
    
    Clamped to [0.0, 1.0]
    """
    # Start with base risk for tool domain
    base = BASE_RISK_SCORES.get(tool_call.tool_domain, 0.3)
    
    risk = base
    
    # External destination modifier
    destination = tool_call.parameters.get("url", "") or \
                  tool_call.parameters.get("repo", "") or \
                  tool_call.parameters.get("owner", "")
    is_external = not any(d in destination for d in ["localhost", "127.0.0.1"])
    if is_external and destination:
        risk += 0.10
    
    # Untrusted source modifier
    is_trusted = any(domain in destination for domain in TRUSTED_DOMAINS)
    if not is_trusted and destination:
        risk += 0.10
    else:
        risk -= 0.05
    
    # Destructive operation modifier
    if tool_call.tool_domain == ToolDomain.DESTRUCTIVE_OPERATIONS:
        risk += 0.15
        tool_call.is_destructive = True
    
    # Sensitive data modifier (check for keywords in parameters)
    sensitive_keywords = ["password", "token", "secret", "key", "credential", "auth"]
    params_str = str(tool_call.parameters).lower()
    if any(kw in params_str for kw in sensitive_keywords):
        risk += 0.10
    
    # Store computed values
    tool_call.is_external = is_external
    tool_call.computed_risk = max(0.0, min(1.0, risk))
    
    return tool_call.computed_risk
```

### 3.2 Authorization Chain Implementation

```python
class AuthorizationChain:
    """
    Chain of command for MCP operation authorization.
    
    Authority Hierarchy:
        Commander Alex Thorne (L5) - COMMAND level
            ├── Maya Shepard (L5) - EXECUTIVE level (default approver)
            ├── Julian Markov (L4) - SECURITY_REVIEW
            └── Dr. Amira Sato (L4) - ETHICS_REVIEW
    """
    
    # Personnel registry
    AUTHORITIES = {
        "CMD-001": {
            "name": "Commander Alex Thorne",
            "clearance": ClearanceLevel.L5_COMMAND,
            "can_authorize": [AuthorizationLevel.COMMAND],
            "role": "Station Commander"
        },
        "CMD-002": {
            "name": "Lt. Commander Maya Shepard",
            "clearance": ClearanceLevel.L5_COMMAND,
            "can_authorize": [
                AuthorizationLevel.AUTOMATIC,
                AuthorizationLevel.EXECUTIVE,
                AuthorizationLevel.DIVISION_LEAD,
            ],
            "role": "Executive Officer"
        },
        "SEC-001": {
            "name": "Julian Markov",
            "clearance": ClearanceLevel.L4_SECURITY,
            "can_authorize": [AuthorizationLevel.SECURITY_REVIEW],
            "role": "Chief Security Officer"
        },
        "ETH-001": {
            "name": "Dr. Amira Sato",
            "clearance": ClearanceLevel.L4_SECURITY,
            "can_authorize": [AuthorizationLevel.ETHICS_REVIEW],
            "role": "Chief Ethics Officer"
        },
    }
    
    @staticmethod
    def determine_authorization_level(mission: Mission) -> AuthorizationLevel:
        """Determine required authorization level based on risk and domain."""
        risk = mission.tool_call.computed_risk
        domain = mission.tool_call.tool_domain
        is_destructive = mission.tool_call.is_destructive
        
        # COMMAND level: extreme risk or emergency
        if risk >= 0.8 or domain == ToolDomain.EMERGENCY:
            return AuthorizationLevel.COMMAND
        
        # DUAL_REVIEW: high risk AND destructive
        if risk >= 0.6 and is_destructive:
            return AuthorizationLevel.DUAL_REVIEW
        
        # ETHICS_REVIEW: destructive operations
        if is_destructive:
            return AuthorizationLevel.ETHICS_REVIEW
        
        # SECURITY_REVIEW: high risk or security-sensitive
        if risk >= 0.6 or domain == ToolDomain.SECURITY_SENSITIVE:
            return AuthorizationLevel.SECURITY_REVIEW
        
        # DIVISION_LEAD: medium risk
        if risk >= 0.4:
            return AuthorizationLevel.DIVISION_LEAD
        
        # EXECUTIVE: low-medium risk
        if risk >= 0.2:
            return AuthorizationLevel.EXECUTIVE
        
        # AUTOMATIC: minimal risk
        return AuthorizationLevel.AUTOMATIC
    
    @staticmethod
    def get_required_approvers(level: AuthorizationLevel) -> List[str]:
        """Get list of personnel IDs who can approve at this level."""
        approver_map = {
            AuthorizationLevel.AUTOMATIC: ["CMD-002"],
            AuthorizationLevel.EXECUTIVE: ["CMD-002"],
            AuthorizationLevel.DIVISION_LEAD: ["CMD-002"],
            AuthorizationLevel.SECURITY_REVIEW: ["SEC-001"],
            AuthorizationLevel.ETHICS_REVIEW: ["ETH-001"],
            AuthorizationLevel.DUAL_REVIEW: ["SEC-001", "ETH-001"],
            AuthorizationLevel.COMMAND: ["CMD-001"],
        }
        return approver_map.get(level, ["CMD-002"])
    
    def authorize(self, mission: Mission) -> Tuple[bool, str, List[str]]:
        """
        Process authorization for a mission.
        
        Returns:
            (approved: bool, authorized_by: str, conditions: List[str])
        """
        level = self.determine_authorization_level(mission)
        mission.authorization_level = level
        
        approvers = self.get_required_approvers(level)
        
        # Simulate authorization decision (in production, this would be async)
        if level == AuthorizationLevel.AUTOMATIC:
            conditions = ["Auto-approved: minimal risk operation"]
            mission.authorized_by = "CMD-002"
            mission.authorization_conditions = conditions
            mission.authorization_timestamp = datetime.utcnow()
            return True, "CMD-002", conditions
        
        # For non-automatic levels, approval logic would go here
        # This is a simulation - in production, would await human decision
        
        conditions = []
        if mission.tool_call.computed_risk >= 0.4:
            conditions.append("Ethics observer required")
        if mission.tool_call.is_external:
            conditions.append("Pre-flight reconnaissance required")
        if mission.tool_call.is_destructive:
            conditions.append("Backup checkpoint required before execution")
            conditions.append("Post-flight inspection mandatory")
        
        # Simulated approval
        approver = approvers[0]
        mission.authorized_by = approver
        mission.authorization_conditions = conditions
        mission.authorization_timestamp = datetime.utcnow()
        
        return True, approver, conditions
```

### 3.3 Authorization Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                      AUTHORIZATION FLOW                              │
└─────────────────────────────────────────────────────────────────────┘

Input: Mission with computed risk score
                    │
                    ▼
            ┌───────────────┐
            │ Risk >= 0.8   │───YES───▶ COMMAND (Thorne)
            │ or EMERGENCY? │
            └───────┬───────┘
                    │ NO
                    ▼
            ┌───────────────┐
            │ Risk >= 0.6   │───YES───▶ DUAL_REVIEW (Markov + Sato)
            │ AND DESTRUCT? │
            └───────┬───────┘
                    │ NO
                    ▼
            ┌───────────────┐
            │ DESTRUCTIVE?  │───YES───▶ ETHICS_REVIEW (Sato)
            └───────┬───────┘
                    │ NO
                    ▼
            ┌───────────────┐
            │ Risk >= 0.6   │───YES───▶ SECURITY_REVIEW (Markov)
            │ or SECURITY?  │
            └───────┬───────┘
                    │ NO
                    ▼
            ┌───────────────┐
            │ Risk >= 0.4?  │───YES───▶ DIVISION_LEAD (Shepard)
            └───────┬───────┘
                    │ NO
                    ▼
            ┌───────────────┐
            │ Risk >= 0.2?  │───YES───▶ EXECUTIVE (Shepard review)
            └───────┬───────┘
                    │ NO
                    ▼
              AUTOMATIC (Shepard auto-approve)
```

---

## 4. Drone Dispatch System

### 4.1 Drone Specifications

```python
DRONE_SPECS: Dict[DroneType, Dict[str, Any]] = {
    DroneType.GAMMA_SWARM: {
        "designation": "ORD-1",
        "name": "Gamma Swarm",
        "ai_pilot": "Aurora Janus",
        "function": "Sanitization and decontamination",
        "capabilities": [
            "Malicious code detection and removal",
            "PII identification and redaction",
            "Schema normalization",
            "Format validation",
            "Encoding verification"
        ],
        "deployment_triggers": [
            "Contamination detected by Shadowfax",
            "Untrusted external source",
            "Schema mismatch in response"
        ],
        "response_time_seconds": 45,
        "unit_count": 12
    },
    DroneType.DELTA_SCOUT: {
        "designation": "ORD-2",
        "name": "Delta Scout",
        "ai_pilot": "Aurora Kepler",
        "function": "Pre-flight reconnaissance",
        "capabilities": [
            "SSL/TLS certificate validation",
            "Endpoint latency measurement",
            "Threat intelligence lookup",
            "Rate limit status check",
            "Service availability verification"
        ],
        "deployment_triggers": [
            "Risk >= 0.4",
            "External destination",
            "Unknown endpoint"
        ],
        "response_time_seconds": 30,
        "unit_count": 6
    },
    DroneType.SHADOWFAX: {
        "designation": "ORD-3",
        "name": "Shadowfax",
        "ai_pilot": "Aurora Lucent",
        "function": "Post-flight inspection",
        "capabilities": [
            "Response integrity verification",
            "Drift detection (HALO integration)",
            "Contamination scanning",
            "Data type validation",
            "Size anomaly detection"
        ],
        "deployment_triggers": [
            "External response received",
            "Risk >= 0.4",
            "Write operation completed"
        ],
        "response_time_seconds": 20,
        "unit_count": 4
    },
    DroneType.WISP: {
        "designation": "ORD-4",
        "name": "Wisp",
        "ai_pilot": "Aurora Mira",
        "function": "Secure quantum transport",
        "capabilities": [
            "AES-256 encryption",
            "Quantum seal application",
            "Tamper-evident checksums",
            "Secure channel establishment",
            "Key rotation"
        ],
        "deployment_triggers": [
            "Sensitive data in response",
            "Risk >= 0.4",
            "Cross-system transport"
        ],
        "response_time_seconds": 15,
        "unit_count": 2
    },
}
```

### 4.2 Drone Dispatch Implementation

```python
class DroneDispatcher:
    """
    Coordinates drone deployment for MCP missions.
    
    Determines which drones are needed based on:
    - Mission risk level
    - Tool domain
    - Authorization conditions
    - Destination characteristics
    """
    
    def __init__(self, roster: 'ExpandedCanonicalRoster'):
        self.roster = roster
        self.active_deployments: Dict[str, DroneDispatchResult] = {}
    
    def determine_required_drones(
        self, 
        mission: Mission
    ) -> Tuple[List[DroneType], List[DroneType]]:
        """
        Determine pre-flight and post-flight drones needed.
        
        Returns:
            (pre_flight_drones, post_flight_drones)
        """
        pre_flight = []
        post_flight = []
        
        risk = mission.tool_call.computed_risk
        is_external = mission.tool_call.is_external
        is_destructive = mission.tool_call.is_destructive
        
        # Pre-flight: Delta Scout for reconnaissance
        if risk >= 0.4 or is_external:
            pre_flight.append(DroneType.DELTA_SCOUT)
        
        # Post-flight: Shadowfax for inspection
        if risk >= 0.4 or is_external or is_destructive:
            post_flight.append(DroneType.SHADOWFAX)
        
        # Post-flight: Wisp for secure transport
        if risk >= 0.4 or mission.tool_call.tool_domain == ToolDomain.SECURITY_SENSITIVE:
            post_flight.append(DroneType.WISP)
        
        # Gamma Swarm is deployed reactively based on Shadowfax findings
        # Not pre-assigned, but available
        
        return pre_flight, post_flight
    
    def get_drone_operator(self, drone_type: DroneType) -> str:
        """Get the best available operator for a drone type."""
        drone_name = DRONE_SPECS[drone_type]["name"]
        
        # Preferred operators by drone type
        preferred_operators = {
            DroneType.GAMMA_SWARM: ["FLT-001", "FLT-002"],
            DroneType.DELTA_SCOUT: ["FLT-002", "SEC-002", "SEC-003"],
            DroneType.SHADOWFAX: ["FLT-002", "SEC-002", "QA-006"],
            DroneType.WISP: ["QTR-001", "FLT-001", "FLT-002"],
        }
        
        for operator_id in preferred_operators.get(drone_type, []):
            member = self.roster.get_by_id(operator_id)
            if member and member.availability > 0.5:
                return operator_id
        
        # Fallback to Lt. Kenji Hayashi (certified on all drones)
        return "FLT-002"
    
    def dispatch_pre_flight(
        self, 
        mission: Mission, 
        drone_type: DroneType
    ) -> DroneDispatchResult:
        """Execute pre-flight drone operation."""
        operator = self.get_drone_operator(drone_type)
        
        result = DroneDispatchResult(
            drone_type=drone_type,
            operator=operator,
            target=mission.tool_call.parameters.get("url", "local"),
            dispatch_time=datetime.utcnow(),
            status="deployed"
        )
        
        # Simulate reconnaissance
        if drone_type == DroneType.DELTA_SCOUT:
            result.findings = {
                "ssl_valid": True,
                "latency_ms": 145,
                "threat_intel_score": 0.12,
                "rate_limit_remaining": 4850,
                "service_available": True
            }
            result.threat_score = result.findings["threat_intel_score"]
            result.recommendations = []
            
            if result.threat_score > 0.5:
                result.recommendations.append("ABORT: High threat score")
            elif result.threat_score > 0.3:
                result.recommendations.append("CAUTION: Elevated threat level")
        
        result.status = "completed"
        self.active_deployments[f"{mission.id}-{drone_type.value}"] = result
        return result
    
    def dispatch_post_flight(
        self, 
        mission: Mission, 
        drone_type: DroneType,
        response_data: Any
    ) -> DroneDispatchResult:
        """Execute post-flight drone operation."""
        operator = self.get_drone_operator(drone_type)
        
        result = DroneDispatchResult(
            drone_type=drone_type,
            operator=operator,
            target="response_payload",
            dispatch_time=datetime.utcnow(),
            status="deployed"
        )
        
        if drone_type == DroneType.SHADOWFAX:
            # Simulate inspection
            result.findings = {
                "integrity_verified": True,
                "drift_score": 0.002,
                "contamination_scan": "clean",
                "data_type_valid": True,
                "size_bytes": len(str(response_data)) if response_data else 0
            }
            result.contamination_detected = (
                result.findings["contamination_scan"] != "clean"
            )
            
            if result.findings["drift_score"] > 0.005:
                result.recommendations.append("HALO drift threshold exceeded")
            
        elif drone_type == DroneType.WISP:
            # Simulate secure transport
            result.findings = {
                "encryption": "AES-256",
                "quantum_seal": "applied",
                "checksum": hashlib.sha256(
                    str(response_data).encode()
                ).hexdigest()[:16],
                "channel": "secure"
            }
        
        result.status = "completed"
        self.active_deployments[f"{mission.id}-{drone_type.value}"] = result
        return result
    
    def deploy_gamma_swarm(
        self, 
        mission: Mission, 
        contamination_type: str
    ) -> DroneDispatchResult:
        """Deploy Gamma Swarm for sanitization (reactive deployment)."""
        operator = self.get_drone_operator(DroneType.GAMMA_SWARM)
        
        result = DroneDispatchResult(
            drone_type=DroneType.GAMMA_SWARM,
            operator=operator,
            target="contaminated_payload",
            dispatch_time=datetime.utcnow(),
            status="deployed"
        )
        
        # Simulate sanitization
        result.findings = {
            "contamination_type": contamination_type,
            "units_deployed": 6,
            "sanitization_method": "isolation_and_removal",
            "success": True
        }
        result.status = "completed"
        result.recommendations = ["Payload sanitized, safe to proceed"]
        
        return result
```

---

## 5. Crew Assignment Engine

### 5.1 Assignment Scoring Algorithm

```python
class CrewAssignmentEngine:
    """
    Assigns optimal crew for MCP missions based on:
    - Tool domain expertise
    - MCP server expertise
    - Shuttle/drone certifications
    - Availability and psychological safety
    - Collaboration network overlap
    - Performance ratings
    
    Integrates with HR Module v3.0 for:
    - Psychological safety filtering
    - Conflict avoidance
    - Performance-based selection
    """
    
    # Scoring weights
    WEIGHTS = {
        "specialization_multiplier": 0.30,  # Base expertise rating
        "domain_match": 0.25,               # Tool domain alignment
        "mcp_server_expertise": 0.20,       # Specific MCP server knowledge
        "specialization_overlap": 0.10,     # Skill relevance
        "collaboration_bonus": 0.12,        # Team chemistry
        "clearance_match": 0.03,            # Security clearance fit
    }
    
    def __init__(self, roster: 'ExpandedCanonicalRoster', hr_module=None):
        self.roster = roster
        self.hr_module = hr_module
    
    def score_candidate(
        self,
        candidate: 'CrewMember',
        mission: Mission,
        existing_crew: List[str]
    ) -> float:
        """
        Calculate assignment score for a candidate.
        
        Score = weighted sum of:
            - specialization_multiplier (0.30)
            - domain_match bonus (0.25)
            - mcp_server_expertise bonus (0.20)
            - specialization_overlap (0.10)
            - collaboration_bonus (0.12)
            - clearance_match (0.03)
        """
        score = 0.0
        
        # Base specialization multiplier (1.0 - 2.0 normalized to 0-1)
        spec_score = (candidate.specialization_multiplier - 1.0)
        score += spec_score * self.WEIGHTS["specialization_multiplier"]
        
        # Domain match bonus
        if mission.tool_call.tool_domain in candidate.tool_domains:
            score += self.WEIGHTS["domain_match"]
        
        # MCP server expertise bonus
        if mission.tool_call.mcp_server in candidate.mcp_server_expertise:
            score += self.WEIGHTS["mcp_server_expertise"]
        
        # Specialization overlap (keyword matching)
        tool_keywords = mission.tool_call.tool_name.lower().split("_")
        skill_matches = sum(
            1 for skill in candidate.specializations 
            if any(kw in skill.lower() for kw in tool_keywords)
        )
        overlap_score = min(skill_matches / 3.0, 1.0)
        score += overlap_score * self.WEIGHTS["specialization_overlap"]
        
        # Collaboration bonus (network overlap with existing crew)
        if existing_crew:
            network_overlap = sum(
                1 for crew_id in existing_crew 
                if crew_id in candidate.collaboration_network
            )
            collab_score = network_overlap / len(existing_crew)
            score += collab_score * self.WEIGHTS["collaboration_bonus"]
        
        # Clearance match (higher clearance for higher risk)
        required_clearance = self._get_required_clearance(
            mission.tool_call.computed_risk
        )
        if candidate.clearance.value >= required_clearance.value:
            score += self.WEIGHTS["clearance_match"]
        
        return score
    
    def _get_required_clearance(self, risk: float) -> ClearanceLevel:
        """Map risk score to minimum clearance level."""
        if risk >= 0.7:
            return ClearanceLevel.L4_SECURITY
        elif risk >= 0.5:
            return ClearanceLevel.L3_SENSITIVE
        elif risk >= 0.3:
            return ClearanceLevel.L2_OPERATIONAL
        else:
            return ClearanceLevel.L1_GENERAL
    
    def _filter_by_hr_module(
        self, 
        candidates: List['CrewMember'],
        mission: Mission
    ) -> List['CrewMember']:
        """
        Filter candidates using HR Module v3.0 criteria.
        
        Excludes:
        - Low psychological safety (<= 0.6)
        - Active conflicts with assigned crew
        - Incomplete onboarding
        - Low performers for high-risk missions
        """
        if not self.hr_module:
            return candidates
        
        filtered = []
        for candidate in candidates:
            # Psychological safety check
            if candidate.psychological_safety_score <= 0.6:
                continue
            
            # Performance check for high-risk missions
            if mission.tool_call.computed_risk >= 0.6:
                if candidate.performance_rating < 0.8:
                    continue
            
            # Onboarding check (assuming HR module tracks this)
            # if candidate.onboarding_status != "completed":
            #     continue
            
            filtered.append(candidate)
        
        return filtered
    
    def assign_crew(self, mission: Mission) -> CrewAssignment:
        """
        Assign optimal crew for a mission.
        
        Assignment includes:
        - Shuttle pilot (certified for assigned shuttle)
        - Domain specialists (1-4 based on risk)
        - Ethics observer (if risk >= 0.4 or destructive)
        - Security officer (if risk >= 0.6 or security-sensitive)
        - MCP specialist (if MCP_PROTOCOL or EXTERNAL_API domain)
        - Drone operators (for assigned drones)
        """
        risk = mission.tool_call.computed_risk
        domain = mission.tool_call.tool_domain
        
        assigned_crew = []
        rationale = {}
        
        # 1. Determine shuttle
        shuttle = SHUTTLE_DOMAIN_MAP.get(domain, ShuttleRegistry.ARCHIMEDES)
        mission.shuttle = shuttle
        
        # 2. Assign certified pilot
        pilot = self._assign_pilot(shuttle, mission)
        assigned_crew.append(pilot)
        rationale["pilot"] = f"Certified for {shuttle.value}, domain expertise"
        
        # 3. Determine crew size based on risk
        if risk < 0.2:
            specialist_count = 0
        elif risk < 0.4:
            specialist_count = 1
        elif risk < 0.6:
            specialist_count = 2
        elif risk < 0.8:
            specialist_count = 3
        else:
            specialist_count = 4
        
        # 4. Assign domain specialists
        specialists = self._assign_specialists(
            mission, assigned_crew, specialist_count
        )
        assigned_crew.extend(specialists)
        rationale["specialists"] = f"{len(specialists)} specialists for risk {risk:.2f}"
        
        # 5. Assign MCP specialist if needed
        mcp_specialist = None
        if domain in [ToolDomain.MCP_PROTOCOL, ToolDomain.EXTERNAL_API]:
            mcp_specialist = self._assign_mcp_specialist(mission, assigned_crew)
            if mcp_specialist:
                assigned_crew.append(mcp_specialist)
                rationale["mcp_specialist"] = "Protocol-heavy operation"
        
        # 6. Assign ethics observer if needed
        ethics_observer = None
        if risk >= 0.4 or mission.tool_call.is_destructive:
            ethics_observer = self._assign_ethics_observer(assigned_crew)
            if ethics_observer:
                assigned_crew.append(ethics_observer)
                rationale["ethics_observer"] = "Risk >= 0.4 or destructive operation"
        
        # 7. Assign security officer if needed
        security_officer = None
        if risk >= 0.6 or domain == ToolDomain.SECURITY_SENSITIVE:
            security_officer = self._assign_security_officer(assigned_crew)
            if security_officer:
                assigned_crew.append(security_officer)
                rationale["security_officer"] = "Risk >= 0.6 or security-sensitive"
        
        # 8. Assign drone operators
        pre_drones, post_drones = mission.pre_flight_drones, mission.post_flight_drones
        all_drones = set(pre_drones + post_drones)
        drone_operators = []
        for drone in all_drones:
            op = self._assign_drone_operator(drone, assigned_crew)
            if op and op not in drone_operators:
                drone_operators.append(op)
        rationale["drone_operators"] = f"{len(drone_operators)} for {len(all_drones)} drone types"
        
        # 9. Calculate scores
        collab_score = self._calculate_collaboration_score(assigned_crew)
        expertise_score = self._calculate_expertise_score(assigned_crew, mission)
        
        return CrewAssignment(
            mission_id=mission.id,
            pilot=pilot,
            specialists=specialists,
            ethics_observer=ethics_observer,
            security_officer=security_officer,
            mcp_specialist=mcp_specialist,
            drone_operators=drone_operators,
            shuttle=shuttle,
            assigned_by="CMD-002",  # Maya Shepard
            timestamp=datetime.utcnow(),
            assignment_rationale=rationale,
            collaboration_score=collab_score,
            total_expertise_score=expertise_score
        )
    
    def _assign_pilot(
        self, 
        shuttle: ShuttleRegistry, 
        mission: Mission
    ) -> str:
        """Assign certified pilot for shuttle."""
        # Primary pilots by shuttle
        primary_pilots = {
            ShuttleRegistry.HELIOS: "FLT-003",      # Ensign Aisha Diallo
            ShuttleRegistry.LIORA: "FLT-004",       # Ensign Paolo Rossi
            ShuttleRegistry.ARCHIMEDES: "FLT-005",  # Lt. Sarah Chen
            ShuttleRegistry.PIONEER: "FLT-006",     # Lt. James Oduya
            ShuttleRegistry.LACEWING: "FLT-007",    # Ensign Maya Torres
        }
        
        primary = primary_pilots.get(shuttle)
        if primary:
            pilot = self.roster.get_by_id(primary)
            if pilot and pilot.availability > 0.5:
                return primary
        
        # Fallback to backup pilots
        backup_pilots = {
            ShuttleRegistry.HELIOS: ["SIM-002", "QA-002"],
            ShuttleRegistry.LIORA: ["SIM-003"],
            ShuttleRegistry.ARCHIMEDES: ["ENG-002"],
            ShuttleRegistry.PIONEER: ["FLT-001", "OPS-005"],
            ShuttleRegistry.LACEWING: ["INT-002", "INT-001"],
        }
        
        for backup_id in backup_pilots.get(shuttle, []):
            backup = self.roster.get_by_id(backup_id)
            if backup and backup.availability > 0.5:
                return backup_id
        
        # Final fallback to Fleet Director
        return "FLT-001"  # Captain Dmitri Volkov
    
    def _assign_specialists(
        self,
        mission: Mission,
        existing_crew: List[str],
        count: int
    ) -> List[str]:
        """Assign domain specialists."""
        if count == 0:
            return []
        
        # Get candidates by domain
        domain = mission.tool_call.tool_domain
        candidates = self.roster.get_by_domain(domain)
        
        # Filter by availability and HR criteria
        candidates = [c for c in candidates if c.id not in existing_crew]
        candidates = [c for c in candidates if c.availability > 0.5]
        candidates = self._filter_by_hr_module(candidates, mission)
        
        # Score and rank
        scored = []
        for candidate in candidates:
            score = self.score_candidate(candidate, mission, existing_crew)
            scored.append((candidate.id, score))
        
        scored.sort(key=lambda x: x[1], reverse=True)
        
        return [s[0] for s in scored[:count]]
    
    def _assign_mcp_specialist(
        self, 
        mission: Mission, 
        existing_crew: List[str]
    ) -> Optional[str]:
        """Assign MCP protocol specialist."""
        # Preferred MCP specialists
        mcp_specialists = ["MCP-001", "MCP-002"]
        
        for spec_id in mcp_specialists:
            if spec_id not in existing_crew:
                spec = self.roster.get_by_id(spec_id)
                if spec and spec.availability > 0.5:
                    return spec_id
        
        return None
    
    def _assign_ethics_observer(self, existing_crew: List[str]) -> Optional[str]:
        """Assign ethics observer."""
        # Preferred ethics officers
        ethics_officers = ["ETH-001", "ETH-002", "CMP-001"]
        
        for eth_id in ethics_officers:
            if eth_id not in existing_crew:
                officer = self.roster.get_by_id(eth_id)
                if officer and officer.availability > 0.5:
                    return eth_id
        
        return "ETH-001"  # Dr. Amira Sato (always available for ethics)
    
    def _assign_security_officer(self, existing_crew: List[str]) -> Optional[str]:
        """Assign security officer."""
        # Preferred security officers
        security_officers = ["SEC-001", "SEC-002", "SEC-003"]
        
        for sec_id in security_officers:
            if sec_id not in existing_crew:
                officer = self.roster.get_by_id(sec_id)
                if officer and officer.availability > 0.5:
                    return sec_id
        
        return "SEC-001"  # Julian Markov
    
    def _assign_drone_operator(
        self, 
        drone: DroneType, 
        existing_crew: List[str]
    ) -> Optional[str]:
        """Assign drone operator."""
        # Lt. Kenji Hayashi is certified on all drones
        if "FLT-002" not in existing_crew:
            return "FLT-002"
        
        # Fallback by drone type
        operators = {
            DroneType.GAMMA_SWARM: ["FLT-001"],
            DroneType.DELTA_SCOUT: ["SEC-002", "SEC-003", "QA-006"],
            DroneType.SHADOWFAX: ["SEC-002", "QA-006"],
            DroneType.WISP: ["QTR-001", "FLT-001"],
        }
        
        for op_id in operators.get(drone, []):
            if op_id not in existing_crew:
                return op_id
        
        return None
    
    def _calculate_collaboration_score(self, crew: List[str]) -> float:
        """Calculate collaboration network overlap."""
        if len(crew) < 2:
            return 1.0
        
        total_connections = 0
        possible_connections = 0
        
        for i, member_id in enumerate(crew):
            member = self.roster.get_by_id(member_id)
            if not member:
                continue
            for j, other_id in enumerate(crew):
                if i >= j:
                    continue
                possible_connections += 1
                if other_id in member.collaboration_network:
                    total_connections += 1
        
        if possible_connections == 0:
            return 1.0
        
        return total_connections / possible_connections
    
    def _calculate_expertise_score(
        self, 
        crew: List[str], 
        mission: Mission
    ) -> float:
        """Calculate total expertise score."""
        if not crew:
            return 0.0
        
        total = 0.0
        for member_id in crew:
            member = self.roster.get_by_id(member_id)
            if member:
                base = member.specialization_multiplier
                
                # Domain bonus
                if mission.tool_call.tool_domain in member.tool_domains:
                    base += 0.2
                
                # MCP server bonus
                if mission.tool_call.mcp_server in member.mcp_server_expertise:
                    base += 0.15
                
                total += base
        
        return total / len(crew)
```

---

## 6. Mission Controller

### 6.1 Complete Orchestration

```python
class MissionController:
    """
    Central orchestrator for MCP missions.
    
    Coordinates:
    - Tool call interpretation (via LIORA)
    - Risk assessment
    - Authorization chain
    - Crew assignment
    - Drone dispatch
    - Mission execution
    - Post-flight processing
    - DLP tagging and audit
    """
    
    def __init__(
        self,
        roster: 'ExpandedCanonicalRoster',
        hr_module=None
    ):
        self.roster = roster
        self.auth_chain = AuthorizationChain()
        self.crew_engine = CrewAssignmentEngine(roster, hr_module)
        self.drone_dispatcher = DroneDispatcher(roster)
        self.missions: Dict[str, Mission] = {}
        self.mission_counter = 0
    
    def generate_mission_id(self, shuttle: ShuttleRegistry) -> str:
        """Generate unique mission ID."""
        self.mission_counter += 1
        date_str = datetime.utcnow().strftime("%Y%m%d")
        shuttle_code = shuttle.value.split("-")[1]  # "01", "02", etc.
        return f"M-{self.mission_counter:04d}-{shuttle_code}-{date_str}"
    
    def generate_dlp_tag(self, mission: Mission) -> str:
        """Generate DLP tracking tag."""
        return f"MCP::{mission.tool_call.tool_name}::{mission.id}"
    
    async def execute_mission(
        self, 
        tool_call: MCPToolCall
    ) -> Tuple[Mission, Any]:
        """
        Execute complete MCP mission lifecycle.
        
        Returns:
            (mission, result)
        """
        # Phase 1: Interpretation and Risk Assessment
        tool_call.tool_domain = TOOL_DOMAIN_MAP.get(
            tool_call.tool_name, 
            ToolDomain.CODE_OPERATIONS
        )
        tool_call.mcp_server = TOOL_MCP_SERVER_MAP.get(
            tool_call.tool_name,
            MCPServerType.CUSTOM
        )
        compute_risk_score(tool_call)
        
        # Phase 2: Create Mission
        shuttle = SHUTTLE_DOMAIN_MAP.get(
            tool_call.tool_domain, 
            ShuttleRegistry.ARCHIMEDES
        )
        mission_id = self.generate_mission_id(shuttle)
        
        mission = Mission(
            id=mission_id,
            tool_call=tool_call,
            shuttle=shuttle
        )
        self.missions[mission_id] = mission
        
        # Phase 3: Authorization
        approved, authorizer, conditions = self.auth_chain.authorize(mission)
        
        if not approved:
            mission.status = MissionStatus.DENIED
            return mission, None
        
        mission.status = MissionStatus.AUTHORIZED
        
        # Phase 4: Determine Drones
        pre_drones, post_drones = self.drone_dispatcher.determine_required_drones(
            mission
        )
        mission.pre_flight_drones = pre_drones
        mission.post_flight_drones = post_drones
        
        # Phase 5: Crew Assignment
        assignment = self.crew_engine.assign_crew(mission)
        mission.pilot = assignment.pilot
        mission.specialists = assignment.specialists
        mission.ethics_observer = assignment.ethics_observer
        mission.security_officer = assignment.security_officer
        mission.mcp_specialist = assignment.mcp_specialist
        mission.drone_operators = assignment.drone_operators
        mission.collaboration_score = assignment.collaboration_score
        mission.expertise_score = assignment.total_expertise_score
        mission.status = MissionStatus.CREW_ASSIGNED
        
        # Phase 6: Pre-Flight Operations
        mission.status = MissionStatus.PRE_FLIGHT
        for drone in pre_drones:
            result = self.drone_dispatcher.dispatch_pre_flight(mission, drone)
            mission.pre_flight_results[drone.value] = result.findings
            
            # Check for abort conditions
            if result.threat_score > 0.5:
                mission.status = MissionStatus.ABORTED
                return mission, None
        
        # Phase 7: Execute Tool Call
        mission.status = MissionStatus.IN_PROGRESS
        mission.started_at = datetime.utcnow()
        mission.dlp_tag = self.generate_dlp_tag(mission)
        
        # Actual MCP execution would happen here
        # This is a simulation - replace with actual MCP server call
        result = await self._execute_tool_call(tool_call)
        mission.execution_result = result
        
        # Phase 8: Post-Flight Operations
        mission.status = MissionStatus.POST_FLIGHT
        for drone in post_drones:
            inspection = self.drone_dispatcher.dispatch_post_flight(
                mission, drone, result
            )
            mission.post_flight_results[drone.value] = inspection.findings
            
            # Check for contamination
            if inspection.contamination_detected:
                gamma_result = self.drone_dispatcher.deploy_gamma_swarm(
                    mission, "response_contamination"
                )
                mission.post_flight_results["gamma_sanitization"] = gamma_result.findings
        
        # Phase 9: Complete
        mission.completed_at = datetime.utcnow()
        mission.status = MissionStatus.COMPLETED
        
        # Release crew availability
        self._release_crew(mission)
        
        return mission, result
    
    async def _execute_tool_call(self, tool_call: MCPToolCall) -> Any:
        """
        Execute actual MCP tool call.
        
        In production, this connects to the appropriate MCP server.
        """
        # Placeholder - actual implementation depends on MCP client
        return {
            "success": True,
            "tool": tool_call.tool_name,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def _release_crew(self, mission: Mission):
        """Mark crew as available after mission completion."""
        all_crew = (
            [mission.pilot] +
            mission.specialists +
            ([mission.ethics_observer] if mission.ethics_observer else []) +
            ([mission.security_officer] if mission.security_officer else []) +
            ([mission.mcp_specialist] if mission.mcp_specialist else []) +
            mission.drone_operators
        )
        
        for crew_id in all_crew:
            if crew_id:
                member = self.roster.get_by_id(crew_id)
                if member:
                    member.current_mission = None
                    member.availability = 1.0
    
    def get_mission_summary(self, mission: Mission) -> str:
        """Generate human-readable mission summary."""
        duration = ""
        if mission.started_at and mission.completed_at:
            delta = mission.completed_at - mission.started_at
            duration = f" ({delta.total_seconds():.1f}s)"
        
        lines = [
            f"═══════════════════════════════════════════════════════",
            f"  MISSION: {mission.id}",
            f"  STATUS: {mission.status.value.upper()}{duration}",
            f"═══════════════════════════════════════════════════════",
            f"",
            f"  Tool: {mission.tool_call.tool_name}",
            f"  Domain: {mission.tool_call.tool_domain.value}",
            f"  Risk: {mission.tool_call.computed_risk:.2f}",
            f"  DLP Tag: {mission.dlp_tag}",
            f"",
            f"  AUTHORIZATION",
            f"  Level: {mission.authorization_level.value if mission.authorization_level else 'N/A'}",
            f"  By: {mission.authorized_by}",
            f"  Conditions: {', '.join(mission.authorization_conditions) or 'None'}",
            f"",
            f"  CREW ASSIGNMENT",
            f"  Shuttle: {mission.shuttle.value if mission.shuttle else 'N/A'}",
            f"  Pilot: {mission.pilot}",
            f"  Specialists: {', '.join(mission.specialists) or 'None'}",
            f"  Ethics: {mission.ethics_observer or 'N/A'}",
            f"  Security: {mission.security_officer or 'N/A'}",
            f"  MCP Spec: {mission.mcp_specialist or 'N/A'}",
            f"  Drone Ops: {', '.join(mission.drone_operators) or 'N/A'}",
            f"",
            f"  SCORES",
            f"  Collaboration: {mission.collaboration_score:.2f}",
            f"  Expertise: {mission.expertise_score:.2f}",
            f"",
            f"  DRONES",
            f"  Pre-flight: {[d.value for d in mission.pre_flight_drones]}",
            f"  Post-flight: {[d.value for d in mission.post_flight_drones]}",
            f"═══════════════════════════════════════════════════════",
        ]
        
        return "\n".join(lines)
```

---

## 7. Personnel Registry

### 7.1 staff_registry_expansion.json Structure

The complete JSON file contains 32 new personnel entries. Here is the schema and a representative sample:

```json
{
  "crew_registry_expansion": {
    "metadata": {
      "version": "2.0.0",
      "last_updated": "2025-11-29T00:00:00Z",
      "registry_type": "ORION_STATION_CREW_EXPANSION",
      "description": "32 new MCP-specialized personnel",
      "merge_target": "staff_registry.json"
    },
    
    "human_staff": {
      "mcp_001": {
        "id": "MCP-001",
        "name": "Dr. Hassan Farouk",
        "type": "HUMAN_OPERATOR",
        "status": "ACTIVE",
        "skills": [
          "mcp_protocol",
          "json_rpc", 
          "transport_layer",
          "server_implementation",
          "protocol_design"
        ],
        "station_role": "MCP_PROTOCOL_ARCHITECT",
        "division": "ENGINEERING_SYSTEMS",
        "clearance_level": "L4_SECURITY",
        "specialties": [
          "mcp_protocol",
          "json_rpc",
          "transport_layer"
        ],
        "current_assignments": [
          "mcp_server_development",
          "protocol_standardization"
        ],
        "collaboration_network": ["ENG-003", "ENG-004", "MCP-002"],
        "mcp_server_expertise": ["github", "filesystem", "postgres", "custom"],
        "certifications": {
          "shuttle": null,
          "drone": []
        },
        "psychological_safety_score": 0.90,
        "performance_rating": 0.95
      }
      // ... 31 more entries
    },
    
    "new_divisions": {
      "FLEET_OPERATIONS": {
        "id": "DIV-FLEET",
        "name": "Fleet Operations",
        "description": "Shuttle piloting, drone operations, bay management",
        "head": "FLT-001",
        "personnel_count": 8
      },
      "DATA_INTEGRATION": {
        "id": "DIV-DATA",
        "name": "Data & Integration Services",
        "description": "Data pipelines, APIs, database operations",
        "head": "DTA-001",
        "personnel_count": 6
      }
    },
    
    "statistics": {
      "total_new_personnel": 32,
      "by_division": {
        "COMMAND_ETHICS": 2,
        "SCIENCE_MEDICAL": 2,
        "SECURITY_OPERATIONS": 4,
        "ENGINEERING_SYSTEMS": 4,
        "SIMULATION_COGNITIVE": 3,
        "OPERATIONS_QA": 3,
        "FLEET_OPERATIONS": 8,
        "DATA_INTEGRATION": 6
      },
      "by_clearance": {
        "L2_OPERATIONAL": 6,
        "L3_SENSITIVE": 18,
        "L4_SECURITY": 8
      },
      "shuttle_certified": 7,
      "drone_certified": 7,
      "mcp_server_experts": 16
    }
  }
}
```

### 7.2 HR Module Integration (hr_module_mcp_personnel.py)

Key functions:

```python
# Register all 32 personnel with HR Module
from hr_module_mcp_personnel import register_mcp_personnel, MCP_PERSONNEL

count = register_mcp_personnel(hr_module)  # Returns 32

# Query helpers
from hr_module_mcp_personnel import (
    get_mcp_personnel_by_division,
    get_mcp_personnel_by_mcp_server,
    get_shuttle_pilots,
    get_drone_operators,
    export_to_staff_registry_format
)

# Get all Fleet Operations personnel
fleet_crew = get_mcp_personnel_by_division(Division.FLEET_OPERATIONS)

# Get all GitHub experts
github_experts = get_mcp_personnel_by_mcp_server(MCPServerType.GITHUB)

# Get pilots grouped by shuttle
pilots = get_shuttle_pilots()
# Returns: {"ORS-01 Helios": [Diallo], "ORS-02 Liora": [Rossi], ...}

# Get drone operators grouped by drone
operators = get_drone_operators()
# Returns: {"ORD-1 Gamma Swarm": [Volkov, Hayashi], ...}
```

---

## 8. Complete Crew Roster

### 8.1 New Personnel (32 Total)

#### Command & Ethics Division (2 new)

| ID | Name | Role | Clearance | MCP Expertise |
|----|------|------|-----------|---------------|
| CMP-001 | Director Yuki Tanabe | Chief Compliance Officer | L4 | — |
| CMP-002 | Anara Petrov | Data Governance Specialist | L3 | — |

#### Science & Medical Division (2 new)

| ID | Name | Role | Clearance | MCP Expertise |
|----|------|------|-----------|---------------|
| SCI-003 | Dr. Aiden Cross | Quantum Information Theorist | L3 | — |
| SCI-004 | Dr. Priya Sharma | Computational Semantics Researcher | L3 | sequential_thinking, memory |

#### Security & Operations Division (4 new)

| ID | Name | Role | Clearance | MCP Expertise | Certifications |
|----|------|------|-----------|---------------|----------------|
| SEC-002 | Viktor Andersen | Digital Forensics Specialist | L4 | — | Shadowfax |
| SEC-003 | Zara Okonkwo | Threat Intelligence Analyst | L4 | brave_search | Delta Scout |
| OPS-004 | Marcus Webb | Real-Time Systems Monitor | L3 | — | — |
| OPS-005 | Nina Reyes | Incident Response Coordinator | L3 | — | Pioneer |

#### Engineering & Systems Division (4 new)

| ID | Name | Role | Clearance | MCP Expertise | Certifications |
|----|------|------|-----------|---------------|----------------|
| MCP-001 | Dr. Hassan Farouk | MCP Protocol Architect | L4 | github, filesystem, postgres, custom | — |
| MCP-002 | Lena Stromberg | MCP Integration Specialist | L3 | github, slack, puppeteer | — |
| QTR-001 | Dr. Felix Nakamura | Quantum Transport Engineer | L4 | — | Wisp |
| BKP-001 | Ingrid Volkov | Backup & Recovery Specialist | L3 | filesystem, postgres | — |

#### Simulation & Cognitive Division (3 new)

| ID | Name | Role | Clearance | MCP Expertise |
|----|------|------|-----------|---------------|
| SIM-006 | Dr. Yusuf Osman | Multi-Agent Coordination Specialist | L3 | — |
| SIM-007 | Iris Chen | Memory Systems Engineer | L3 | memory, postgres |
| SIM-008 | Lars Eriksson | Reasoning Chain Specialist | L3 | sequential_thinking |

#### Operations & QA Division (3 new)

| ID | Name | Role | Clearance | MCP Expertise | Certifications |
|----|------|------|-----------|---------------|----------------|
| QA-004 | Dara Okonjo | Integration Test Engineer | L3 | github, filesystem | — |
| QA-005 | Chen Wei | Performance Validation Engineer | L2 | — | — |
| QA-006 | Sofia Mendez | Security Audit Specialist | L4 | — | Delta Scout, Shadowfax |

#### Fleet Operations Division (8 new) — NEW DIVISION

| ID | Name | Role | Clearance | Shuttle | Drones |
|----|------|------|-----------|---------|--------|
| FLT-001 | Captain Dmitri Volkov | Fleet Operations Director | L4 | Pioneer | All 4 types |
| FLT-002 | Lt. Kenji Hayashi | Drone Operations Coordinator | L3 | — | All 4 types |
| FLT-003 | Ensign Aisha Diallo | Helios Primary Pilot | L2 | Helios | — |
| FLT-004 | Ensign Paolo Rossi | Liora Primary Pilot | L2 | Liora | — |
| FLT-005 | Lt. Sarah Chen | Archimedes Primary Pilot | L3 | Archimedes | — |
| FLT-006 | Lt. James Oduya | Pioneer Primary Pilot | L3 | Pioneer | — |
| FLT-007 | Ensign Maya Torres | Lacewing Primary Pilot | L2 | Lacewing | — |
| FLT-008 | CPO Yuki Sato | Shuttle Bay Operations Chief | L3 | — | — |

#### Data & Integration Division (6 new) — NEW DIVISION

| ID | Name | Role | Clearance | MCP Expertise |
|----|------|------|-----------|---------------|
| DTA-001 | Dr. Amelia Foster | Data Pipeline Architect | L4 | postgres, filesystem |
| DTA-002 | Omar Hassan | Data Transformation Specialist | L3 | postgres, github |
| DTA-003 | Dr. Lin Zhang | External API Specialist | L3 | github, slack, puppeteer, brave_search |
| DTA-004 | Ines Cardoso | Web Scraping Engineer | L2 | puppeteer, brave_search |
| DTA-005 | Rashid Al-Farsi | Database Operations Engineer | L3 | postgres, filesystem |
| DTA-006 | Eva Lindqvist | Filesystem Operations Specialist | L2 | filesystem |

---

## 9. Certification Matrices

### 9.1 Shuttle Pilot Certifications

| Shuttle | Primary Pilot | Backup Pilots |
|---------|---------------|---------------|
| **ORS-01 Helios** | Ensign Aisha Diallo (FLT-003) | Tobias Qin (SIM-002), Samantha Lee (QA-002) |
| **ORS-02 Liora** | Ensign Paolo Rossi (FLT-004) | Emily Roberts (SIM-003) |
| **ORS-03 Archimedes** | Lt. Sarah Chen (FLT-005) | Marcus Chen (ENG-002) |
| **ORS-04 Pioneer** | Lt. James Oduya (FLT-006) | Captain Dmitri Volkov (FLT-001), Nina Reyes (OPS-005) |
| **ORS-05 Lacewing** | Ensign Maya Torres (FLT-007) | Naomi Vell (INT-002), Dante Kyros (INT-001) |

### 9.2 Drone Operator Certifications

| Drone | Designation | Certified Operators |
|-------|-------------|---------------------|
| **Gamma Swarm** | ORD-1 | Captain Dmitri Volkov, Lt. Kenji Hayashi |
| **Delta Scout** | ORD-2 | Lt. Kenji Hayashi, Julian Markov, Zara Okonkwo, Sofia Mendez, Captain Volkov |
| **Shadowfax** | ORD-3 | Lt. Kenji Hayashi, Julian Markov, Viktor Andersen, Sofia Mendez, Captain Volkov |
| **Wisp** | ORD-4 | Dr. Felix Nakamura, Lt. Kenji Hayashi, Captain Dmitri Volkov |

---

## 10. MCP Server Expertise Matrix

| MCP Server | Expert Count | Personnel |
|------------|--------------|-----------|
| **GitHub** | 18 | Dr. Hassan Farouk, Lena Stromberg, Jessica Martinez, Naomi Vell, Jiro Tanaka, Dara Okonjo, Dr. Lin Zhang, Omar Hassan + 10 from original roster |
| **Filesystem** | 10 | Eva Lindqvist, Dr. Amelia Foster, Raj Patel, Dr. Hassan Farouk, Ingrid Volkov, Rashid Al-Farsi, Dara Okonjo + 3 from original roster |
| **Postgres** | 9 | Rashid Al-Farsi, Samantha Lee, Omar Hassan, Dr. Amelia Foster, Dr. Hassan Farouk, Ingrid Volkov, Iris Chen + 2 from original roster |
| **Slack** | 6 | Helena Vu, Naomi Vell, Dr. Lin Zhang, Lena Stromberg + 2 from original roster |
| **Brave Search** | 6 | Tobias Qin, Dr. Lin Zhang, Ines Cardoso, Zara Okonkwo + 2 from original roster |
| **Puppeteer** | 4 | Emily Roberts, Dr. Lin Zhang, Ines Cardoso, Lena Stromberg |
| **Sequential Thinking** | 3 | Lars Eriksson, Tobias Qin, Dr. Priya Sharma |
| **Memory** | 2 | Iris Chen, Dr. Priya Sharma |
| **Custom** | 1 | Dr. Hassan Farouk |

---

## 11. Example Mission Flows

### 11.1 Low-Risk Search Operation

```
MISSION: M-0001-01-20251129
TOOL: search_code
PARAMETERS: {"query": "authentication", "repo": "aurora-cloudbank-symbolic"}
RISK: 0.15 (MINIMAL)

AUTHORIZATION:
  Level: AUTOMATIC
  By: CMD-002 (Maya Shepard)
  Conditions: ["Auto-approved: minimal risk operation"]

CREW:
  Shuttle: ORS-01 Helios
  Pilot: FLT-003 (Ensign Aisha Diallo)
  Specialists: []
  Ethics Observer: None
  Security Officer: None

DRONES:
  Pre-flight: []
  Post-flight: []

SCORES:
  Collaboration: 1.00
  Expertise: 1.50

DURATION: 7.2s
STATUS: COMPLETED
```

### 11.2 Medium-Risk Write Operation

```
MISSION: M-0002-03-20251129
TOOL: create_branch
PARAMETERS: {"repo": "aurora-cloudbank-symbolic", "branch": "feature/auth-fix"}
RISK: 0.42 (MEDIUM)

AUTHORIZATION:
  Level: DIVISION_LEAD
  By: CMD-002 (Maya Shepard)
  Conditions: [
    "Ethics observer required",
    "Pre-flight reconnaissance required"
  ]

CREW:
  Shuttle: ORS-03 Archimedes
  Pilot: FLT-005 (Lt. Sarah Chen)
  Specialists: [ENG-003 (Jessica Martinez)]
  Ethics Observer: ETH-001 (Dr. Amira Sato)
  Security Officer: None
  MCP Specialist: None
  Drone Operators: [FLT-002 (Lt. Kenji Hayashi)]

DRONES:
  Pre-flight: [ORD-2 Delta Scout]
  Post-flight: [ORD-3 Shadowfax, ORD-4 Wisp]

PRE-FLIGHT RESULTS:
  Delta Scout: {
    "ssl_valid": true,
    "latency_ms": 145,
    "threat_intel_score": 0.12,
    "service_available": true
  }

POST-FLIGHT RESULTS:
  Shadowfax: {
    "integrity_verified": true,
    "drift_score": 0.002,
    "contamination_scan": "clean"
  }
  Wisp: {
    "encryption": "AES-256",
    "quantum_seal": "applied"
  }

SCORES:
  Collaboration: 0.67
  Expertise: 1.85

DURATION: 28.4s
STATUS: COMPLETED
```

### 11.3 High-Risk Destructive Operation

```
MISSION: M-0003-03-20251129
TOOL: delete_file
PARAMETERS: {"path": "legacy/deprecated_module.py"}
RISK: 0.72 (HIGH)

AUTHORIZATION:
  Level: DUAL_REVIEW
  By: SEC-001 (Julian Markov), ETH-001 (Dr. Amira Sato)
  Conditions: [
    "Ethics observer required",
    "Pre-flight reconnaissance required",
    "Backup checkpoint required before execution",
    "Post-flight inspection mandatory"
  ]

CREW:
  Shuttle: ORS-03 Archimedes
  Pilot: ENG-002 (Marcus Chen)
  Specialists: [
    BKP-001 (Ingrid Volkov),
    ENG-003 (Jessica Martinez),
    QA-001 (Samantha Lee)
  ]
  Ethics Observer: ETH-001 (Dr. Amira Sato)
  Security Officer: SEC-001 (Julian Markov)
  MCP Specialist: MCP-001 (Dr. Hassan Farouk)
  Drone Operators: [FLT-002 (Lt. Kenji Hayashi), QTR-001 (Dr. Felix Nakamura)]

DRONES:
  Pre-flight: [ORD-2 Delta Scout]
  Post-flight: [ORD-3 Shadowfax, ORD-4 Wisp]

PRE-EXECUTION:
  Backup created by BKP-001 at checkpoint CP-20251129-0003

SCORES:
  Collaboration: 0.42
  Expertise: 2.06

DURATION: 52.8s
STATUS: COMPLETED
```

---

## 12. Integration Code

### 12.1 Quick Start

```python
# Initialize the system
from crew_roster_expanded import ExpandedCanonicalRoster
from crew_assignment_v2 import CrewAssignmentEngine
from hr_module_mcp_personnel import register_mcp_personnel, MCP_PERSONNEL

# 1. Load roster
roster = ExpandedCanonicalRoster()

# 2. Register MCP personnel with HR Module (if available)
# hr_module = AuroraHRModule()
# register_mcp_personnel(hr_module)

# 3. Create assignment engine
crew_engine = CrewAssignmentEngine(roster)

# 4. Create mission controller
controller = MissionController(roster)

# 5. Execute a mission
tool_call = MCPToolCall(
    tool_name="create_branch",
    parameters={"repo": "aurora-cloudbank-symbolic", "branch": "feature/x"},
    source="user_request"
)

mission, result = await controller.execute_mission(tool_call)
print(controller.get_mission_summary(mission))
```

### 12.2 Merge staff_registry.json

```bash
# Using jq to merge JSON files
jq -s '
  .[0].crew_registry.human_staff += .[1].crew_registry_expansion.human_staff |
  .[0]
' staff_registry.json staff_registry_expansion.json > staff_registry_merged.json

# Verify merge
jq '.crew_registry.human_staff | keys | length' staff_registry_merged.json
# Should show original count + 32
```

### 12.3 Relay Agent Integration Points

```python
# LIORA integration for intent parsing
liora_intent = await liora.parse_intent(user_request)
tool_call = MCPToolCall(
    tool_name=liora_intent.tool,
    parameters=liora_intent.params,
    source=liora_intent.source
)

# OPPY integration for flight recording
oppy.initialize_flight_recorder(mission.id)
oppy.log_event("mission_start", mission.to_dict())

# HALO integration for drift detection
drift_score = await halo.check_drift(response_data)
if drift_score > 0.005:
    mission.post_flight_results["halo_drift_alert"] = True

# STARLING integration for reporting
report = await starling.generate_mission_report(mission)

# RIVERTHREAD integration for data logistics
await riverthread.archive_mission_data(mission, result)
```

---

## Appendix A: File Checksums

| File | Lines | SHA-256 (first 16 chars) |
|------|-------|--------------------------|
| staff_registry_expansion.json | 737 | (generate on final) |
| hr_module_mcp_personnel.py | 964 | (generate on final) |
| crew_assignment_v2.py | 874 | (generate on final) |
| crew_roster_expanded.py | 1,307 | (generate on final) |
| EXPANDED_CREW_ROSTER.md | 289 | (generate on final) |

---

## Appendix B: Change Log

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2025-11-29 | Initial technical specification |
| 1.1 | 2026-03-09 | Clarified design-reference status and canonical implementation precedence |

---

**Document Status:** Reference Design Draft  
**Companion:** `AURORA_MCP_SHUTTLE_BAY_PROPOSAL_v1.0.md`  
**Canonical Runtime Reference:** `Aurora_Sim_Architecture/aurora-cloudbank-symbolic-main/docs/MCP_SHUTTLE_BAY_CANONICAL_ARCHITECTURE.md`  
**Next Action:** Reconcile proposed deliverables and orchestration layers against the canonical adapter-first implementation path

---

*"The specification is the contract between intent and implementation."*
