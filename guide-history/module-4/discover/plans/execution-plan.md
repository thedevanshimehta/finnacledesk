# Module 4: Execution Plan

## Files to Change

### 1. `claim_rules.py`
Fill in the `decide_claim()` function body. Currently it raises `NotImplementedError`. The docstring and function signature stay unchanged.

**What will be added:**
- Parse the expense_date string to a `datetime.date` object
- Build a normalized duplicate-detection set from earlier_claims (one-time construction)
- Check FIN-001: compare amount against the meal_limit for the employee's grade
- Check FIN-003: compare the expense age against max_age_days
- Check FIN-008: check if (normalized_vendor, expense_date) is in the duplicate set
- Build the checks list with three entries in order: FIN-001, FIN-003, FIN-008
- Determine the decision and decided_by based on which rules passed
- Return the result dictionary

## Tests to Write

No new test files needed. The locked tests in `tests/test_module4.py` already cover all requirements:
- Claims that pass all three rules (approved)
- Claims at exactly the limit (approved)
- Claims one rupee over the limit (manager_review)
- Different meal limits for different grades
- Grades with no known limit (manager_review)
- Expenses at exactly 30 days (pass) and 31 days (refused)
- Duplicate detection with normalized vendor names
- Same vendor on different dates (not a duplicate)
- Priority when both duplicate and deadline fail (FIN-008 wins)
- Structure of the checks list

## Tests to Run

1. `uv run pytest tests/test_module4.py` - verify all 11 locked tests pass
2. `uv run pytest` - verify all earlier module tests still pass
3. `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` - integration test through the full flow
4. `uv run check.py` - code quality checks

## What Will Not Be Done

- No changes to `claim_decision.py`, `tests/test_module4.py`, or any other given file
- No new abstractions or helper functions beyond what's needed in decide_claim
- No additional validation of inputs (the caller handles that)
- No logging or error messages (pure function returns only the result)
- No configuration files or data files to change

This is one unit of work: implement the decision logic in one function.
