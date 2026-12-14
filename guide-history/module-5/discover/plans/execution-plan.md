# Module 5: Execution Plan

## Files to Change

### `links.py` (modify)
Fill in the four empty functions:

1. **`sign(payload, key)`** — Use `hmac.new()` with the key, payload (encoded to UTF-8), and `hashlib.sha256` to create the HMAC. Return the digest as lowercase hex using `.hexdigest()`.

2. **`make_token(claim_id, decision, expires_at, key)`** — Join the three parts with dots, call `sign()` on that string, and append the signature as the fourth part.

3. **`check_token(token, key, now)`** — Split the token by dots. Validate the format: exactly 4 parts, claim ID matches `EXP-\d+`, decision is "approve" or "reject", expiry is 1-12 digits, signature is 64 hex characters. Recompute the signature of the first three parts and compare with `hmac.compare_digest()`. Check expiry with `now >= expires_at`. Return the appropriate outcome and extracted values.

4. **`record_decision(conn, claim_id, new_status)`** — Execute `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?` with parameters `(new_status, 'manager', claim_id, 'manager_review')`. Return `True` if `cursor.rowcount == 1`, else `False`.

## Tests to Run

1. **Unit tests:** `uv run pytest tests/test_module5.py` — all 9 tests in the locked file must pass
2. **Regression tests:** `uv run pytest` — all earlier modules' tests must still pass
3. **Integration test:** `uv run approvals.py list` — verify a waiting claim shows Approve and Reject links
4. **Decision test:** `uv run approvals.py decide "<approve link>"` — verify it records the decision once and refuses the second time
5. **Code quality:** `uv run check.py` — all checks must pass

## What We Will Not Do

- Change any given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`)
- Add logging or print statements (the functions are pure logic)
- Add error handling beyond what the requirements specify (invalid tokens return "invalid", not exceptions)
- Modify the token format or signature algorithm (HMAC-SHA256 is specified)
- Add a database commit in `record_decision()` (the caller owns the transaction)
