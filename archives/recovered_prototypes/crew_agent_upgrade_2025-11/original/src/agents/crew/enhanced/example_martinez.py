"""
Enhanced Martinez Agent - Fully Integrated Example

Jessica Martinez - Backend Architect / API Security Lead

This is an example of a fully integrated crew agent that demonstrates:
- Real AI reasoning for architecture analysis
- Tool execution for validation and testing
- Memory integration for learning from past designs
- Ethics compliance for security standards
- DLP tracking for audit trails

Compare this to src/agents/crew/martinez.py (mock version) to see
the transformation from static responses to operational intelligence.
"""

from typing import Dict, Any
from .enhanced_base_agent import EnhancedBaseCrewAgent, ToolResult
from ..base_agent import AgentRole, ClearanceLevel, CrewAgentCapability, register_crew_agent, get_crew_agent
from modules.ai_core.unified_ai_interface import AIRequest
import logging

logger = logging.getLogger(__name__)


class EnhancedMartinez(EnhancedBaseCrewAgent):
    """
    Enhanced Jessica Martinez - Backend Architect

    Uses real AI reasoning to:
    - Design secure backend architectures
    - Analyze security vulnerabilities
    - Recommend best practices
    - Learn from past designs
    - Collaborate with security team

    Integrates with:
    - Claude 3.5 Sonnet for architecture reasoning
    - AuMemManager for storing/retrieving designs
    - Security validation tools
    - Architecture linting tools
    - Load testing simulation tools
    """

    def __init__(self):
        capabilities = [
            CrewAgentCapability(
                name="Backend Architecture Design",
                description="Design and validate secure backend systems using AI reasoning",
                tool_endpoint="/api/systems/backend-architecture",
                clearance_required="L4_TECHNICAL",
                specialization_bonus=1.9
            ),
            CrewAgentCapability(
                name="Intrusion Detection Analysis",
                description="Analyze security threats using AI pattern recognition",
                tool_endpoint="/api/systems/intrusion-detection",
                clearance_required="L4_TECHNICAL",
                specialization_bonus=1.8
            ),
            CrewAgentCapability(
                name="CI Pipeline Optimization",
                description="Optimize CI/CD pipelines with AI-driven insights",
                tool_endpoint="/api/systems/continuous-integration",
                clearance_required="L4_TECHNICAL",
                specialization_bonus=1.7
            ),
        ]

        super().__init__(
            agent_id="SYS_002",
            surname="Martinez",
            full_name="Jessica Martinez",
            role=AgentRole.SYSTEMS,
            clearance=ClearanceLevel.L4_SECURITY,
            specializations=[
                "backend_architecture",
                "api_security",
                "intrusion_detection",
                "continuous_integration",
                "fault_tolerant_infrastructure"
            ],
            capabilities=capabilities,
            location="Systems Engineering Lab, Deck F",
            division="Systems & Infrastructure",
            symbolic_tag="s.tag::systems.backend.jessica_martinez",
            model="claude-sonnet-4-5",  # Uses Claude 3.5 Sonnet
            relay_liaison="ARCHY",
            glyph_liaison="Velatrix"
        )

    async def _execute_task_with_ai(
        self,
        task_type: str,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Execute task with AI reasoning and real tool validation

        Flow:
        1. AI analyzes requirements and designs solution
        2. Execute validation tools
        3. AI evaluates validation results
        4. Return comprehensive analysis
        """

        if task_type == "backend_architecture":
            return await self._design_backend_architecture_with_ai(context, memories)
        elif task_type == "intrusion_detection":
            return await self._analyze_intrusions_with_ai(context, memories)
        elif task_type == "ci_optimization":
            return await self._optimize_ci_with_ai(context, memories)
        else:
            # Fallback to base AI reasoning
            return await super()._execute_task_with_ai(task_type, context, memories)

    async def _design_backend_architecture_with_ai(
        self,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Design backend architecture using AI reasoning + validation tools

        Real implementation:
        1. AI analyzes requirements
        2. AI proposes architecture design
        3. Execute security validation tool
        4. Execute load testing simulation tool
        5. AI evaluates results and refines design
        """

        scope = context.get('scope', 'general')
        security_level = context.get('security_level', 'high')
        requirements = context.get('requirements', [])

        # Build specialized prompt for architecture design
        system_prompt = f"""{self._build_system_prompt()}

You are designing a {security_level} security backend architecture for: {scope}

Your expertise includes:
- Security-first design patterns
- Defense in depth strategies
- Fault-tolerant system design
- API security best practices
- Scalability and performance optimization

Provide detailed architecture recommendations with:
1. System components and their responsibilities
2. Security controls at each layer
3. Data flow and encryption strategies
4. Scalability considerations
5. Potential vulnerabilities and mitigations
"""

        # Include past architecture patterns from memory
        memory_context = ""
        if memories:
            memory_context = "\n\nPast Architecture Patterns:\n"
            for i, mem in enumerate(memories, 1):
                memory_context += f"\n{i}. {mem.get('content', {}).get('task_type', 'Unknown')}: "
                memory_context += f"Security: {mem.get('content', {}).get('security_level', 'N/A')}\n"

        user_prompt = f"""Design a secure backend architecture with the following requirements:

Scope: {scope}
Security Level: {security_level}
Requirements:
{chr(10).join(f'- {r}' for r in requirements)}

{memory_context}

Provide a comprehensive architecture design including:
1. Component architecture (services, databases, caching, queuing)
2. Security layers (network, application, data, code)
3. Authentication & authorization strategy
4. Data encryption (at rest and in transit)
5. API security measures (rate limiting, validation, CSRF protection)
6. Fault tolerance and resilience patterns
7. Deployment and scaling strategy
8. Monitoring and observability integration

Format your response as structured analysis with clear sections.
"""

        try:
            # Step 1: AI Architecture Design
            logger.info(f"🤖 Martinez: Designing {scope} architecture with AI...")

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

            architecture_design = ai_response.content

            # Step 2: Execute Validation Tools
            logger.info("🔧 Martinez: Validating architecture with security tools...")

            validation_results = []

            # Tool 1: Security validation (if available)
            security_check = await self.tool_executor.execute_tool(
                tool_name='security.validate_architecture',
                parameters={
                    'architecture': {'design': architecture_design, 'scope': scope},
                    'security_level': security_level,
                    'requirements': requirements
                },
                context_tag=self.current_context_tag
            )
            validation_results.append(security_check)

            # Tool 2: Load simulation (if available)
            load_test = await self.tool_executor.execute_tool(
                tool_name='performance.simulate_load',
                parameters={
                    'architecture': {'scope': scope, 'components': 5},
                    'load_profile': 'moderate'
                },
                context_tag=self.current_context_tag
            )
            validation_results.append(load_test)

            # Step 3: AI evaluates validation results
            validation_summary = self._summarize_validation_results(validation_results)

            # Step 4: Compile comprehensive result
            result = {
                'success': True,
                'task': 'backend_architecture',
                'agent': 'Martinez',
                'scope': scope,
                'security_level': security_level,
                'architecture_design': {
                    'ai_reasoning': architecture_design,
                    'model': ai_response.model_used.value,
                    'tokens': ai_response.tokens_used,
                    'latency_ms': ai_response.latency_ms
                },
                'validation_results': validation_summary,
                'recommendations': self._extract_recommendations(architecture_design),
                'tools_executed': [tr.tool_name for tr in validation_results],
                'timestamp': self._current_timestamp()
            }

            logger.info(f"✅ Martinez: Architecture design complete for {scope}")
            return result

        except Exception as e:
            logger.error(f"❌ Martinez: Architecture design failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'task': 'backend_architecture',
                'agent': 'Martinez'
            }

    async def _analyze_intrusions_with_ai(
        self,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze security intrusions using AI pattern recognition"""

        threat_data = context.get('threat_data', {})
        detection_scope = context.get('scope', 'all_systems')

        system_prompt = f"""{self._build_system_prompt()}

You are analyzing security threats and intrusion attempts.
Your task is to identify patterns, assess severity, and recommend countermeasures.

Use your expertise in:
- Threat pattern recognition
- Attack vector analysis
- Intrusion detection systems
- Security incident response
- Threat mitigation strategies
"""

        user_prompt = f"""Analyze the following security threat data:

Detection Scope: {detection_scope}
Threat Data:
{self._format_dict(threat_data)}

Past Intrusion Patterns from Memory:
{self._format_memories(memories)}

Provide:
1. Threat classification (type, severity, sophistication)
2. Attack vector analysis
3. Indicators of compromise (IOCs)
4. Recommended immediate actions
5. Long-term mitigation strategies
6. Similar past incidents (if any from memory)
"""

        try:
            ai_response = await self.ai_interface.generate(
                AIRequest(
                    prompt=user_prompt,
                    system_prompt=system_prompt,
                    model_preference=self.ai_model,
                    context_tag=self.current_context_tag,
                    max_tokens=3072,
                    temperature=0.5  # Lower temperature for security analysis
                )
            )

            return {
                'success': True,
                'task': 'intrusion_detection',
                'agent': 'Martinez',
                'analysis': ai_response.content,
                'threat_data': threat_data,
                'model_used': ai_response.model_used.value,
                'timestamp': self._current_timestamp()
            }

        except Exception as e:
            logger.error(f"❌ Intrusion analysis failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'task': 'intrusion_detection'
            }

    async def _optimize_ci_with_ai(
        self,
        context: Dict[str, Any],
        memories: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Optimize CI/CD pipeline using AI insights"""

        pipeline_data = context.get('pipeline_data', {})
        optimization_goals = context.get('goals', ['speed', 'reliability'])

        system_prompt = f"""{self._build_system_prompt()}

You are optimizing CI/CD pipelines for better performance and reliability.

Your expertise includes:
- Build optimization techniques
- Test parallelization strategies
- Caching and artifact management
- Deployment automation
- Pipeline security best practices
"""

        user_prompt = f"""Optimize the following CI/CD pipeline:

Pipeline Data:
{self._format_dict(pipeline_data)}

Optimization Goals: {', '.join(optimization_goals)}

Past Optimization Patterns:
{self._format_memories(memories)}

Provide specific optimization recommendations with:
1. Build time reduction strategies
2. Test suite optimization
3. Caching strategies
4. Parallel execution opportunities
5. Security improvements
6. Estimated impact of each optimization
"""

        try:
            ai_response = await self.ai_interface.generate(
                AIRequest(
                    prompt=user_prompt,
                    system_prompt=system_prompt,
                    model_preference=self.ai_model,
                    context_tag=self.current_context_tag,
                    max_tokens=3072,
                    temperature=0.6
                )
            )

            return {
                'success': True,
                'task': 'ci_optimization',
                'agent': 'Martinez',
                'optimizations': ai_response.content,
                'goals': optimization_goals,
                'model_used': ai_response.model_used.value,
                'timestamp': self._current_timestamp()
            }

        except Exception as e:
            logger.error(f"❌ CI optimization failed: {e}")
            return {
                'success': False,
                'error': str(e),
                'task': 'ci_optimization'
            }

    # Helper methods

    def _summarize_validation_results(self, results: List[ToolResult]) -> Dict[str, Any]:
        """Summarize validation tool results"""
        return {
            'total_tools': len(results),
            'successful': sum(1 for r in results if r.success),
            'failed': sum(1 for r in results if not r.success),
            'results': [
                {
                    'tool': r.tool_name,
                    'success': r.success,
                    'latency_ms': r.latency_ms,
                    'error': r.error
                }
                for r in results
            ]
        }

    def _extract_recommendations(self, ai_response: str) -> List[str]:
        """Extract key recommendations from AI response"""
        # Simple extraction - could be enhanced with structured parsing
        lines = ai_response.split('\n')
        recommendations = []

        for line in lines:
            if line.strip().startswith(('-', '•', '*')):
                recommendations.append(line.strip()[1:].strip())

        return recommendations[:10]  # Top 10

    def _format_dict(self, data: Dict[str, Any]) -> str:
        """Format dictionary for prompt"""
        import json
        return json.dumps(data, indent=2)

    def _format_memories(self, memories: List[Dict[str, Any]]) -> str:
        """Format memories for prompt"""
        if not memories:
            return "No relevant past experience found."

        formatted = []
        for i, mem in enumerate(memories, 1):
            content = mem.get('content', {})
            formatted.append(
                f"{i}. {content.get('task_type', 'Unknown')} "
                f"(importance: {mem.get('importance', 0):.1f})"
            )

        return '\n'.join(formatted)

    def _current_timestamp(self) -> str:
        """Get current UTC timestamp"""
        from src.core.time_utils import utc_iso
        return utc_iso()


# Registration function
def get_enhanced_martinez() -> EnhancedMartinez:
    """Get or create enhanced Martinez agent instance"""
    existing = get_crew_agent('martinez')
    if existing and isinstance(existing, EnhancedMartinez):
        return existing

    agent = EnhancedMartinez()
    register_crew_agent(agent)
    return agent
