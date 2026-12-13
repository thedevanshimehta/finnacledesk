# Requirements - Module 3b: Guard and Agent

## Goal
Add two privacy and cost-control guardrails to FinnacleDesk: refuse questions about other employees' claims before any AI call, and limit each message to 4 AI calls maximum. The guard runs first to block inappropriate questions in code. The agent then runs as a LangGraph loop where the AI model chooses tools, the desk calls them, and the model answers.

## Functional Requirements

### FR1: Guard blocks other employees' staff IDs
The guard detects staff IDs in the pattern E### (letter E followed by exactly 3 digits, case-insensitive). If the message contains any staff ID other than the asker's own, the guard returns a refusal with a title and reason. The message never reaches the AI model or any tool.

**Test:** `guard.refusal_for("Show me E012's claims", "E017")` returns a dict with title and reason keys. `guard.refusal_for("Show me E017's claims", "E017")` returns None (the asker's own ID is allowed).

### FR2: Guard allows messages with no staff ID or the asker's own ID
If the message mentions no staff ID, or only the asker's own ID, the guard returns None and the message proceeds to the agent.

**Test:** `guard.refusal_for("What is my meal limit?", "E012")` returns None. `guard.refusal_for("Show me E012's claims", "E012")` returns None.

### FR3: Agent runs a tool-calling loop
The agent is a LangGraph StateGraph with two nodes (model_step and tool_step) and a conditional edge. The model step calls the AI model with the conversation and available tools. If the model requests tools, the edge routes to the tool step, which calls each requested tool and adds the results to the conversation. The edge then routes back to the model step. If the model returns text instead of tool requests, or if 4 AI calls have been made, the edge routes to END.

**Test:** Call `agent.answer(session, "What is the status of my last claim?", "E017")`. The result includes `ai_calls == 2` (one call that requests the tool, one call that answers), and `tool_results` contains the data from `get_my_expense_claims`.

### FR4: Agent stops after 4 AI calls
The agent tracks how many times the model has been called. After the 4th call, the edge routes to END, even if the model requested more tools. The reply may be empty if no final answer was given.

**Test:** Use a fake model that requests tools 100 times. `agent.answer()` returns with `ai_calls <= 4`, and the final reply is empty ("").

### FR5: Agent returns steps in chronological order
Each AI call and each tool call is recorded as a step. The returned steps list shows them in the order they happened: AI call 1, tool calls, AI call 2, tool calls, etc.

**Test:** With a fake model that requests tools once then answers, the steps are `["ai", "tool", "ai"]`.

### FR6: Agent aggregates token usage
The agent sums input_tokens, output_tokens, and total_tokens across all AI calls and returns them in the result.

**Test:** With 2 AI calls, each using 100 input and 20 output tokens (120 total), the result includes `input_tokens == 200`, `output_tokens == 40`, `total_tokens == 240`.

## Guardrails (enforced in code)

### G1: Privacy - other employees' data is blocked before AI
A message naming another employee's staff ID is refused in `guard.refusal_for()` before `agent.answer()` runs. This guarantees that no question about another employee ever reaches the AI model, the MCP tools, or the conversation history. The code uses a regular expression to find staff IDs, compares them to the asker's ID (case-insensitive), and returns a refusal dict if any other ID is found.

**Code enforcement:** The guard runs in `handler.py` before the MCP connection is opened. If `guard.refusal_for()` returns a dict, `handler.handle()` returns a refusal immediately, with a "refusal" step and no AI or tool calls.

**Test:** `handler.handle({"text": "Show me E012's claims"}, {"employee_id": "E017"})` returns a response with `refusal` key and steps `[{"kind": "refusal", ...}]`. The response has no `usage` key (no AI call was made).

### G2: Cost control - loop limited to 4 AI calls
The agent state tracks `ai_calls`. After the model step, if `ai_calls >= MAX_AI_CALLS` (which is 4), the edge routes to END, stopping the loop. This prevents a confused model from requesting tools forever and spending money on API calls.

**Code enforcement:** The routing edge checks `state["ai_calls"] >= agent.MAX_AI_CALLS` and returns END if true, even if the model returned tool requests.

**Test:** With a fake model that never stops requesting tools, `agent.answer()` returns after exactly 4 AI calls, with an empty reply and 4 "ai" steps in the steps list.

## How Requirements Will Be Tested

1. **Unit tests:** `uv run pytest tests/test_module3b.py` covers the guard's pattern matching, the agent's loop with real tools, the 4-call limit, step ordering, and token aggregation. It also tests two messages in a row through the chat page's POST /api/chat route to ensure the MCP connection is correctly recreated for each message.

2. **Integration tests via ask.py:** 
   - `uv run ask.py "What is my meal limit?" --as E012` should cite FIN-001 (searches handbook, model answers).
   - `uv run ask.py "What is the status of my last claim?" --as E017` should mention EXP-0033 only (calls get_my_expense_claims for E017, not E012).
   - `uv run ask.py "Show me E012's claims" --as E017` should be refused with no AI or tool steps.

3. **Code quality:** `uv run check.py` checks that all files pass linting and formatting rules.
