# Requirement Verification Questions — Module 3a

## Questions

### 1. What should the tool return when an employee has no claims?
**Options:**
- A. An empty JSON list `[]`
- B. A JSON object with a message field: `{"message": "No claims found"}`
- C. An error
- D. Other (please describe)

**Recommended:** A
**Why:** An empty list is the simplest and most standard way to represent "no results" in a data query.

[Answer]: A

---

### 2. Should the tool include claims with status "rejected" or only approved/pending?
**Options:**
- A. All claims regardless of status
- B. Only approved and pending claims
- C. Only approved claims
- D. Other (please describe)

**Recommended:** A
**Why:** An employee should see their entire history. The status field tells them what happened.

[Answer]: A

---

### 3. If the asker_id is missing from meta, what error message should the tool return?
**Options:**
- A. "Missing asker_id in request context"
- B. "Authentication required"
- C. "Cannot determine who is asking"
- D. Other (please describe)

**Recommended:** C
**Why:** It describes the problem in plain language without exposing implementation details.

[Answer]: A

---

### 4. What should happen if the asker_id exists but is not in employees.csv?
**Options:**
- A. Return an empty list (treat them as a valid employee with no claims)
- B. Raise an error "Unknown employee"
- C. Log a warning and return an empty list
- D. Other (please describe)

**Recommended:** A
**Why:** The test expects this behavior (`test_an_unknown_employee_gets_no_claims`). It's also simpler: the tool checks claims, not employee validity.

[Answer]: A

---

### 5. Should amount be returned as a number or a string?
**Options:**
- A. Number (integer, since amounts in the CSV appear to be whole rupees)
- B. String (keep the CSV format exactly)
- C. Number (float, in case of decimal amounts)
- D. Other (please describe)

**Recommended:** A
**Why:** Amounts are numeric data. The CSV shows whole numbers. JSON numeric types are more useful for calculations.

[Answer]: A

---

### 6. Should the tool validate that the CSV file exists before trying to read it?
**Options:**
- A. Yes, raise a clear error if the file is missing
- B. No, let Python's file open error propagate
- C. Yes, but return an empty list instead of an error
- D. Other (please describe)

**Recommended:** A
**Why:** A missing data file is a configuration problem, not a "no results" case. A clear error helps diagnose it.

[Answer]: A

---

## Assumptions

I am making these assumptions based on the given files and tests:

1. **CSV format is fixed:** The columns in `expense_claims.csv` match what the test expects (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on). No extra validation is needed.

2. **Date sorting:** "Newest first" means sorting by `expense_date` in descending order, not `submitted_on`. The test checks claim order by claim_id, and in the sample data expense_date correlates with claim_id order.

3. **CSV location:** The file is at `data/expense_claims.csv`, relative to the project root where the MCP server runs.

4. **Field inclusion:** All fields from the CSV are returned, including `decided_by` even when empty. The test checks for specific fields but doesn't forbid others.

5. **No caching:** Each tool call reads the CSV fresh. This is acceptable for a learning module with synthetic data.

6. **Error handling for malformed CSV:** If the CSV is malformed, let Python's csv module raise its standard error. This is a data integrity issue, not a user-facing case.

7. **Empty string handling:** Empty fields in the CSV (like `decided_by` for pending claims) are returned as empty strings, not null.
