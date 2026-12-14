# Module 5: Requirement Verification Questions

## Assumptions

Based on the given files and tests, I'm making these assumptions:

1. **Token format is fixed:** `EXP-0035.approve.1795755245.c4cc7040...` (claim_id.decision.expiry.signature)
2. **Claim IDs match the pattern:** `EXP-` followed by digits (the test shows `EXP-0035`, `EXP-0036`)
3. **Valid decisions are:** `approve` or `reject` only (shown in `approvals.py` DECISIONS dict)
4. **Expiry is a Unix timestamp:** seconds since 1970-01-01 00:00:00 UTC (integer)
5. **Signature is exactly 64 hex characters:** lowercase a-f and 0-9

## Questions

### Q1: Token validation strictness
When checking the claim ID format in a token, should we:

**A) Accept any `EXP-` followed by one or more digits** (matches the test pattern and typical database IDs)

B) Accept any non-empty claim_id without format validation (more flexible)

C) Accept any string that doesn't contain a dot (to avoid confusion with token parts)

D) Other (please describe)

**Recommended: A** — The tests show `EXP-0035` and `EXP-0036`, and this is the standard claim ID format in the system.

[Answer]: A

---

### Q2: Expiry boundary condition
When a token's expiry equals the current time (now == expires_at), should we:

**A) Treat it as expired** (the test shows `check_token(make_token(..., NOW, KEY), KEY, NOW)[0] == "expired"`, so equality counts as expired)

B) Treat it as still valid (expires at the moment after)

C) Other (please describe)

**Recommended: A** — The locked test explicitly checks that `NOW == expires_at` returns "expired".

[Answer]: A

---

### Q3: Empty or whitespace-only tokens
When `check_token()` receives an empty string or whitespace, should we:

**A) Return ("invalid", "", "")** immediately without trying to parse it

B) Try to split it and let it fail naturally (fewer special cases)

C) Other (please describe)

**Recommended: A** — The test shows `check_token("", KEY, NOW) == ("invalid", "", "")`, so handle it explicitly.

[Answer]: A

---

### Q4: Maximum expiry value
Should we validate that the expiry timestamp is reasonable (not negative, not absurdly far in the future)?

A) No validation needed (trust the input)

**B) Basic sanity: expiry must be a non-negative integer with up to 12 digits** (matches the TOKEN_PATTERN in approvals.py: `\d{1,12}`)

C) Strict: expiry must be between 2020 and 2100

D) Other (please describe)

**Recommended: B** — The TOKEN_PATTERN in `approvals.py` already enforces `\d{1,12}`, so we should match that constraint.

[Answer]: B

---

### Q5: Race condition in record_decision
The "first click wins" requirement says to use a guarded UPDATE. If two requests arrive at exactly the same moment:

A) Both will try the UPDATE; one succeeds (rowcount=1), one fails (rowcount=0); both are correct

**B) The database's transaction isolation ensures only one succeeds; this is the expected behavior**

C) We need an additional lock mechanism beyond the guarded UPDATE

D) Other (please describe)

**Recommended: B** — The guarded UPDATE with `status = 'manager_review'` in the WHERE clause is atomic; SQLite's transaction handling ensures only one UPDATE can change a row from 'manager_review' to the new status.

[Answer]: B 

---

### Q6: Signature comparison timing
The module requires using `hmac.compare_digest()` instead of `==`. Should we also:

A) Use constant-time comparison for the entire token check (including format validation)

**B) Use `hmac.compare_digest()` only for comparing the HMAC signature; format checks can use normal string operations**

C) Other (please describe)

**Recommended: B** — Timing attacks matter for the signature comparison (where partial matches reveal information), but format checks (counting dots, checking character sets) don't leak useful cryptographic information.

[Answer]: B
