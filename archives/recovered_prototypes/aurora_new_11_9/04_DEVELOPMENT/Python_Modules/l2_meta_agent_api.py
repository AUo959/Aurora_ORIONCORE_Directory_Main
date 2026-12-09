"""
L2 Meta-Agent Bridge API Routes
Exposes Custom GPT meta-agents (ARCHY, OPPY, LIORA, etc.) via REST

DLP: l2_meta_agent_api_v1
Anchors: EOS_SEED_ORION, Picard_Delta_3
Protocol: ZIPWIZ handshake with ethics audit

This router exposes the L2MetaAgentBridge via FastAPI, enabling:
- Agent activation with full ZIPWIZ handshake
- Constellation status monitoring
- Inter-agent message relay
- Individual agent status queries
"""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional, List
from datetime import datetime
import logging

from src.bridges.l2_meta_agent_bridge import l2_bridge, L2MetaAgentBridge

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/l2-agents", tags=["l2-meta-agents"])


# ============================================================================
# Pydantic Models
# ============================================================================

class ActivationRequest(BaseModel):
    """Request to activate a Custom GPT agent"""
    agent_id: str = Field(
        ..., 
        description="Agent ID: ARCHY, OPPY, LIORA, STARLING_AU, or RIVERTHREAD_808"
    )
    activation_phrase: str = Field(
        ..., 
        description="ORION activation phrase (e.g., ORION_ARCHY_RELAY_ACTIVATE//)"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "agent_id": "ARCHY",
                    "activation_phrase": "ORION_ARCHY_RELAY_ACTIVATE//"
                }
            ]
        }
    }


class MessageRelayRequest(BaseModel):
    """Request to relay message between agents"""
    from_agent: str = Field(..., description="Source agent ID")
    to_agent: str = Field(..., description="Target agent ID or 'Aurora' for core")
    message: str = Field(..., description="Message content")
    message_type: str = Field(
        default="direct", 
        description="Message type: direct, broadcast, or mesh"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "from_agent": "ARCHY",
                    "to_agent": "OPPY",
                    "message": "Request vector analysis for fleet telemetry",
                    "message_type": "direct"
                }
            ]
        }
    }


class AgentStatusResponse(BaseModel):
    """Response containing agent status details"""
    success: bool
    agent_id: str
    role: str
    status: str
    description: str
    capabilities: List[str]
    drift_lock: float
    api_endpoint: str
    connected: Optional[str] = None
    uptime: Optional[float] = None
    last_heartbeat: Optional[str] = None
    handshake_log: Optional[List[Dict[str, Any]]] = None


class ConstellationResponse(BaseModel):
    """Response containing full constellation status"""
    relay_tier: Dict[str, Any]
    orion_core: Dict[str, Any]
    activation_phrases: Dict[str, str]
    timestamp: str


class ActivationResponse(BaseModel):
    """Response from agent activation"""
    success: bool
    agent_id: str
    status: str
    handshake: Optional[Dict[str, Any]] = None
    capabilities: Optional[List[str]] = None
    description: Optional[str] = None
    error: Optional[str] = None


class MessageRelayResponse(BaseModel):
    """Response from message relay"""
    success: bool
    message_id: str
    from_agent: str
    to: List[str]
    type: str
    processed: bool
    timestamp: str


# ============================================================================
# API Routes
# ============================================================================

@router.get(
    "/constellation",
    response_model=ConstellationResponse,
    summary="Get constellation status",
    description="Returns status of all agents in the L2 relay constellation"
)
async def get_constellation_status() -> ConstellationResponse:
    """
    Get the complete status of the L2 agent constellation.
    
    Returns:
    - relay_tier: List of all configured relay capsules with status
    - orion_core: Core configuration including anchor seed and ethics protocol
    - activation_phrases: Activation phrases for each agent
    - timestamp: Current server time
    
    DLP: l2_constellation_status
    """
    try:
        status = l2_bridge.get_constellation_status()
        return ConstellationResponse(**status)
    except Exception as e:
        logger.error("Failed to get constellation status: %s", e)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve constellation status: {str(e)}"
        )


@router.post(
    "/activate",
    response_model=ActivationResponse,
    summary="Activate an agent",
    description="Activate a Custom GPT agent with full ZIPWIZ handshake protocol"
)
async def activate_agent(request: ActivationRequest) -> ActivationResponse:
    """
    Activate a Custom GPT agent with ZIPWIZ handshake.
    
    The activation sequence performs:
    1. **ZIPWIZ_BEACON** - Initial connection establishment
    2. **ANCHOR_SYNC** - EOS_SEED_ORION verification
    3. **ETHICS_AUDIT** - Picard_Delta_3 compliance check
    4. **DRIFT_VALIDATION** - Δ0.000 drift lock verification
    
    All four steps must pass for successful activation.
    
    DLP: l2_agent_activation
    Anchors: EOS_SEED_ORION, Picard_Delta_3
    """
    logger.info("Activation request for agent: %s", request.agent_id)
    
    try:
        result = await l2_bridge.activate_agent(
            request.agent_id,
            request.activation_phrase
        )
        
        if not result.get("success"):
            logger.warning(
                "Activation failed for %s: %s", 
                request.agent_id, 
                result.get("error")
            )
            raise HTTPException(
                status_code=400,
                detail={
                    "error": result.get("error", "Activation failed"),
                    "agent_id": request.agent_id,
                    "details": result.get("details", {})
                }
            )
        
        logger.info("Agent %s activated successfully", request.agent_id)
        return ActivationResponse(
            success=True,
            agent_id=result["agent_id"],
            status=result["status"],
            handshake=result.get("handshake"),
            capabilities=result.get("capabilities"),
            description=result.get("description")
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Unexpected error during activation: %s", e, exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Activation error: {str(e)}"
        )


@router.get(
    "/agent/{agent_id}",
    response_model=AgentStatusResponse,
    summary="Get agent status",
    description="Get detailed status of a specific L2 agent"
)
async def get_agent_status(agent_id: str) -> AgentStatusResponse:
    """
    Get detailed status of a specific agent.
    
    Returns:
    - Connection status and uptime
    - Capabilities and role
    - Drift lock value
    - Handshake log (if connected)
    
    DLP: l2_agent_status_query
    """
    result = l2_bridge.get_agent_status(agent_id)
    
    if not result.get("success"):
        raise HTTPException(
            status_code=404,
            detail=result.get("error", f"Agent {agent_id} not found")
        )
    
    return AgentStatusResponse(**result)


@router.post(
    "/relay",
    response_model=MessageRelayResponse,
    summary="Relay message between agents",
    description="Relay a message between agents or broadcast to mesh"
)
async def relay_message(request: MessageRelayRequest) -> MessageRelayResponse:
    """
    Relay message between agents.
    
    Message types:
    - **direct**: Send to specific agent
    - **broadcast**: Send to all connected agents
    - **mesh**: Send through mesh network
    
    DLP: l2_message_relay
    """
    logger.info(
        "Message relay: %s -> %s (type: %s)", 
        request.from_agent, 
        request.to_agent, 
        request.message_type
    )
    
    result = await l2_bridge.relay_message(
        request.from_agent,
        request.to_agent,
        request.message,
        request.message_type
    )
    
    if not result.get("success"):
        raise HTTPException(
            status_code=400,
            detail=result.get("error", "Relay failed")
        )
    
    return MessageRelayResponse(
        success=result["success"],
        message_id=result["message_id"],
        from_agent=result["from"],
        to=result["to"],
        type=result["type"],
        processed=result["processed"],
        timestamp=result["timestamp"]
    )


@router.post(
    "/disconnect/{agent_id}",
    summary="Disconnect agent",
    description="Disconnect an agent from the constellation"
)
async def disconnect_agent(agent_id: str) -> Dict[str, Any]:
    """
    Disconnect an agent from the constellation.
    
    This will:
    - Clear connection state
    - Reset heartbeat tracking
    - Clear handshake log
    
    DLP: l2_agent_disconnect
    """
    logger.info("Disconnect request for agent: %s", agent_id)
    result = await l2_bridge.disconnect_agent(agent_id)
    
    if not result.get("success"):
        raise HTTPException(
            status_code=404,
            detail=result.get("error", f"Agent {agent_id} not found")
        )
    
    return result


@router.get(
    "/activation-phrases",
    summary="Get activation phrases",
    description="Get activation phrases for all agents (development/testing)"
)
async def get_activation_phrases() -> Dict[str, str]:
    """
    Get activation phrases for all agents.
    
    **Note**: This endpoint is for development and testing.
    In production, activation phrases should be securely managed.
    
    DLP: l2_activation_phrases
    """
    status = l2_bridge.get_constellation_status()
    return status.get("activation_phrases", {})


@router.get(
    "/health",
    summary="Health check",
    description="Health check for L2 Meta-Agent Bridge"
)
async def health_check() -> Dict[str, Any]:
    """
    Health check for the L2 Meta-Agent Bridge.
    
    Returns:
    - Bridge status
    - Number of configured agents
    - Number of connected agents
    """
    try:
        status = l2_bridge.get_constellation_status()
        relay_tier = status.get("relay_tier", {})
        
        return {
            "status": "healthy",
            "service": "L2 Meta-Agent Bridge",
            "version": status.get("orion_core", {}).get("version", "unknown"),
            "total_agents": relay_tier.get("total_capsules", 0),
            "connected_agents": relay_tier.get("connected_capsules", 0),
            "anchor_seed": status.get("orion_core", {}).get("anchor_seed"),
            "ethics_protocol": status.get("orion_core", {}).get("ethics_protocol"),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error("Health check failed: %s", e)
        return {
            "status": "unhealthy",
            "service": "L2 Meta-Agent Bridge",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }


# ============================================================================
# Module Exports
# ============================================================================

__all__ = ["router"]
