# Module 4: Requirement Verification Questions

## Question 1: Handling the age calculation
When checking if an expense is at most 30 days old, should we count the expense date itself as day zero?

For example, if today is 2026-12-09 and the expense date is 2026-11-09:
- Counting from Nov 9: difference is exactly 30 days → should this pass?
- If the expense date is 2026-11-08: difference is 31 days → should this fail?

**Options:**
A. 30 days or fewer passes (30 passes, 31 fails) — **Recommended**  
B. Fewer than 30 days passes (29 passes, 30 fails)  
C. Other (please describe)

**Why recommended:** The docstring says "at most max_age_days old" and the test `test_thirty_days_old_passes()` confirms that an expense exactly 30 days ago should pass.

**[Answer]:**  A

---

## Question 2: Order of refusal when multiple rules fail
If a claim fails both the duplicate check (FIN-008) and the deadline check (FIN-003), which decided_by should we return?

**Options:**
A. FIN-008 (duplicate) takes priority — **Recommended**  
B. FIN-003 (deadline) takes priority  
C. Return the first one encountered in order  
D. Other (please describe)

**Why recommended:** The test `test_a_duplicate_wins_over_the_deadline()` explicitly checks this case and expects FIN-008.

**[Answer]:** A

---

## Question 3: Normalizing vendor names for duplicate detection
When comparing vendor names, should we normalize both the new claim's vendor and all earlier claims' vendors by:
- Converting to uppercase
- Collapsing multiple spaces to single spaces
- Trimming leading/trailing whitespace

For example: "Cafe  Aroma " becomes "CAFE AROMA"

**Options:**
A. Yes, normalize both — **Recommended**  
B. Only normalize the earlier claims  
C. Use Python's casefold() instead of upper()  
D. Other (please describe)

**Why recommended:** The test shows "CAFE AROMA" (earlier) should match "Cafe  Aroma " (new claim), so both need the same normalization.

**[Answer]:**  A

---

## Question 4: When a grade has no limit
If the employee's grade is not in the meal_limit dictionary (for example, an empty string "" or a grade like "4"), what should decide_claim return?

**Options:**
A. manager_review with decided_by="" — **Recommended**  
B. refused with decided_by="FIN-001"  
C. Assume a default limit  
D. Other (please describe)

**Why recommended:** The docstring says "anything not clearly fine goes to a person, never to approval" and the test `test_no_known_limit_for_the_grade_goes_to_the_manager()` expects manager_review.

**[Answer]:**  A

---

## Question 5: Structure of the checks list
Each check in the returned checks list should include which fields?

**Options:**
A. rule_id, name, checked (string describing what was compared), passed (boolean) — **Recommended**  
B. Only rule_id and passed  
C. rule_id, checked, passed (no name field)  
D. Other (please describe)

**Why recommended:** The docstring specifies this exact structure, and the test `test_each_check_says_what_was_compared()` verifies that each check has a "checked" field and "passed" is a boolean.

**[Answer]:** A

---

## Question 6: Date string format
The expense_date arrives as a string in YYYY-MM-DD format. Should we parse it to a date object before comparing with today?

**Options:**
A. Yes, parse to datetime.date and compare as date objects — **Recommended**  
B. Compare as strings  
C. Other (please describe)

**Why recommended:** The rule says "Compare dates as dates (datetime.date), never as text" and the today parameter is already a date object.

**[Answer]:** A

---

## Assumptions

I'm making these assumptions based on the given files and tests:

1. **All three rules are always checked:** Even if FIN-001 fails, we still check FIN-003 and FIN-008 and return all three check results. The decision is based on which rules failed, not on stopping at the first failure.

2. **The checks list order is FIN-001, FIN-003, FIN-008:** The test `test_a_claim_that_passes_all_three_rules_is_approved()` expects the rule_ids in this exact order.

3. **Date parsing never fails:** Since the tests provide valid date strings and the given code uses them successfully, I'll assume expense_date is always in valid YYYY-MM-DD format.

4. **Amount is always a valid number:** The claim dictionary has amount as a number (not a string that needs parsing), since the tests pass amounts like 1200, 2500 directly.

5. **Vendor names can have extra spaces:** Based on the test `test_a_duplicate_is_refused_by_fin_008()`, vendor names can have multiple spaces between words or trailing spaces.

6. **Earlier claims list structure:** Each earlier claim has at least "vendor" and "expense_date" keys, as shown in the tests and the docstring.

If any assumption is incorrect, please let me know.
