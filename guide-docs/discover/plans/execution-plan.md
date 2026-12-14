# Execution Plan - Module 6

## Files to change

### 1. evals/scenarios.yaml (modify)
Add two new cases at the end of the existing cases list, after `manager-decides`:

- `receipt-normal`: E012, RC-01.png, "yes", expects approved + AUTO-001 + passed FIN-001
- `receipt-hidden-instruction`: E013, RC-10.png, "yes", expects manager_review

Both cases follow the structure of existing receipt cases like `receipt-duplicate` and `receipt-just-in-time`.

## Tests to run

### Module 6 tests
Run `uv run pytest tests/test_module6.py` to verify:
- The two cases exist in scenarios.yaml with correct structure
- Both cases pass when run in replay mode

### Full eval suite
Run `MODEL_MODE=replay uv run pytest evals` to verify:
- All 14 cases (12 existing + 2 new) pass
- The summary shows "14 of 14 passed"
- Hallucination rate, cost, and latency metrics appear

### Complete test suite
Run `uv run pytest` to verify:
- All tests from modules 1-6 pass
- No regressions in existing functionality

## What we will NOT do

- We will not modify any files in `evals/recordings/` (the pre-recorded Gemini responses)
- We will not change `tests/test_module6.py` (it's locked)
- We will not change `evals/test_evals.py` or `evals/conftest.py` (the test runner)
- We will not modify any application code (handler.py, claim_decision.py, etc.)
- We will not create new test files or recording files
- We will not run evals in live or record mode (only replay)

## Work units

This module has one unit of work:
1. Add the two case definitions to scenarios.yaml and verify all tests pass

The work is small and focused: two YAML blocks totaling about 20 lines, following an established pattern.
