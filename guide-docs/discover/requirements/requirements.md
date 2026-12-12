# Requirements - Module 1: The Gemini Call

## Goal
Implement the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py` so FinnacleDesk can send questions to Google's Gemini AI and receive answers with accurate token counts for cost tracking.

## Functional Requirements

### FR1: Make the API call
`call_gemini()` must call Google Gemini using the provided client and configuration:
- Create a client with `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- Call `client.models.generate_content()` with:
  - `model=MODEL_NAME` (the constant already defined)
  - `contents=message_text` (the user's question)
  - `config=types.GenerateContentConfig(system_instruction=system_instruction)`

**Test:** The test `test_it_sends_the_question_and_the_instruction` verifies the call uses the correct model, includes the question text, and passes the system instruction in the config.

### FR2: Return the reply and real token counts
The function must return a dictionary with three keys:
- `reply`: the text from Gemini's response, or `""` if the response has no text
- `usage_metadata`: a dict with `input_tokens`, `output_tokens`, and `total_tokens`, read from the response's `usage_metadata.prompt_token_count`, `candidates_token_count`, and `total_token_count`
- `duration`: the total seconds the call took (as a float), including any retry time

**Test:** `test_it_returns_the_answer` checks the reply text. `test_it_returns_the_real_token_counts` verifies the token counts come from the response's usage_metadata and match exactly. `test_it_reports_how_long_the_call_took` checks that duration is a number >= 0.

### FR3: Retry on failure
If the API call fails (any exception), retry it up to 3 attempts total, with exponential backoff:
- Use tenacity's `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`
- This means: wait 1 second before the 2nd attempt, then 2 seconds before the 3rd attempt
- If all 3 attempts fail, raise `GeminiAPIError` with a short message like "Gemini API unavailable after 3 attempts"

**Test:** `test_a_failure_is_retried` verifies that one failure triggers a retry and the second attempt succeeds. `test_it_gives_up_after_three_attempts` confirms that after 3 failures, the function raises `GeminiAPIError` and stops trying.

## Guardrails

### GR1: Never expose the API key
The Gemini API key must stay in `.env` and never appear in logs, error messages, or any other file.

**How code enforces it:** The key is read only via `os.getenv("GEMINI_API_KEY")` and passed directly to the client constructor. It's never assigned to a variable that gets logged, printed, or written.

**Test:** After staging files for commit, run `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` (searches for Gemini and LangSmith key patterns). It must find nothing.

### GR2: Report real token counts, never estimated
Token counts must come from the API response's `usage_metadata`. Never calculate, estimate, or hardcode them.

**How code enforces it:** The return dict's `usage_metadata` values are read directly from `response.usage_metadata.prompt_token_count`, `candidates_token_count`, and `total_token_count`.

**Test:** `test_it_returns_the_real_token_counts` checks that the returned counts match the fake response's counts exactly, with an assertion message that says "Read the counts from the response's usage_metadata; never make them up."

### GR3: Preserve LangSmith tracing
The existing `@traceable` decorator above `call_gemini()` must remain unchanged so LangSmith can record each call with its tokens and cost.

**How code enforces it:** We don't touch the `@traceable` line. It wraps our function and reads the `usage_metadata` from the dict we return.

**Test:** After implementation, `uv run check.py` includes a check that calls the real Gemini API and verifies LangSmith tracing is configured (checks `LANGSMITH_TRACING=true` and `LANGSMITH_API_KEY` is set).
