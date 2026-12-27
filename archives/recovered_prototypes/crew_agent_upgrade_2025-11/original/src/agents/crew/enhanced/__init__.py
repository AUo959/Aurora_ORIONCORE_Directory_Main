"""Enhanced Crew Agents with Full Aurora Integration

This package contains enhanced versions of crew agents that use:
- Real AI reasoning (Claude 3.5 Sonnet / GPT-4)
- Actual Aurora module integration
- Full DLP compliance tracking
- Production observability
- Ethics engine integration
- Multi-agent coordination

These agents replace the mock implementations with operational intelligence.
"""

from .enhanced_base_agent import (
    EnhancedBaseCrewAgent,
    ToolExecutor,
    ToolResult,
)

__all__ = [
    "EnhancedBaseCrewAgent",
    "ToolExecutor",
    "ToolResult",
]
