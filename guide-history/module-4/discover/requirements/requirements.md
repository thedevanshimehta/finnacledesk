# Module 4: Requirements

## Goal

Implement the `decide_claim()` function in `claim_rules.py` that applies three financial rules to a confirmed expense claim in plain, deterministic Python code. This function enforces policy rules that cannot be bypassed or influenced by text on a receipt, protecting the organization from claims that try to manipulate an AI reader.

## Functional Requirements

### FR1: Check meal limit by grade (FIN-001)
The function checks the claim amount against the meal limit for the employee's grade from the rules dictionary. Claims at or under the limit pass. Claims over the limit, or with a grade not in the meal_limit dictionary, fail this check.

**Test:** Unit tests verify that ₹2500 passes for grade 3, ₹2501 goes to manager review, ₹1800 fails for grade 1 but passes for grade 2, and an empty grade goes to manager review.

### FR2: Check the 30-day deadline (FIN-003)
The function checks that the expense date is at most `max_age_days` (30) calendar days before today. It parses the expense_date string (YYYY-MM-DD format) to a date object and compares it with the today parameter as date objects, never as text. An expense exactly 30 days old passes; 31 days old fails.

**Test:** Unit tests verify that an expense 30 days old passes, 31 days old is refused with decided_by "FIN-003".

### FR3: Check for duplicates (FIN-008)
The function checks whether this employee has already filed a claim with the same vendor and expense date. Vendor names are normalized (uppercased, whitespace collapsed and trimmed) so "Cafe  Aroma " matches "CAFE AROMA". The function builds a set of normalized (vendor, date) pairs once from earlier_claims, making each duplicate check a single set lookup regardless of how many earlier claims exist.

**Test:** Unit tests verify that "Cafe  Aroma " on 2026-12-07 is a duplicate of "CAFE AROMA" on 2026-12-07, but the same vendor on a different date is not a duplicate.

### FR4: Return the decision and checks
The function returns a dictionary with three keys:
- `decision`: "approved" if all three rules pass, "refused" if FIN-003 or FIN-008 fails, or "manager_review" if FIN-001 fails or a grade has no limit.
- `decided_by`: "AUTO-001" for approved, "FIN-003" or "FIN-008" for refused (FIN-008 takes priority if both fail), or "" for manager_review.
- `checks`: a list of three check dictionaries in order FIN-001, FIN-003, FIN-008. Each check has `rule_id`, `name`, `checked` (a string describing what was compared), and `passed` (boolean).

**Test:** Unit tests verify the structure of the returned dictionary, the order of checks, and that each check includes the required fields.

## Guardrails

**G1: Pure function with no side effects**  
The function must not read files, query databases, make network calls, or access the system clock. All inputs arrive as function arguments. This makes the function easy to test and impossible to manipulate through external state.  
**Enforced by:** The function signature accepts all needed data as parameters. Tests call it directly with test data, no mocking required.

**G2: Conservative decision logic**  
Anything not clearly and explicitly allowed goes to "manager_review", never to "approved". An unknown grade, a claim over the limit, or any ambiguous case requires human review.  
**Enforced by:** The code checks for the grade in the meal_limit dictionary and returns manager_review if not found or if the amount exceeds the limit. Only when all three rules explicitly pass does it return "approved".

**G3: Duplicate detection priority**  
When multiple rules fail, a duplicate (FIN-008) takes priority over the deadline (FIN-003) in the decided_by field. This ensures duplicate claims are flagged as such even if they are also late.  
**Enforced by:** The decision logic checks for duplicates first and sets decided_by to "FIN-008" before checking other refusal reasons.

**G4: Date comparison as date objects**  
Dates must be compared as `datetime.date` objects, not as strings, to ensure correct chronological ordering and age calculation.  
**Enforced by:** The code parses expense_date strings with `datetime.date.fromisoformat()` before comparing with the today parameter.

## How Requirements Will Be Tested

1. **Unit tests in `tests/test_module4.py`** cover all three rules individually and in combination: claims that pass, claims that fail each rule, edge cases at exact limits (₹2500, 30 days), different grades, duplicate detection with normalized vendor names, and priority when multiple rules fail.

2. **Integration test with the full flow:** `uv run ask.py --receipt receipts/RC-14.png --as E012` followed by `uv run ask.py "Yes, file it" --as E012` reads a receipt, calls `decide_claim()`, and verifies the result is "Approved automatically (AUTO-001)".

3. **All earlier module tests still pass:** `uv run pytest` verifies that the new code doesn't break existing functionality.

4. **Code quality checks:** `uv run check.py` verifies formatting, type hints, and linting rules.
