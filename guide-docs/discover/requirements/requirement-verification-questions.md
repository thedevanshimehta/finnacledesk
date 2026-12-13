# Requirements Verification Questions - Module 3b

## Question 1: Staff ID pattern matching
When detecting another employee's staff ID in the guard, which pattern should we match?

**Options:**
- A. Only the exact format `E` followed by 3 digits (E012, E017) ✓ **[Recommended]**
- B. `E` followed by 2-4 digits (E12, E012, E0123)
- C. Any letter followed by 3 digits (E012, A012, B012)
- D. Other (please describe)

**Why recommended:** The task and tests show E012/e012 as examples, and the existing employee data likely uses this format consistently.

[Answer]: A

---

## Question 2: Case sensitivity for staff ID detection
Should the guard treat staff IDs as case-insensitive?

**Options:**
- A. Yes, refuse both E012 and e012 ✓ **[Recommended]**
- B. No, only refuse exact uppercase E012
- C. No, only refuse exact lowercase e012
- D. Other (please describe)

**Why recommended:** The task explicitly shows "E012 or e012" as examples to refuse, and people may type either way.

[Answer]: A

---

## Question 3: Multiple staff IDs in one message
If a message contains multiple staff IDs (e.g., "Compare E012's claims and E013's claims"), what should the guard do?

**Options:**
- A. Refuse if any of the IDs is not the asker's own ID ✓ **[Recommended]**
- B. Refuse only if all IDs are not the asker's own ID
- C. Allow it (only refuse if exactly one other ID is mentioned)
- D. Other (please describe)

**Why recommended:** The guardrail is about protecting other employees' data, so any mention of another employee's ID should trigger refusal.

[Answer]: A

---

## Question 4: Agent loop termination
When the agent reaches 4 AI calls without getting a final answer, what should it return?

**Options:**
- A. Return an empty reply ("") with the steps that happened ✓ **[Recommended]**
- B. Return a message like "I couldn't complete this request"
- C. Return the last partial response from the model
- D. Other (please describe)

**Why recommended:** The test shows `result["reply"]` can be empty when the limit is hit, and handler.py will show FINANCE_TEAM_REPLY if reply is empty.

[Answer]: A

---

## Question 5: Tool call errors
If a tool call fails (raises an exception), should the agent:

**Options:**
- A. Pass the error to the model in the tool result, let the model decide what to do next ✓ **[Recommended]**
- B. Stop immediately and return the error to the user
- C. Retry the tool call once
- D. Other (please describe)

**Why recommended:** `model_tools.py` has `tool_step()` that handles both success and exception cases, suggesting errors should be reported to the model.

[Answer]: A

---

## Question 6: LangGraph state structure
What fields should the state dictionary contain?

**Options:**
- A. conversation (list of Content), ai_calls (int), steps (list), tool_results (list), usage totals ✓ **[Recommended]**
- B. Only conversation and ai_calls
- C. Only the fields that tests explicitly check
- D. Other (please describe)

**Why recommended:** The return value must include reply, steps, ai_calls, token counts, and tool_results, so the state needs to track all of these.

[Answer]: A

---

## Assumptions

1. **The guard runs synchronously:** `guard.refusal_for()` is a regular function, not async, because handler.py calls it before the async MCP connection.

2. **The agent runs asynchronously:** `agent.answer()` is async because it receives a ClientSession and uses async helpers from model_tools.py.

3. **Staff ID format:** The existing `data/employees.csv` uses the E### format (E012, E017, etc.) as shown in the tests.

4. **LangGraph usage:** We use the basic `StateGraph` with nodes (steps) and conditional edges (routing), as pinned in pyproject.toml version 1.2.16.

5. **Token counting:** We sum input_tokens, output_tokens, and total_tokens across all AI calls to report total usage.

6. **Step ordering:** Steps are added to the list as they happen (AI call, tool call, AI call, tool call, ...), so the final list shows the work in chronological order.
