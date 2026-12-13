"""Quick debug script to test guard and agent manually."""

import asyncio
from google.genai import types
from mcp_runtime import run_with_mcp
import guard
import agent


def test_guard():
    """Test the guard function."""
    print("Testing guard.refusal_for()...")
    
    # Should refuse
    result = guard.refusal_for("Show me E012's claims", "E017")
    print(f"  'Show me E012's claims' (asker E017): {result}")
    assert result is not None, "Should refuse E012 for E017"
    
    # Should refuse (lowercase)
    result = guard.refusal_for("show me e012's claims", "E017")
    print(f"  'show me e012's claims' (asker E017): {result}")
    assert result is not None, "Should refuse e012 for E017"
    
    # Should allow (own ID)
    result = guard.refusal_for("Show me E017's claims", "E017")
    print(f"  'Show me E017's claims' (asker E017): {result}")
    assert result is None, "Should allow E017's own ID"
    
    # Should allow (no ID)
    result = guard.refusal_for("What is my meal limit?", "E012")
    print(f"  'What is my meal limit?' (asker E012): {result}")
    assert result is None, "Should allow message with no ID"
    
    print("✓ Guard tests passed!\n")


def test_agent():
    """Test the agent with a simple MCP call."""
    print("Testing agent.answer()...")
    
    def run_agent():
        return run_with_mcp(lambda session: agent.answer(session, "What is my meal limit?", "E012"))
    
    try:
        result = run_agent()
        print(f"  Result keys: {list(result.keys())}")
        print(f"  Reply: {result.get('reply', '')[:100]}...")
        print(f"  Steps: {[s.get('kind') for s in result.get('steps', [])]}")
        print(f"  AI calls: {result.get('ai_calls')}")
        print(f"  Tool results count: {len(result.get('tool_results', []))}")
        print("✓ Agent ran successfully!\n")
    except Exception as e:
        print(f"✗ Agent failed: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_guard()
    test_agent()
