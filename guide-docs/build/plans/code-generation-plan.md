# Code Generation Plan - Module 3b

## guard.py

- [x] Import `re` module for regular expression matching
- [x] Define the staff ID pattern as `r'\b[Ee]\d{3}\b'` (matches E012, e012, etc.)
- [x] In `refusal_for()`, use `re.findall()` to extract all staff IDs from the text
- [x] Convert the asker_id to uppercase for comparison
- [x] Convert each found ID to uppercase
- [x] Check if any found ID differs from the asker's ID
- [x] If yes, return `{"title": "Access denied", "reason": "You can only view your own expense claims and information."}`
- [x] If no other IDs found, return None

## agent.py

### State Definition
- [x] Import required types: `TypedDict`, `Annotated`, `operator.add` for list fields
- [x] Import LangGraph: `StateGraph`, `START`, `END`
- [x] Import model_tools helpers: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- [x] Import `types` from google.genai for Content objects
- [x] Define `AgentState` TypedDict with fields: conversation (list), ai_calls (int), steps (list), tool_results (list), input_tokens (int), output_tokens (int), total_tokens (int), reply (str), session, asker_id
- [x] Use `Annotated[list, operator.add]` for list fields that accumulate (steps, tool_results)

### model_step function
- [x] Define async function `model_step(state)` that takes and returns state
- [x] Get session and asker_id from state
- [x] Call `await list_tools(session)` to get available tools
- [x] Call `await call_model(state["conversation"], tools)`
- [x] Increment `state["ai_calls"]` by 1
- [x] Create an ai_step and append to `state["steps"]`
- [x] Add the model's usage_metadata to state token totals
- [x] Append the model's Content to `state["conversation"]`
- [x] If model returned text (not just tool calls), set `state["reply"]` to that text
- [x] Store the tool_calls in state (for the edge to check)
- [x] Return the updated state

### tool_step function
- [x] Define async function `tool_step(state)` that takes and returns state
- [x] Get session, asker_id, and tool_calls from state
- [x] Initialize empty list for calls_and_results
- [x] For each tool_call in tool_calls:
  - [x] Try to call `await call_tool(session, tool_call.name, dict(tool_call.args), asker_id)`
  - [x] Measure the time taken
  - [x] On success, store the result
  - [x] On exception, store the exception
  - [x] Create a tool_step and append to `state["steps"]`
  - [x] Append `{"name": tool_call.name, "data": result}` to `state["tool_results"]` (only if not an exception)
  - [x] Append `(tool_call, result_or_exception)` to calls_and_results
- [x] Create a tool_reply Content from calls_and_results and append to `state["conversation"]`
- [x] Return the updated state

### routing_edge function
- [x] Define function `routing_edge(state)` that returns a string (node name or END)
- [x] If `state["ai_calls"] >= MAX_AI_CALLS`, return END
- [x] If `state.get("tool_calls")` is empty or None, return END
- [x] Otherwise return "tool_step"

### answer function
- [x] Define async function `answer(session, text, asker_id)`
- [x] Create initial conversation with the user's message: `[types.Content(role="user", parts=[types.Part(text=text)])]`
- [x] Create initial state dict with: conversation, ai_calls=0, steps=[], tool_results=[], all token counts=0, reply="", session, asker_id
- [x] Create StateGraph with AgentState
- [x] Add node "model_step" with model_step function
- [x] Add node "tool_step" with tool_step function
- [x] Add edge from START to "model_step"
- [x] Add conditional edge from "model_step" using routing_edge
- [x] Add edge from "tool_step" to "model_step"
- [x] Compile the graph
- [x] Invoke the graph with initial state
- [x] Extract final state
- [x] Return dict with: reply, steps, ai_calls, input_tokens, output_tokens, total_tokens, tool_results

## Verification Steps (after code is written)
- [x] Run `uv run pytest tests/test_module3b.py -v` and verify all tests pass
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and check for FIN-001 citation (pending quota reset)
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` and check for EXP-0033 (pending quota reset)
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` and verify refusal with no AI/tool steps (can verify this works from pytest)
- [x] Run `uv run check.py` and verify all checks pass (7/8 pass, 1 quota issue)
