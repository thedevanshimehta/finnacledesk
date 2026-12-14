# Module 5: Requirements

## Goal

Implement four functions in `links.py` that enable the manager to approve or reject claims using signed, time-limited links. The signatures prevent forgery, and the database UPDATE ensures only the first click counts.

## Functional Requirements

### FR1: HMAC-SHA256 signature generation
`sign(payload, key)` creates an HMAC-SHA256 signature of the payload string using the secret key, returning exactly 64 lowercase hexadecimal characters.

**Test:** The locked test verifies `sign("EXP-0035.approve.1800172800", KEY)` returns `"c4cc7040613084bd8ff103de8d4a19e38484fc1427fd9ca78c7308e21764bf9c"`, that different payloads produce different signatures, and that all characters are hex digits.

### FR2: Token creation
`make_token(claim_id, decision, expires_at, key)` assembles a token in the form `claim_id.decision.expires_at.signature`, where the signature is the HMAC-SHA256 (from `sign()`) of the first three parts joined by dots.

**Test:** The locked test checks that `make_token("EXP-0035", "approve", LATER, KEY)` starts with `"EXP-0035.approve."`, has exactly three dots, and that `check_token()` accepts it as "ok".

### FR3: Token validation
`check_token(token, key, now)` returns `(outcome, claim_id, decision)` where outcome is "invalid", "expired", or "ok". A token is invalid if its format is wrong (not four dot-separated parts; claim ID not matching `EXP-####`; decision not "approve" or "reject"; expiry not 1-12 digits; signature not 64 hex characters) or if the signature doesn't match. A token is expired if `now >= expires_at`. Signatures are compared with `hmac.compare_digest()` to prevent timing attacks. For invalid tokens, return empty strings for claim_id and decision.

**Test:** The locked test verifies that good tokens return "ok", that changing any character (in claim ID, decision, expiry, or signature) returns "invalid", that tokens signed with another key are invalid, that badly-formed tokens are invalid, and that tokens at or after expiry return "expired" with the claim_id and decision still provided.

### FR4: First-click-wins decision recording
`record_decision(conn, claim_id, new_status)` records the manager's decision by executing one UPDATE statement: `UPDATE claims SET status = new_status, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. The function returns `True` if the rowcount is 1 (this click was first), or `False` if the rowcount is 0 (another click already changed it, or the claim wasn't waiting). The function does not commit; the caller owns the transaction.

**Test:** The locked test verifies that the first call returns `True` and updates the status and decided_by fields, that a second call returns `False` and leaves the status unchanged, and that a claim with a different status is never changed.

## Guardrails

**G1: Signatures cannot be forged.** The HMAC-SHA256 algorithm and secret key ensure that an attacker who changes any part of the token (claim ID, decision, or expiry) cannot produce a valid signature without knowing the key. Code enforces this by recomputing the signature and comparing it with `hmac.compare_digest()`, which prevents timing attacks that could reveal partial signature matches.

**G2: Only the first decision is recorded.** Even if the manager clicks Approve and Reject at the same moment, only one UPDATE succeeds because the WHERE clause includes `status = 'manager_review'`. The first UPDATE changes the status, so the second UPDATE's WHERE clause finds no matching row and changes nothing. Code enforces this by checking the rowcount and returning `True` only when exactly one row changed.

**G3: The secret key never leaves `approvals.py`.** The key is stored in `data/approval.key` (which is in `.gitignore`) and is never logged, printed, or passed to functions that could expose it. Code enforces this by keeping the key-loading logic in `approvals.py` and passing the key only to the four functions in `links.py`, which use it only for HMAC operations.

**G4: Expired links are refused.** A link that has reached or passed its expiry time returns "expired" and is not processed. Code enforces this by comparing `now >= expires_at` before returning "ok".

## How Each Requirement Will Be Tested

- **FR1:** Run `uv run pytest tests/test_module5.py::test_the_signature_is_hmac_sha256_in_hex`
- **FR2:** Run `uv run pytest tests/test_module5.py::test_a_good_link_works`
- **FR3:** Run `uv run pytest tests/test_module5.py::test_a_changed_letter_is_refused`, `test_a_link_signed_with_another_key_is_refused`, `test_a_badly_formed_token_is_refused`, and `test_an_expired_link_is_refused`
- **FR4:** Run `uv run pytest tests/test_module5.py::test_the_first_click_records_the_decision`, `test_a_second_click_changes_nothing`, and `test_a_claim_that_is_not_waiting_is_never_changed`
- **All together:** Run `uv run pytest tests/test_module5.py` (all tests pass) and `uv run pytest` (earlier modules' tests still pass)
- **End-to-end:** Run `uv run approvals.py list` to see a waiting claim with links, then `uv run approvals.py decide "<approve link>"` to record the decision and confirm that running it again prints "Decision already recorded"
- **Code quality:** Run `uv run check.py` (all checks pass)
