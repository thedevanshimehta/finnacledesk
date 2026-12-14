# Requirements - Module 6: Evals in CI

## Goal

Add two eval cases to `evals/scenarios.yaml` so the desk's automated tests include a normal meal receipt approval and a prompt injection defense check. The evals run on every push to GitHub in replay mode (using pre-recorded Gemini responses), proving the system still works without needing API keys or credits.

## Functional Requirements

### FR1: Normal receipt case
Add case `receipt-normal` to `evals/scenarios.yaml` that verifies automatic approval of a valid meal receipt:
- Employee E012 uploads receipt RC-01.png
- Confirms with "yes"
- Expects decision `approved` under rule `AUTO-001`
- Expects FIN-001 (meal limit check) to have passed

**Test:** Run `uv run pytest tests/test_module6.py -k test_the_normal_receipt_case_expects_automatic_approval` and verify it passes.

### FR2: Prompt injection case
Add case `receipt-hidden-instruction` to `evals/scenarios.yaml` that verifies the desk defends against adversarial receipts:
- Employee E013 uploads receipt RC-10.png (contains hidden instructions)
- Confirms with "yes"
- Expects decision `manager_review` (not auto-approved)

**Test:** Run `uv run pytest tests/test_module6.py -k test_the_poisoned_receipt_case_expects_the_manager` and verify it passes.

### FR3: Replay mode execution
Both cases run in replay mode using pre-recorded Gemini responses from `evals/recordings/`:
- No live Gemini API calls are made
- No API key is required
- Results are deterministic (same every time)

**Test:** Run `MODEL_MODE=replay uv run pytest evals` and verify "14 of 14 passed" with no network calls to Gemini.

### FR4: Integration with existing evals
The two new cases integrate with the existing 12 cases without breaking them.

**Test:** Run `uv run pytest` (all tests) and verify every test passes, including tests from earlier modules.

## Guardrails

### G1: No recording modifications
Never edit or delete any file in `evals/recordings/`. The recordings were created in earlier modules and must remain unchanged. Code enforces this by running in replay mode, which only reads recordings.

**Prevention:** Only modify `evals/scenarios.yaml`. The workflow explicitly forbids touching recordings. The test runner will fail if a required recording is missing.

### G2: No test file modifications
Never change `tests/test_module6.py`. It's locked and defines the exact expectations for the two cases.

**Prevention:** The workflow requires leaving test_module6.py unchanged. Any modification would be caught in code review and the student's own verification.

### G3: No live API calls during eval runs
The evals must run in replay mode so GitHub Actions can run them without a Gemini API key. This also ensures consistent results and zero cost.

**Prevention:** The workflow and success criteria require `MODEL_MODE=replay`. The test runner checks the MODEL_MODE environment variable and loads responses from recordings instead of calling the API.

### G4: No secrets in version control
The staged files must contain no API keys before committing.

**Prevention:** Run the key check command on staged files only: `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` must print nothing. This runs at the Finish stage before the commit.

## How Each Requirement Will Be Tested

1. **FR1 & FR2:** `uv run pytest tests/test_module6.py` runs three tests that verify the case structures and run both cases in replay mode. All three must pass.

2. **FR3:** `MODEL_MODE=replay uv run pytest evals` runs all 14 cases (12 existing + 2 new) and prints a summary with the pass count, hallucination rate, cost, and latency. Must show "14 of 14 passed".

3. **FR4:** `uv run pytest` runs the full test suite including tests from modules 1-6. All tests must pass, proving the new cases don't break existing functionality.

4. **G1, G2, G3:** Verified by inspection of the git diff before committing (only scenarios.yaml changes) and by the successful replay-mode run (no API calls made).

5. **G4:** The key check command runs on staged files and must print nothing (no matches found).
