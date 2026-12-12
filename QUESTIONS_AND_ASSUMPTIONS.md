# Module 1: Gemini Client Implementation - Questions and Assumptions

## Questions for Review

1. **Token Count Mapping**: The docstring specifies returning `input_tokens`, `output_tokens`, and `total_tokens`, but the response's usage_metadata has `prompt_token_count`, `candidates_token_count`, and `total_token_count`. Should I map these as:
   - `prompt_token_count` → `input_tokens`
   - `candidates_token_count` → `output_tokens`
   - `total_token_count` → `total_tokens`

2. **Retry Behavior**: Should the duration returned include the time spent on all retry attempts, or just the final successful call?

3. **Error Message Detail**: When raising `GeminiAPIError` after 3 failed attempts, what level of detail should the message include? Should it mention the number of retries, or just be a simple "Gemini API unavailable" message?

4. **Empty Response Handling**: If Gemini returns a response object but `response.text` is empty or None, should I return an empty string `""` as documented, or raise an error?

## Assumptions

Based on the provided code and tests, I am making these assumptions:

1. **API Key Source**: The Gemini API key is read from the environment variable `GEMINI_API_KEY` via `os.getenv()`, and I should never log, print, or write it to files.

2. **Client Creation**: I will create a new `genai.Client` instance each time `call_gemini()` is called, rather than caching a global client.

3. **Retry Scope**: The `@retry` decorator from tenacity will wrap the Gemini API call itself, not the entire function. This way, duration tracking includes all retry attempts.

4. **Duration Measurement**: I'll use `time.time()` to measure the wall-clock duration from the start of the function (including all retries) to when the response is received.

5. **Error Types**: Any exception raised during the Gemini API call (network errors, 503 service unavailable, rate limits, etc.) should trigger a retry. After 3 attempts, I'll raise `GeminiAPIError` with a brief, user-friendly message.

6. **Response Structure**: Based on `test_it_returns_the_real_token_counts`, the response object from `generate_content()` has a `usage_metadata` attribute with `.prompt_token_count`, `.candidates_token_count`, and `.total_token_count` fields that I need to read and map to the return dictionary.

7. **Config Structure**: The system instruction must be passed as `types.GenerateContentConfig(system_instruction=system_instruction)` to the `config` parameter, as verified by `test_it_sends_the_question_and_the_instruction`.

8. **Model Name**: I will use the `MODEL_NAME` constant already defined at the module level (`"gemini-3.5-flash-lite"`).

9. **Empty Response Text**: If `response.text` is None or missing, I'll return `""` as specified in the docstring.

10. **Tenacity Configuration**: The retry configuration `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)` means:
    - Maximum 3 attempts total (not 3 retries after the first attempt)
    - Exponential backoff: 1 second before 2nd attempt, 2 seconds before 3rd attempt
    - Wait times are clamped between 1 and 4 seconds

## Implementation Plan

1. Import `time` to measure duration (already imported in the file).
2. Record the start time at the beginning of the function.
3. Create an inner function that makes the actual Gemini API call, decorated with `@retry`.
4. Inside the inner function:
   - Create the `genai.Client` with the API key
   - Call `client.models.generate_content()` with the specified parameters
   - Return the response object
5. Call the inner function and handle the response.
6. Extract the reply text (or empty string if missing).
7. Read token counts from `usage_metadata` and map them correctly.
8. Calculate the duration.
9. Return the dictionary with `reply`, `usage_metadata`, and `duration`.
10. If the inner function exhausts all retries, catch any exception and raise `GeminiAPIError`.
