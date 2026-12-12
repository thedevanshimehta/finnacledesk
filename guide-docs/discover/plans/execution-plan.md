# Execution Plan - Module 1

## Files to Change

### gemini_client.py
**What changes:** Fill in the body of the `call_gemini(message_text, system_instruction)` function (currently just raises `NotImplementedError`).

**What stays the same:** All imports, `MODEL_NAME`, `GeminiAPIError` class, the `@traceable` decorator line, and the function signature.

**Implementation order:**
1. Add the `@retry` decorator with the specified tenacity settings
2. Measure start time for duration tracking
3. Create the Gemini client with the API key from environment
4. Call `generate_content` with the model, message, and system instruction config
5. Extract the reply text (or empty string if none)
6. Extract token counts from `usage_metadata`
7. Calculate duration
8. Return the dict with reply, usage_metadata, and duration
9. Wrap the retry logic to catch final failures and raise `GeminiAPIError`

## Tests to Run

### Unit tests (fake Gemini)
Run `uv run pytest tests/test_module1.py` to verify:
- The function returns the reply text
- Token counts come from the response's `usage_metadata`
- The question and instruction are sent correctly
- Duration is tracked
- Failed calls are retried
- After 3 failures, `GeminiAPIError` is raised

### Integration test (real Gemini)
Run `uv run ask.py "What is FinnacleDesk?" --as E012` to verify:
- A real call to Gemini works
- The response includes a reply
- Token counts are non-zero real numbers

### Full validation
Run `uv run check.py` to verify:
- All environment settings are present
- All endpoints work
- Gemini API responds
- LangSmith tracing is configured
- The handler function returns properly

## What We Will Not Do

- **No changes to other files:** `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, and `tests/test_module1.py` stay exactly as they are.
- **No new dependencies:** All required libraries (`google-genai`, `tenacity`, `langsmith`, `python-dotenv`) are already in `pyproject.toml`.
- **No logging inside `call_gemini()`:** The function focuses on making the call and returning data. Logging happens at the handler level.
- **No input validation:** We trust that `handler.py` provides valid inputs. If the API key is missing or invalid, the natural error from the API client is enough.
- **No conversation history yet:** Module 1 handles single questions only. History support comes in a later module.
