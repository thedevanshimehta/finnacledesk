# Execution Plan — Module 3a

## Files to Add or Change

**File:** `finnacle_mcp_server/server.py`  
**Change:** Add the `get_my_expense_claims` tool after the existing `search_handbook` tool.  
**What it does:**
1. Define an empty Pydantic input model `GetMyExpenseClaimsInput` with no fields, to enforce zero parameters
2. Read the asker's ID from `ctx.request_context.meta` using `getattr()`
3. Raise `ValueError` if no asker_id is present
4. Read `data/expense_claims.csv` using Python's `csv.DictReader`
5. Filter rows where `employee_id == asker_id`
6. Sort by `expense_date` descending
7. Convert `amount` from string to integer
8. Return as JSON list

**Why only this file:** The given files (`mcp_runtime.py`, test file, data files) already work and are locked. The MCP server is where tools live.

## Tests to Write

No new test files. The locked test `tests/test_module3a.py` already covers all cases:
- Tool exists
- Tool takes no inputs
- Returns only asker's claims
- Claims are sorted newest first
- Each claim has the required fields
- Call without asker is refused
- Unknown employee gets empty list

## What This Plan Will NOT Do

- Change how `mcp_runtime.py` passes `asker_id` in meta (already works)
- Validate employee existence in `employees.csv` (not required; unknown employees get an empty list)
- Add caching (each call reads the CSV fresh, acceptable for learning modules)
- Add a database or any storage beyond the CSV file
- Build the agent that decides when to use this tool (that's Module 3b)
