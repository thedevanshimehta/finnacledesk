# Module 4: Code Generation Plan

## Steps to implement decide_claim() in claim_rules.py

- [x] **Step 1:** Parse the expense_date string to a datetime.date object using `date.fromisoformat(claim["expense_date"])`. This converts "YYYY-MM-DD" to a date we can compare with the today parameter.

- [x] **Step 2:** Build the duplicate-detection set by normalizing each earlier claim's vendor (uppercase, collapse multiple spaces to single, strip whitespace) and pairing it with the expense_date. Store as a set of tuples: `{(normalized_vendor, expense_date), ...}`. This is built once before the checks, making each lookup O(1).

- [x] **Step 3:** Normalize the current claim's vendor the same way for the duplicate check.

- [x] **Step 4:** Check FIN-001 (meal limit). Get the limit from `rules["meal_limit"].get(claim["grade"])`. If the grade is not in the dictionary, the check fails (limit is None). If the limit exists, the check passes when `claim["amount"] <= limit`. Build the check dictionary with rule_id "FIN-001", name "Meal expense limit", a checked string showing the amount and limit or grade, and the passed boolean.

- [x] **Step 5:** Check FIN-003 (deadline). Calculate the age in days: `(today - expense_date).days`. The check passes when age is at most `rules["max_age_days"]` (30 days passes, 31 fails). Build the check dictionary with rule_id "FIN-003", name "Claim filed within deadline", a checked string showing the age and max_age_days, and the passed boolean.

- [x] **Step 6:** Check FIN-008 (duplicate). The check passes when `(normalized_vendor, expense_date)` is NOT in the duplicate set. Build the check dictionary with rule_id "FIN-008", name "No duplicate claim", a checked string showing the vendor and date, and the passed boolean.

- [x] **Step 7:** Build the checks list in order: `[fin001_check, fin003_check, fin008_check]`.

- [x] **Step 8:** Determine the decision and decided_by. If FIN-008 failed (duplicate), return decision "refused" with decided_by "FIN-008". Else if FIN-003 failed (deadline), return decision "refused" with decided_by "FIN-003". Else if FIN-001 failed (over limit or no limit), return decision "manager_review" with decided_by "". Else all three passed, return decision "approved" with decided_by "AUTO-001".

- [x] **Step 9:** Return the result dictionary: `{"decision": decision, "decided_by": decided_by, "checks": checks}`.

- [ ] **Step 10:** Run `uv run pytest tests/test_module4.py` and verify all 11 tests pass.

- [ ] **Step 11:** Run `uv run pytest` and verify all tests including earlier modules pass.

- [ ] **Step 12:** Run the integration test: `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` and verify it shows "Approved automatically (AUTO-001)".

- [ ] **Step 13:** Run `uv run check.py` and verify every line passes.
