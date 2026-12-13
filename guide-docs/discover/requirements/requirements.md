# Requirements — Module 3a: Expense Claims Tool

## Goal

Add a secure tool `get_my_expense_claims` to the MCP server that returns an employee's own expense claims and nothing else. This teaches how AI agents access private data: the system determines identity, never the model.

## Functional Requirements

**FR1: Identity from system only**  
The tool reads `asker_id` from `ctx.request_context.meta`, which the desk sets before calling MCP. The tool accepts zero input parameters, so the AI model has no way to specify whose claims to fetch.  
*Test:* `test_the_tool_takes_no_inputs()` verifies the input schema has no properties.

**FR2: Return only the asker's claims**  
The tool filters `data/expense_claims.csv` to rows where `employee_id` matches the asker, then returns them as a JSON list sorted by `expense_date` descending (newest first).  
*Test:* `test_an_employee_sees_only_their_own_claims()` verifies E017 sees only EXP-0033. `test_claims_come_newest_first()` verifies E012's two claims arrive in date order.

**FR3: Complete claim data**  
Each claim in the returned list includes all CSV fields: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount` (as integer rupees), `status`, `decided_by`, `submitted_on`. Dates use YYYY-MM-DD format.  
*Test:* `test_each_claim_has_the_described_fields()` checks the fields and date format.

**FR4: Handle edge cases**  
If the asker has no claims, return an empty list `[]`. If `asker_id` is not in `_meta`, raise an error "Missing asker_id in request context". If the asker is unknown (not in employees.csv), return an empty list.  
*Test:* `test_an_unknown_employee_gets_no_claims()` and `test_a_call_with_no_asker_is_refused()`.

## Guardrails

**G1: No cross-employee data leak**  
The tool must never return another employee's claims, regardless of how the AI model phrases the request. This is enforced by: (1) accepting no input parameters, and (2) filtering CSV rows by the asker_id from system metadata.  
*How enforced:* A Pydantic input model with no fields rejects any attempt to pass parameters. The filter `row["employee_id"] == asker_id` ensures only matching rows return.

**G2: No output contamination**  
The MCP protocol uses standard output for messages. Any print or unhandled log to stdout breaks the connection. The tool must log diagnostics to standard error only.  
*How enforced:* Use `logger.info()` which the server configures to stderr. Never call `print()`.

**G3: Clear error on missing identity**  
A call without `asker_id` in meta is a configuration error, not a "no results" case. The tool raises an error immediately.  
*How enforced:* Check `asker_id` at the start: `if not asker_id: raise ValueError("Missing asker_id in request context")`.

## How Requirements Are Tested

- **Unit tests:** `tests/test_module3a.py` covers the tool's presence, input schema, output format, sorting, filtering, and error cases.
- **Integration test:** `tools_check.py --as <employee_id>` calls the tool through MCP as the desk will, verifying the full path.
- **Linting:** `check.py` enforces code style and type correctness.
