# Requirement Verification Questions - Module 1

## Question 1: Empty response handling
When Gemini returns a response but the `text` field is empty or missing, what should `call_gemini()` return?

**A.** Return an empty string `""` for the reply field (recommended)  
**B.** Raise a `GeminiAPIError` because we didn't get usable content  
**C.** Retry the call, treating it like a failure  
**D.** Other (please describe)

**Why A is recommended:** The docstring says `reply: the answer's text ("" if there is none)`, so returning an empty string matches the documented behavior. The handler can decide how to present this to the user.

[Answer]: A

---

## Question 2: Duration measurement with retries
When a call fails and retries, should the `duration` field include the time spent on failed attempts?

**A.** Yes, include all attempts from start to final success or failure (recommended)  
**B.** Only measure the final successful attempt  
**C.** Only measure the first attempt  
**D.** Other (please describe)

**Why A is recommended:** The duration tells us the total time the user waited, which includes retries. This is the most useful metric for understanding actual response time.

[Answer]: A

---

## Question 3: Error message content
When all 3 retry attempts fail, what should the `GeminiAPIError` message contain?

**A.** A short generic message like "Gemini API unavailable after 3 attempts" (recommended)  
**B.** The specific error from the last failed attempt  
**C.** A list of all errors from all attempts  
**D.** Other (please describe)

**Why A is recommended:** The task says "raise `GeminiAPIError` with a short message", and `handler.py` already converts this to a user-friendly message. A simple, consistent message is enough.

[Answer]:A

---

## Question 4: Which exceptions should trigger retries?
Should we retry on all exceptions, or only specific ones?

**A.** Retry on all exceptions from the generate_content call (recommended)  
**B.** Only retry on specific HTTP errors (503, 429, 500)  
**C.** Only retry on network-related exceptions  
**D.** Other (please describe)

**Why A is recommended:** The tests show a generic `RuntimeError` being retried. The task says "retry when Gemini is busy" but doesn't specify exact error types. Retrying all exceptions is simpler and handles transient issues broadly.

[Answer]: A
---

## Question 5: Tenacity retry configuration
The task specifies `wait_exponential(multiplier=1, min=1, max=4)`. Should we use any other tenacity settings?

**A.** Use only `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)` (recommended)  
**B.** Add `reraise=True` to control exception behavior  
**C.** Add logging with `before_sleep` or `after` callbacks  
**D.** Other (please describe)

**Why A is recommended:** The task specifies exactly these settings. Adding more would go beyond the module's scope. The default `reraise=True` behavior already works for raising the final exception.

[Answer]: A

---

## Assumptions

Based on the code I've read, I'm making these assumptions:

1. **API key validation:** I assume the API key in `.env` is valid. The code will fail naturally if it's missing or wrong; we don't need to validate it ourselves.

2. **Response structure:** I assume Gemini's response object has a `text` attribute (for the reply) and a `usage_metadata` attribute with `prompt_token_count`, `candidates_token_count`, and `total_token_count` fields, as shown in the task rules.

3. **Timing measurement:** I'll use Python's `time.time()` to measure duration in seconds, as a simple float value.

4. **Return dict structure:** The return dictionary exactly matches what `handler.py` expects: `{"reply": str, "usage_metadata": {"input_tokens": int, "output_tokens": int, "total_tokens": int}, "duration": float}`.

5. **No logging in call_gemini():** The function should focus on making the call and returning data. Logging happens at the handler level where appropriate.

Please review these assumptions and answer the questions above by filling in `[Answer]:` for each question.
