"""Quick test to verify call_gemini implementation"""
import os
from types import SimpleNamespace
from dotenv import load_dotenv
from google import genai
import gemini_client
from gemini_client import call_gemini, GeminiAPIError

load_dotenv()

# Test with fake client
class FakeClient:
    def __init__(self, api_key=None, **kwargs):
        self.models = self
    
    def generate_content(self, model=None, contents=None, config=None, **kwargs):
        usage = SimpleNamespace(prompt_token_count=12, candidates_token_count=5, total_token_count=17)
        return SimpleNamespace(text="Hello from Gemini.", usage_metadata=usage)

# Replace genai.Client with fake
original_client = genai.Client
genai.Client = FakeClient

try:
    # Test 1: Returns answer
    result = call_gemini("Test question", "Be brief")
    assert result["reply"] == "Hello from Gemini.", f"Expected 'Hello from Gemini.', got {result['reply']}"
    print("✓ Test 1 passed: Returns answer")
    
    # Test 2: Returns token counts
    assert result["usage_metadata"]["input_tokens"] == 12
    assert result["usage_metadata"]["output_tokens"] == 5
    assert result["usage_metadata"]["total_tokens"] == 17
    print("✓ Test 2 passed: Returns correct token counts")
    
    # Test 3: Returns duration
    assert isinstance(result["duration"], (int, float)) and result["duration"] >= 0
    print("✓ Test 3 passed: Returns duration")
    
    print("\nAll quick tests passed!")
    
finally:
    genai.Client = original_client
