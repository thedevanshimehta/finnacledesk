# Code Generation Plan - Module 1

## Implementation Steps

### Step 1: Add retry decorator and wrapper function
- [x] Add `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` decorator to a helper function that makes the actual API call
- [x] This helper will be called from within `call_gemini()` to handle the retry logic

**Why:** Tenacity's `@retry` needs to wrap the part that might fail. We'll create a helper function for the actual API call and let tenacity retry it.

### Step 2: Implement duration tracking
- [x] Record start time using `time.time()` at the beginning of `call_gemini()`
- [x] Calculate duration at the end as `time.time() - start_time`

**Why:** The duration must include all retry attempts, so we track time around the entire operation.

### Step 3: Create Gemini client and make the API call
- [x] Inside the helper function, create client with `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Call `client.models.generate_content()` with:
  - `model=MODEL_NAME`
  - `contents=message_text`
  - `config=types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Store the response

**Why:** This is the core API call as specified in the requirements.

### Step 4: Extract reply text
- [x] Get the reply text from `response.text`
- [x] If `text` is missing or empty, use `""` as a fallback
- [x] Use `getattr(response, "text", "")` to safely handle missing attribute

**Why:** The docstring says reply should be `""` if there is none, and we confirmed this in Question 1.

### Step 5: Extract token counts
- [x] Read `response.usage_metadata.prompt_token_count` as `input_tokens`
- [x] Read `response.usage_metadata.candidates_token_count` as `output_tokens`
- [x] Read `response.usage_metadata.total_token_count` as `total_tokens`
- [x] Build the `usage_metadata` dict with these three values

**Why:** These are the real token counts from Gemini that LangSmith uses for cost tracking.

### Step 6: Return the result dictionary
- [x] Build and return a dict with keys: `reply`, `usage_metadata`, `duration`
- [x] Ensure `usage_metadata` is a dict with keys: `input_tokens`, `output_tokens`, `total_tokens`

**Why:** This matches the structure `handler.py` expects.

### Step 7: Handle retry exhaustion
- [x] Wrap the retry helper call in a try-except block
- [x] Catch the final exception when all retries are exhausted
- [x] Raise `GeminiAPIError` with message "Gemini API unavailable after 3 attempts"

**Why:** After 3 failed attempts, tenacity will raise the last exception. We need to catch it and convert it to `GeminiAPIError` for the handler.

### Step 8: Verify implementation
- [x] Remove the `raise NotImplementedError` line
- [x] Ensure the `@traceable` decorator line above the function is untouched
- [x] Check that no API key appears in the code (only `os.getenv("GEMINI_API_KEY")`)

**Why:** Clean up the placeholder, preserve tracing, and enforce the security guardrail.

## Code Structure

The final structure will be:

```python
@traceable(...)  # existing, unchanged
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """..."""  # existing docstring
    start_time = time.time()
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
    def make_api_call():
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=message_text,
            config=types.GenerateContentConfig(system_instruction=system_instruction)
        )
        return response
    
    try:
        response = make_api_call()
        reply = getattr(response, "text", "")
        usage_metadata = {
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
            "total_tokens": response.usage_metadata.total_token_count
        }
        duration = time.time() - start_time
        return {
            "reply": reply,
            "usage_metadata": usage_metadata,
            "duration": duration
        }
    except Exception:
        raise GeminiAPIError("Gemini API unavailable after 3 attempts")
```

## Testing After Each Step

After completing all steps:
1. Run `uv run pytest tests/test_module1.py` - all tests should pass
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - should get a real reply
3. Run `uv run check.py` - all checks should pass
