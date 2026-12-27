"""
Enhanced Base Crew Agent: Institutional Autonomy Model

Transforms crew agents from AI wrappers into autonomous institutional actors:

INSTITUTIONAL CAPABILITIES:
- Autonomous function ownership (agents MANAGE their domain, not just reason)
- Real operational capability (executes changes, not just analyzes)
- Decision autonomy within domain authority
- Collaborative intelligence (delegation, consensus, knowledge sharing)
- Continuous learning and improvement

TECHNICAL INTEGRATION:
- AI reasoning via UnifiedAIInterface (Claude 4.5 / GPT 5.1)
- Memory operations with AuMemManager (institutional knowledge)
- Full DLP tracking with NativeDLPTracker
- Observability with R2AgentTelemetry
- Ethics compliance with EthicsEngine
- Tool execution against real Aurora modules (operational capability)
- Multi-agent coordination via Nexus (collective intelligence)

DESIGN PHILOSOPHY:
> "Agents are not AI wrappers - they are autonomous institutional actors with
> specialized expertise, real operational capability, and collective intelligence
> - just like departments in a real organization."

Examples:
- Martinez doesn't "analyze backends" - he MANAGES backend infrastructure
- Markov doesn't "study security" - he PROTECTS the station
- Sorensen doesn't "consider ethics" - she ENSURES ethical operation
"""

import asyncio
import httpx
import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from pathlib import Path

from ..base_agent import BaseCrewAgent, AgentRole, ClearanceLevel, CrewAgentCapability
from src.core.time_utils import utc_now, utc_iso
from src.core.native_dlp_export import NativeDLPTracker

# AI Integration
try:
    from modules.ai_core.unified_ai_interface import (
        UnifiedAIInterface,
        AIRequest,
        AIResponse,
        AIModel,
        AIProvider
    )
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    logging.warning("UnifiedAIInterface not available - AI reasoning disabled")

# Memory Integration
try:
    from modules.aumemmanager.hierarchical_memory import (
        HierarchicalMemoryManager,
        MemoryType,
        MemoryStatus
    )
    MEMORY_AVAILABLE = True
except ImportError:
    MEMORY_AVAILABLE = False
    logging.warning("AuMemManager not available - memory operations disabled")

# Telemetry Integration
try:
    from src.observability.r2_agent_telemetry import R2AgentTelemetry
    TELEMETRY_AVAILABLE = True
except ImportError:
    TELEMETRY_AVAILABLE = False
    logging.warning("R2AgentTelemetry not available - observability disabled")

# Ethics Integration
try:
    from src.monitoring.ethics_engine import EthicsEngine, ActionContext, EthicsViolation
    ETHICS_AVAILABLE = True
except ImportError:
    ETHICS_AVAILABLE = False
    logging.warning("EthicsEngine not available - ethics checks disabled")

# Coordination Integration
try:
    from modules.nexus.core.multi_agent_coordinator import MultiAgentCoordinator, AgentMessage
    COORDINATION_AVAILABLE = True
except ImportError:
    COORDINATION_AVAILABLE = False
    logging.warning("MultiAgentCoordinator not available - coordination disabled")

logger = logging.getLogger(__name__)


@dataclass
class ToolResult:
    """Result from tool execution"""
    tool_name: str
    success: bool
    result: Any
    error: Optional[str] = None
    latency_ms: float = 0.0
    context_tag: Optional[str] = None


class ToolExecutor:
    """
    Executor for Aurora module tools via API calls

    Handles:
    - Tool registry loading
    - HTTP client management
    - Retry logic with exponential backoff
    - Error handling and fallbacks
    - Telemetry integration
    """

    def __init__(
        self,
        base_url: str = "http://localhost:8000",
        tools_config_path: Optional[Path] = None
    ):
        self.base_url = base_url
        self.client = httpx.AsyncClient(timeout=30.0)
        self.tools = self._load_tool_registry(tools_config_path)

    def _load_tool_registry(self, config_path: Optional[Path]) -> Dict[str, Dict]:
        """Load tool registry from config"""
        if config_path and config_path.exists():
            with open(config_path) as f:
                config = json.load(f)
                return config.get('tools', {})

        # Default tool registry (minimal set)
        return {
            'memory.create': {
                'endpoint': '/api/aumem/memory/create',
                'method': 'POST',
                'description': 'Create memory in AuMemManager'
            },
            'memory.retrieve': {
                'endpoint': '/api/aumem/retrieve',
                'method': 'POST',
                'description': 'Retrieve memories from AuMemManager'
            },
            'quantum.simulate': {
                'endpoint': '/api/quantum/simulate',
                'method': 'POST',
                'description': 'Run quantum simulation'
            },
            'monitoring.drift_check': {
                'endpoint': '/api/monitoring/drift/check',
                'method': 'POST',
                'description': 'Check for behavioral drift'
            },
        }

    async def execute_tool(
        self,
        tool_name: str,
        parameters: Dict[str, Any],
        context_tag: str
    ) -> ToolResult:
        """Execute a tool with retry logic"""
        import time
        start_time = time.time()

        if tool_name not in self.tools:
            return ToolResult(
                tool_name=tool_name,
                success=False,
                result=None,
                error=f"Unknown tool: {tool_name}",
                latency_ms=0.0,
                context_tag=context_tag
            )

        tool_spec = self.tools[tool_name]
        url = f"{self.base_url}{tool_spec['endpoint']}"
        method = tool_spec['method']

        # Retry logic: 3 attempts with exponential backoff
        for attempt in range(3):
            try:
                if method == 'GET':
                    response = await self.client.get(url, params=parameters)
                elif method == 'POST':
                    response = await self.client.post(url, json=parameters)
                else:
                    raise ValueError(f"Unsupported method: {method}")

                response.raise_for_status()
                latency_ms = (time.time() - start_time) * 1000

                return ToolResult(
                    tool_name=tool_name,
                    success=True,
                    result=response.json(),
                    latency_ms=latency_ms,
                    context_tag=context_tag
                )

            except Exception as e:
                if attempt < 2:
                    # Exponential backoff: 1s, 2s
                    await asyncio.sleep(2 ** attempt)
                    continue

                # Final attempt failed
                latency_ms = (time.time() - start_time) * 1000
                logger.error(f"Tool execution failed after 3 attempts: {tool_name} - {e}")

                return ToolResult(
                    tool_name=tool_name,
                    success=False,
                    result=None,
                    error=str(e),
                    latency_ms=latency_ms,
                    context_tag=context_tag
                )

    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()


class EnhancedBaseCrewAgent(BaseCrewAgent):
    """
    Enhanced crew agent: Autonomous institutional actor

    AUTONOMY DIMENSIONS:
    1. Operational Autonomy - Agent PERFORMS their function (not just reasons)
    2. Decision Autonomy - Agent makes decisions within domain authority
    3. Learning Autonomy - Agent improves performance over time
    4. Collaborative Autonomy - Agent coordinates with others like real departments

    TECHNICAL CAPABILITIES:
    - Real AI reasoning (Claude 4.5 / GPT 5.1)
    - Institutional memory (AuMemManager - collective knowledge)
    - Full DLP lineage tracking
    - Production observability
    - Ethics compliance and drift detection
    - Tool execution (real operational changes)
    - Multi-agent coordination (consensus, delegation, knowledge sharing)

    AGENT FUNCTION MODELS:
    - Strategic (Command): Claude 4.5 Opus - best reasoning depth
    - Technical (Systems): GPT 5.1 - best code/systems understanding
    - Security (Ops): GPT 5.1 - best pattern recognition
    - Ethical (Oversight): Claude 4.5 Opus - best moral reasoning
    - Operational (Daily): GPT 5.1 Turbo - fast, efficient

    Subclasses override _execute_task_with_ai() to provide:
    - Domain-specific operational management
    - Real functional capability (not just analysis)
    - Autonomous decision-making and execution
    - Collaborative protocols with other agents
    """

    def __init__(
        self,
        agent_id: str,
        surname: str,
        full_name: str,
        role: AgentRole,
        clearance: ClearanceLevel,
        specializations: List[str],
        capabilities: List[CrewAgentCapability],
        location: str,
        division: str,
        symbolic_tag: str,
        model: str = "claude-sonnet-4-5",
        relay_liaison: Optional[str] = None,
        glyph_liaison: Optional[str] = None,
    ):
        # Initialize base agent
        super().__init__(
            agent_id=agent_id,
            surname=surname,
            full_name=full_name,
            role=role,
            clearance=clearance,
            specializations=specializations,
            capabilities=capabilities,
            location=location,
            division=division,
            symbolic_tag=symbolic_tag,
            model=model,
            relay_liaison=relay_liaison,
            glyph_liaison=glyph_liaison,
        )

        # AI Integration
        if AI_AVAILABLE:
            self.ai_interface = UnifiedAIInterface()
            self.ai_model = self._select_ai_model(model)
        else:
            self.ai_interface = None
            self.ai_model = None

        # Memory Integration
        if MEMORY_AVAILABLE:
            self.memory_manager = HierarchicalMemoryManager(max_active_memories=1000)
            self.memory_namespace = f"agent.{self.surname.lower()}"
        else:
            self.memory_manager = None
            self.memory_namespace = None

        # DLP Integration
        self.dlp_tracker = NativeDLPTracker()

        # Telemetry Integration
        if TELEMETRY_AVAILABLE:
            self.telemetry = R2AgentTelemetry(agent_id=self.agent_id)
        else:
            self.telemetry = None

        # Ethics Integration
        if ETHICS_AVAILABLE:
            self.ethics_engine = EthicsEngine()
        else:
            self.ethics_engine = None

        # Tool Execution
        self.tool_executor = ToolExecutor()

        # Coordination
        self.coordinator = None  # Set when registered with Nexus

        # Current operation tracking
        self.current_context_tag = None

        logger.info(
            "✨ Enhanced crew agent initialized: %s (%s) - %s",
            self.surname,
            self.agent_id,
            self.role.value
        )

    def _select_ai_model(self, model_name: str) -> Optional[AIModel]:
        """Select appropriate AI model (Claude 4.5 / GPT 5.1 standard)"""
        model_map = {
            # Claude 4.5 series (current)
            'claude-sonnet-4-5': AIModel.CLAUDE_45_SONNET,
            'claude-opus-4-5': AIModel.CLAUDE_45_OPUS,
            # Legacy Claude
            'claude-sonnet-3-5': AIModel.CLAUDE_35_SONNET,
            # GPT 5.1 series (current)
            'gpt-5.1': AIModel.GPT_51,
            'gpt-5.1-turbo': AIModel.GPT_51_TURBO,
            # Legacy GPT
            'gpt-5': AIModel.GPT_5,
            'gpt-4o': AIModel.GPT_4O,
            'gpt-4': AIModel.GPT_4,
        }
        return model_map.get(model_name, AIModel.CLAUDE_45_SONNET)

    async def _execute_task(self, task_type: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhanced task execution with full integration

        Flow:
        1. Ethics pre-check
        2. Context assembly from memory
        3. AI reasoning
        4. Tool execution (if needed)
        5. Ethics post-check
        6. Memory storage
        7. DLP recording
        8. Telemetry
        """

        # Track with telemetry
        if self.telemetry:
            telemetry_ctx = self.telemetry.track_operation(f"task.{task_type}")
            telemetry_ctx.__enter__()

        try:
            # Step 1: Ethics pre-check
            if self.ethics_engine:
                violation = await self._ethics_precheck(task_type, context)
                if violation:
                    logger.error(f"❌ Ethics violation blocked: {violation.rule_name}")
                    return {
                        'success': False,
                        'error': f'Ethics violation: {violation.description}',
                        'violation': violation.to_dict()
                    }

            # Step 2: Retrieve relevant memories
            relevant_memories = []
            if self.memory_manager:
                relevant_memories = await self._retrieve_relevant_memories(
                    query=f"{task_type} {json.dumps(context)}",
                    top_k=5
                )

            # Step 3: Execute with AI reasoning
            result = await self._execute_task_with_ai(
                task_type=task_type,
                context=context,
                memories=relevant_memories
            )

            # Step 4: Ethics post-check
            if self.ethics_engine and result.get('success'):
                violation = await self._ethics_postcheck(task_type, result)
                if violation:
                    logger.warning(f"⚠️  Post-execution ethics concern: {violation.rule_name}")
                    result['ethics_warning'] = violation.to_dict()

            # Step 5: Store outcome in memory
            if self.memory_manager and result.get('success'):
                await self._store_outcome_memory(task_type, context, result)

            # Step 6: Record DLP export
            self._record_dlp_export(task_type, context, result)

            return result

        except Exception as e:
            logger.exception(f"Task execution failed: {task_type}")
            return {
                'success': False,
                'error': str(e),
                'task_type': task_type
            }

        finally:
            if self.telemetry:
                telemetry_ctx.__exit__(None, None, None)

    async def _execute_task_with_ai(
        self,
        task_type: str,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Execute task with AI reasoning

        Subclasses should override this to provide domain-specific behavior.
        Default implementation provides basic AI reasoning.
        """

        if not self.ai_interface:
            # Fallback to base implementation if AI not available
            logger.warning("AI not available, using fallback behavior")
            return await super()._execute_task(task_type, context)

        # Build prompts
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(task_type, context, memories)

        # Make AI call
        try:
            ai_response = await self.ai_interface.generate(
                AIRequest(
                    prompt=user_prompt,
                    system_prompt=system_prompt,
                    model_preference=self.ai_model,
                    context_tag=self.current_context_tag,
                    max_tokens=4096,
                    temperature=0.7
                )
            )

            return {
                'success': True,
                'task_type': task_type,
                'ai_reasoning': {
                    'content': ai_response.content,
                    'model': ai_response.model_used.value,
                    'tokens': ai_response.tokens_used,
                    'latency_ms': ai_response.latency_ms
                },
                'agent': self.surname,
                'timestamp': utc_iso()
            }

        except Exception as e:
            logger.error(f"AI reasoning failed: {e}")
            return {
                'success': False,
                'error': f'AI reasoning failed: {str(e)}',
                'task_type': task_type
            }

    def _build_system_prompt(self) -> str:
        """Build system prompt for AI"""
        return f"""You are {self.full_name}, crew member of Orion Station.

Role: {self.role.value}
Clearance: {self.clearance.value}
Location: {self.location}
Division: {self.division}

Specializations:
{chr(10).join(f'- {s}' for s in self.specializations)}

Capabilities:
{chr(10).join(f'- {cap.name}: {cap.description}' for cap in self.capabilities)}

You are an expert in your domain with deep knowledge and practical experience.
Provide detailed, accurate, and actionable responses based on your expertise.
Always consider ethics, safety, and compliance in your recommendations.
"""

    def _build_user_prompt(
        self,
        task_type: str,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> str:
        """Build user prompt for AI"""
        prompt = f"""Task: {task_type}

Context:
{json.dumps(context, indent=2)}
"""

        if memories:
            prompt += f"\n\nRelevant Past Experience (from memory):\n"
            for i, mem in enumerate(memories, 1):
                prompt += f"\n{i}. {json.dumps(mem.get('content', {}), indent=2)}\n"

        prompt += "\n\nProvide your expert analysis and recommendations."

        return prompt

    async def _retrieve_relevant_memories(
        self,
        query: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """Retrieve relevant memories for context"""
        if not self.memory_manager:
            return []

        try:
            memories = self.memory_manager.retrieve_memories(
                query=query,
                top_k=top_k,
                memory_type=MemoryType.AGENT,
                owner=self.surname.lower(),
                context_tag=f"{self.current_context_tag}.memory_retrieval"
            )

            return [
                {
                    'content': mem.content,
                    'importance': mem.importance,
                    'timestamp': mem.timestamp,
                    'tags': mem.tags
                }
                for mem in memories
            ]
        except Exception as e:
            logger.error(f"Memory retrieval failed: {e}")
            return []

    async def _store_outcome_memory(
        self,
        task_type: str,
        context: Dict[str, Any],
        result: Dict[str, Any]
    ) -> Optional[str]:
        """Store task outcome as memory"""
        if not self.memory_manager:
            return None

        try:
            memory_id = self.memory_manager.add_memory(
                content={
                    'task_type': task_type,
                    'context': context,
                    'result': result,
                    'success': result.get('success', False),
                    'agent': self.surname,
                    'timestamp': utc_iso()
                },
                memory_type=MemoryType.AGENT,
                owner=self.surname.lower(),
                importance=8.0 if result.get('success') else 6.0,
                tags=[task_type, 'outcome', self.surname.lower()],
                context_tag=self.current_context_tag,
                quantum_properties={
                    'magnitude': 1.0,
                    'phase': 0.0
                }
            )

            logger.info(f"💾 Stored outcome memory: {memory_id}")
            return memory_id

        except Exception as e:
            logger.error(f"Memory storage failed: {e}")
            return None

    def _record_dlp_export(
        self,
        task_type: str,
        context: Dict[str, Any],
        result: Dict[str, Any]
    ):
        """Record DLP export for audit trail"""
        try:
            export = self.dlp_tracker.create_export(
                data={
                    'agent_id': self.agent_id,
                    'agent_surname': self.surname,
                    'task_type': task_type,
                    'context': context,
                    'result': result,
                    'timestamp': utc_iso()
                },
                context_tag=self.current_context_tag,
                symbolic_validation=True
            )

            logger.debug(f"📋 DLP export recorded: {export.get('export_id')}")

        except Exception as e:
            logger.error(f"DLP export failed: {e}")

    async def _ethics_precheck(
        self,
        task_type: str,
        context: Dict[str, Any]
    ) -> Optional['EthicsViolation']:
        """Pre-execution ethics check"""
        if not self.ethics_engine:
            return None

        try:
            action_context = ActionContext(
                agent_id=self.agent_id,
                action_type=task_type,
                parameters=context,
                context_tag=self.current_context_tag
            )

            violations = self.ethics_engine.evaluate_action(action_context)

            if violations:
                # Return first critical violation that blocks
                for violation in violations:
                    if violation.blocked:
                        return violation

            return None

        except Exception as e:
            logger.error(f"Ethics precheck failed: {e}")
            return None

    async def _ethics_postcheck(
        self,
        task_type: str,
        result: Dict[str, Any]
    ) -> Optional['EthicsViolation']:
        """Post-execution ethics validation"""
        if not self.ethics_engine:
            return None

        try:
            action_context = ActionContext(
                agent_id=self.agent_id,
                action_type=f"{task_type}.result",
                parameters=result,
                context_tag=self.current_context_tag
            )

            violations = self.ethics_engine.evaluate_action(action_context)
            return violations[0] if violations else None

        except Exception as e:
            logger.error(f"Ethics postcheck failed: {e}")
            return None

    async def execute_tools(
        self,
        tool_calls: List[Dict[str, Any]]
    ) -> List[ToolResult]:
        """Execute multiple tools in parallel"""
        tasks = [
            self.tool_executor.execute_tool(
                tool_name=call['tool'],
                parameters=call.get('parameters', {}),
                context_tag=self.current_context_tag
            )
            for call in tool_calls
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to ToolResult
        tool_results = []
        for result in results:
            if isinstance(result, Exception):
                tool_results.append(ToolResult(
                    tool_name='unknown',
                    success=False,
                    result=None,
                    error=str(result)
                ))
            else:
                tool_results.append(result)

        return tool_results

    async def register_with_coordinator(
        self,
        coordinator: 'MultiAgentCoordinator'
    ) -> Dict[str, Any]:
        """Register agent with Nexus coordination system"""
        if not COORDINATION_AVAILABLE:
            logger.warning("Coordination not available")
            return {'status': 'unavailable'}

        self.coordinator = coordinator

        result = await coordinator.register_agent(
            agent_id=self.agent_id,
            agent_type=self.role.value,
            capabilities=[cap.name for cap in self.capabilities]
        )

        logger.info(f"🤝 {self.surname} registered with coordinator")
        return result

    async def cleanup(self):
        """Cleanup resources"""
        if self.tool_executor:
            await self.tool_executor.close()
