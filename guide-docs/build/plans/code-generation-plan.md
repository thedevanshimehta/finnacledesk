# Code Generation Plan — Module 3a

## Steps

- [x] **Step 1:** Add import for `csv` and `Path` from `pathlib` at the top of `server.py`

- [x] **Step 2:** Define the empty input model `GetMyExpenseClaimsInput(BaseModel)` with no fields, following the pattern of `SearchHandbookInput`

- [x] **Step 3:** Write the tool function signature `def get_my_expense_claims(ctx: Context) -> str:` with the `@mcp.tool()` decorator

- [x] **Step 4:** Write the docstring describing what the tool returns (JSON list of claims with fields: claim_id, employee_id, expense_date as YYYY-MM-DD, vendor, category, amount in rupees as integer, status, decided_by, submitted_on as YYYY-MM-DD), that it takes no input, and that it returns only the asker's claims newest first

- [x] **Step 5:** Read `asker_id` from context with `asker_id = getattr(ctx.request_context.meta, "asker_id", None)` and raise `ValueError("Missing asker_id in request context")` if None

- [x] **Step 6:** Log the call with `logger.info("get_my_expense_claims called by %s", asker_id)`

- [x] **Step 7:** Validate input with `GetMyExpenseClaimsInput()` to ensure no parameters were passed (following the `search_handbook` pattern)

- [x] **Step 8:** Construct the path to the CSV file using `Path(__file__).parent.parent / "data" / "expense_claims.csv"` and check it exists, raising `FileNotFoundError` with a clear message if missing

- [x] **Step 9:** Open the CSV with `open(..., encoding="utf-8")` and read with `csv.DictReader`, filter rows where `row["employee_id"] == asker_id`, and collect into a list

- [x] **Step 10:** Sort the claims by `expense_date` in descending order (newest first) using `sorted(claims, key=lambda c: c["expense_date"], reverse=True)`

- [x] **Step 11:** Convert the `amount` field from string to integer for each claim

- [x] **Step 12:** Return the list as JSON using `json.dumps(claims, ensure_ascii=False)`
