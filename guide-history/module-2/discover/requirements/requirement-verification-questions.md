# Requirements Verification Questions - Module 2

## Question 1: Handling malformed headings
If the handbook has a heading that looks like a rule but doesn't match the pattern exactly (e.g., missing asterisks, wrong format), should it be:

A. Skipped entirely - only exact pattern matches are rules  
B. Included as text of the previous rule  
C. Treated as an error and stop processing  
D. Other (please describe)

**Recommended:** A - Skip it. The given `RULE_ID_PATTERN` is strict (must match `### \*\*[A-Z]+-\d{3} .+\*\*`), so only exact matches are rules.

[Answer]: A

## Question 2: Whitespace in rule text
When extracting a rule's text (the content between its heading and the next heading), should we:

A. Keep all whitespace exactly as-is  
B. Strip leading and trailing whitespace only  
C. Normalize all internal whitespace to single spaces  
D. Other (please describe)

**Recommended:** B - Strip leading and trailing whitespace. This keeps the text clean without changing the internal formatting of lists, paragraphs, etc.

[Answer]: B

## Question 3: Empty rule text
If a rule heading is immediately followed by another rule heading (no content between them), should we:

A. Include it with empty text  
B. Skip that rule entirely  
C. Treat it as an error  
D. Other (please describe)

**Recommended:** A - Include it with empty text. The heading exists, so it's a rule, even if the text is empty.

[Answer]: A

## Question 4: Score clamping
When calculating the score as `1 - cosine_distance`, if the distance is somehow negative or greater than 2 (outside the normal [0, 2] range for cosine), should we:

A. Clamp the final score to [0, 1]  
B. Raise an error  
C. Return the unclamped value  
D. Other (please describe)

**Recommended:** A - Clamp to [0, 1]. This ensures the score is always in the expected range, handling any numerical edge cases.

[Answer]: A

## Question 5: Rule ID matching in found_rule_ids()
When scanning the reply for rule IDs, should we:

A. Match only word-bounded IDs (e.g., "FIN-001" but not "XFIN-001X")  
B. Match IDs anywhere in the text  
C. Match only IDs that appear with specific punctuation (parentheses, periods)  
D. Other (please describe)

**Recommended:** A - Word-bounded only. The pattern `\b[A-Z]+-\d{3}\b` ensures we match real rule IDs, not IDs embedded in other text.

[Answer]: A

## Question 6: Duplicate rule IDs in reply
If the reply mentions the same rule ID multiple times (e.g., "FIN-001 says X. Also see FIN-001 for Y"), should found_rule_ids() return:

A. Only the first occurrence (deduplicated list)  
B. All occurrences in order  
C. Only unique IDs, in the order first mentioned  
D. Other (please describe)

**Recommended:** C - Unique IDs in order of first mention. This matches the requirement "in the order the reply first names them" and avoids showing the same source multiple times.

[Answer]: C

---

## Assumptions

1. **The handbook format is stable:** All rule headings follow the exact pattern `### **[A-Z]+-\d{3} Title**`.

2. **ChromaDB returns valid distances:** Cosine distances from ChromaDB are in the normal range [0, 2].

3. **Passages exist:** The search always returns at least one passage (empty results are handled by the caller).

4. **Rule IDs in the handbook are unique:** No two rules share the same ID.

5. **The saved handbook in `handbook/finance-policy.md` matches the downloaded version:** Tests use the saved copy.

