# Execution Plan - Module 3b: Guard and Agent

## Files to Change

### 1. guard.py
**What:** Fill in `refusal_for(text, asker_id)` function.

**How:** Use a regular expression `r'\b[Ee]\d{3}\b'` to find all staff IDs in the text. Convert both the found IDs and the asker_id to uppercase for case-insensitive comparison. If any found ID differs from the asker's ID, return `{"title": "...", "reason": "..."}` with a plain-English explanation. Otherwise return None.

**Why this file:** The guard is already imported and called in handler.py before the agent runs, ensuring the check happens before any AI call.

### 2. agent.py
**What:** Fill in `answer(session, text, asker_id)` function with a LangGraph StateGraph.

**How:** 
- Define state with TypedDict containing: conversation (list), ai_calls (int), steps (list), tool_results (list), input_tokens, output_tokens, total_tokens, reply (str), session, asker_id.
- Create a StateGraph with two nodes: `model_step` and `tool_step`.
- `model_step`: Get available tools with `list_tools(session)`, call the model, increment ai_calls, add an ai_step, update tokens, store the model's reply Content in conversation.
- `tool_step`: For each tool_call from the model, call it with `call_tool()`, record the result, add a tool_step, append a tool_reply to conversation with all results.
- Add conditional edge from model_step: if ai_calls >= MAX_AI_CALLS or no tool_calls, go to END; else go to tool_step.
- Add edge from tool_step back to model_step.
- Compile and invoke the graph, return the final state with the required fields.

**Why this file:** The agent is already imported and called in handler.py with the MCP session, so we just need to implement the graph logic.

## Tests to Write

No new test files needed. The locked tests in `tests/test_module3b.py` will verify:
- Guard blocks other employees' IDs (case-insensitive)
- Guard allows own ID or no ID
- Agent calls tools and answers
- Agent stops at 4 AI calls
- Steps are in order
- Tokens are summed
- Two messages in a row through the chat route work

## What We Will NOT Do

**Conversation memory:** Not storing conversation history across messages. Each message starts fresh with just the user's text.

**Questions back to user:** Not implementing clarifying questions. The agent either answers from tools or says it can't help.

**YAML allow-list:** Not restricting which tools can be called. The agent uses all tools the MCP server provides.

**Tool call retries:** Not retrying failed tool calls. Errors are passed to the model in the tool result.

**Streaming responses:** Not implementing streaming. The agent returns the complete answer after all steps finish.

These features are in the full production build that the facilitator demonstrates, but they're outside this module's scope.

## Order of Work

1. **guard.py** - Implement the regex-based ID detection and refusal logic (synchronous function, ~15 lines).
2. **agent.py** - Implement the LangGraph StateGraph with model_step, tool_step, and routing edge (async function, ~80 lines).
3. **Run tests** - Execute `uv run pytest tests/test_module3b.py` to verify both components work together.
4. **Integration checks** - Run ask.py commands to verify handbook search, claims retrieval, and refusal behavior.
5. **Code quality** - Run `uv run check.py` to ensure formatting and linting pass.
