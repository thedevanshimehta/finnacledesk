# G.U.I.D.E. Audit Trail — Module 3a

## Start, 2026-12-13T10:42:48Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how AI agents use tools, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. Modules 1 and 2 already work: the desk answers Finance rule questions from the handbook and cites the rule ID.

In this module the desk gets its first tool for private data: an employee's own expense claims. A bank or a finance team cares about one thing above all here: an employee must never see someone else's claims, however the question is worded. That is why the tool must learn who is asking from the system, never from the AI model, which only writes the tool's arguments.

This is part 3a. Part 3b, later, builds the agent that decides when to call this tool. Until then the chat page can't use this tool, so check it with the commands in the success criteria, not in the chat page.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `finnacle_mcp_server/server.py`: an MCP server built with FastMCP. Its `search_handbook` tool is the pattern to follow: how a tool is declared, how its description is written, and how it reads who is asking.

- `mcp_runtime.py`: opens a fresh connection to the MCP server for each message and passes who is asking in the request's `_meta`. You don't need to change it.

- `tests/test_module3a.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

- `data/expense_claims.csv` and `data/employees.csv`: synthetic claims and staff.

</given>

<task>

Add one tool to `finnacle_mcp_server/server.py`: `get_my_expense_claims`. It returns the claims of the asker, newest first, as JSON.

</task>

<rules>

- Read the asker inside the tool with `getattr(ctx.request_context.meta, "asker_id", None)`. The meta is an object, not a dictionary. If there is no asker, raise an error that says so.

- Give the tool no inputs at all, so the model has no way to name an employee. Check that with a Pydantic model that accepts no fields.

- Write the tool's description for the AI model: what it returns, each field and its format (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input.

- Log to standard error only. The MCP server talks to the desk over standard output, so a single print breaks the connection.

- Use the library versions already pinned in `pyproject.toml`: `mcp` 1.30.0. If you think a version is wrong, check PyPI rather than your memory, because these versions are newer than most training data.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module3a.py` passes.

2. `uv run tools_check.py --as E017` lists EXP-0033 and no claim of any other employee.

3. `uv run tools_check.py --as E012` lists only E012's claims.

4. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the tool; suggest anything more at the end in one line instead of building it.

</how_we_work>
```

**Done:** Read existing code: MCP server pattern with `search_handbook` tool, the test suite, expense claims and employees data. Created guide-state.md and audit.md.

**Decision:** Starting Module 3a. The module adds a secure claims tool that reads who is asking from system metadata, not from model-provided arguments.

## Requirements, 2026-12-13T10:48:27Z
**Student said:** "I have answered the questions"
**Done:** Wrote requirements.md with goal, four functional requirements (identity from system, filter by asker, complete claim data, edge cases), three guardrails (no data leak, no stdout contamination, clear error on missing identity), and how each is tested.
**Decision:** Requirements document ready for approval.

## Requirements approval, 2026-12-13T10:51:38Z
**Student said:** "Approved"
**Done:** Requirements approved.
**Decision:** Moving to execution plan.

## Execution plan approval, 2026-12-13T10:55:31Z
**Student said:** "Approved"
**Done:** Execution plan approved.
**Decision:** Moving to code generation plan.

## Code generation plan approval, 2026-12-13T11:00:35Z
**Student said:** "Open CSV in UTF-8 format. Everything else is approved"
**Done:** Updated Step 9 to specify `encoding="utf-8"` when opening the CSV file. Code generation plan approved.
**Decision:** Moving to code and test run.

## Code and test run, 2026-12-13T11:06:22Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 3a: the claims tool\"."
**Done:** Wrote the `get_my_expense_claims` tool to `finnacle_mcp_server/server.py` with all 12 steps completed: empty input model, reads asker from meta with getattr(), raises error if missing, reads CSV with UTF-8 encoding, filters by employee_id, sorts newest first, converts amount to integer, returns JSON.
**Decision:** Moving to Finish stage for key check and commit.
