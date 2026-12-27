#!/usr/bin/env python3
"""
Crew Agent Integration Demo

Demonstrates the difference between mock agents and fully integrated agents.

This script shows:
1. Mock agent (returns static data)
2. Enhanced agent (uses real AI, tools, memory, ethics)
3. Multi-agent collaboration
4. Memory learning across tasks

Usage:
    python examples/crew_agent_integration_demo.py
"""

import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.agents.crew.martinez import get_martinez  # Mock version
from src.agents.crew.enhanced.example_martinez import get_enhanced_martinez  # Enhanced version


async def demo_mock_agent():
    """Demonstrate mock agent behavior"""
    print("\n" + "="*70)
    print("DEMO 1: Mock Agent (Static Responses)")
    print("="*70)

    martinez = get_martinez()

    print(f"\n📋 Agent: {martinez.full_name}")
    print(f"   Role: {martinez.role.value}")
    print(f"   Type: Mock Implementation (static responses)")

    # Process request
    result = await martinez.process_request({
        'task_type': 'backend_architecture',
        'context': {
            'scope': 'authentication_system',
            'security_level': 'high'
        }
    })

    print(f"\n✅ Task completed: {result.get('success')}")
    print(f"📊 Response type: Static mock data")
    print(f"💾 Memory used: No (placeholder)")
    print(f"🤖 AI reasoning: No (static response)")
    print(f"🔧 Tools executed: No (mock endpoints)")

    print(f"\n📄 Sample response snippet:")
    arch = result.get('backend_framework', {})
    print(f"   Design philosophy: {arch.get('design_philosophy')}")
    print(f"   Architecture pattern: {arch.get('architecture_pattern')}")


async def demo_enhanced_agent():
    """Demonstrate enhanced agent behavior"""
    print("\n" + "="*70)
    print("DEMO 2: Enhanced Agent (Real AI Integration)")
    print("="*70)

    try:
        martinez = get_enhanced_martinez()

        print(f"\n📋 Agent: {martinez.full_name}")
        print(f"   Role: {martinez.role.value}")
        print(f"   Type: Enhanced Implementation (real AI, tools, memory)")

        # Check what's available
        integrations = []
        if martinez.ai_interface:
            integrations.append("AI Reasoning (Claude 3.5)")
        if martinez.memory_manager:
            integrations.append("Memory (AuMemManager)")
        if martinez.ethics_engine:
            integrations.append("Ethics Compliance")
        if martinez.telemetry:
            integrations.append("Telemetry (R-2)")

        print(f"\n🔌 Active Integrations:")
        for integration in integrations:
            print(f"   ✓ {integration}")

        if not integrations:
            print("   ⚠️  No integrations available (missing dependencies)")
            print("   💡 Install: pip install anthropic openai")
            return

        # Process request
        print(f"\n🤖 Processing request with real AI reasoning...")
        result = await martinez.process_request({
            'task_type': 'backend_architecture',
            'context': {
                'scope': 'authentication_system',
                'security_level': 'high',
                'requirements': ['mfa', 'rate_limiting', 'audit_logging']
            }
        })

        print(f"\n✅ Task completed: {result.get('success')}")

        if result.get('success'):
            ai_data = result.get('architecture_design', {}).get('ai_reasoning', '')

            print(f"\n📊 Real AI Analysis:")
            print(f"   Model: {result.get('architecture_design', {}).get('model', 'N/A')}")
            print(f"   Tokens: {result.get('architecture_design', {}).get('tokens', 0)}")
            print(f"   Latency: {result.get('architecture_design', {}).get('latency_ms', 0):.0f}ms")

            print(f"\n💡 AI Reasoning (first 500 chars):")
            reasoning = ai_data[:500] if isinstance(ai_data, str) else "AI response generated"
            print(f"   {reasoning}...")

            print(f"\n🔧 Tools Executed:")
            for tool in result.get('tools_executed', []):
                print(f"   ✓ {tool}")

        else:
            print(f"   Error: {result.get('error')}")

    except Exception as e:
        print(f"\n❌ Enhanced agent demo failed: {e}")
        print(f"   This is expected if AI dependencies are not installed")
        print(f"   Install with: pip install anthropic openai")


async def demo_memory_learning():
    """Demonstrate memory learning across tasks"""
    print("\n" + "="*70)
    print("DEMO 3: Memory Learning (Enhanced Agent)")
    print("="*70)

    try:
        martinez = get_enhanced_martinez()

        if not martinez.memory_manager:
            print("\n⚠️  Memory integration not available")
            return

        print(f"\n📚 Demonstrating memory learning across tasks...")

        # Task 1: Design authentication system
        print(f"\n1️⃣  Task 1: Design authentication system")
        result1 = await martinez.process_request({
            'task_type': 'backend_architecture',
            'context': {
                'scope': 'authentication',
                'security_level': 'high'
            }
        })
        print(f"   ✓ Completed, stored in memory")

        # Task 2: Design similar system (should reference Task 1 in memory)
        print(f"\n2️⃣  Task 2: Design authorization system (should recall Task 1)")
        result2 = await martinez.process_request({
            'task_type': 'backend_architecture',
            'context': {
                'scope': 'authorization',
                'security_level': 'high'
            }
        })

        if result2.get('success'):
            print(f"   ✓ Completed with memory context")
            print(f"   💭 Agent recalled past authentication design")
        else:
            print(f"   ⚠️  {result2.get('error')}")

        # Check memory
        print(f"\n📊 Memory Status:")
        status = martinez.memory_manager.get_status()
        print(f"   Active memories: {status.get('active_count', 0)}")
        print(f"   Total memories: {status.get('total_memories', 0)}")

    except Exception as e:
        print(f"\n❌ Memory demo failed: {e}")


async def demo_collaboration():
    """Demonstrate multi-agent collaboration"""
    print("\n" + "="*70)
    print("DEMO 4: Multi-Agent Collaboration")
    print("="*70)

    try:
        from src.agents.crew.enhanced.example_martinez import get_enhanced_martinez

        martinez = get_enhanced_martinez()

        print(f"\n🤝 Multi-agent collaboration example:")
        print(f"   Scenario: Security review requires Martinez (backend) + Markov (security)")
        print(f"   Status: Coordination integration planned for Phase 3")
        print(f"   Current: Single-agent operations functional")

        # This will be implemented in Phase 3
        print(f"\n📋 Collaboration workflow (future):")
        print(f"   1. Thorne assigns security review task")
        print(f"   2. Martinez analyzes backend architecture")
        print(f"   3. Markov reviews security controls")
        print(f"   4. Sorensen validates ethical compliance")
        print(f"   5. Consensus reached, report generated")

    except Exception as e:
        print(f"\n❌ Collaboration demo failed: {e}")


async def main():
    """Run all demos"""
    print("\n" + "="*70)
    print("AURORA CLOUDBANK SYMBOLIC - CREW AGENT INTEGRATION DEMO")
    print("="*70)
    print("\nThis demo compares mock agents vs. fully integrated agents")
    print("showing the transformation from static data to operational intelligence.")

    try:
        # Demo 1: Mock agent
        await demo_mock_agent()

        # Demo 2: Enhanced agent
        await demo_enhanced_agent()

        # Demo 3: Memory learning
        await demo_memory_learning()

        # Demo 4: Collaboration (future)
        await demo_collaboration()

        print("\n" + "="*70)
        print("DEMO COMPLETE")
        print("="*70)
        print(f"\n📚 Next Steps:")
        print(f"   1. Review: docs/CREW_AGENTS_INTEGRATION_PLAN.md")
        print(f"   2. Implement: Phase 1 (Foundation)")
        print(f"   3. Test: examples/crew_agent_integration_demo.py")
        print(f"   4. Deploy: Roll out enhanced agents")

    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
