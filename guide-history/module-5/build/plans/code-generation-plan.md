# Module 5: Code Generation Plan

## Implementation Steps

### Step 1: Import required modules
- [x] Add `import hmac` at the top of `links.py`
- [x] Add `import hashlib` at the top of `links.py`
- [x] Add `import re` at the top of `links.py` for claim ID validation

### Step 2: Implement `sign()` function
- [x] Create HMAC object using `hmac.new(key, payload.encode('utf-8'), hashlib.sha256)`
- [x] Return the hexadecimal digest using `.hexdigest()`
- [x] Remove the `NotImplementedError` placeholder

### Step 3: Implement `make_token()` function
- [x] Build the payload string: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the token: `f"{payload}.{signature}"`
- [x] Remove the `NotImplementedError` placeholder

### Step 4: Implement `check_token()` function - Part A (Format validation)
- [x] Handle empty or whitespace-only tokens: return `("invalid", "", "")` immediately
- [x] Split token by dots: `parts = token.split(".")`
- [x] Check exactly 4 parts: if `len(parts) != 4`, return `("invalid", "", "")`
- [x] Extract the four parts: `claim_id, decision, expiry_str, signature = parts`
- [x] Validate claim_id matches `EXP-\d+` using regex
- [x] Validate decision is "approve" or "reject"
- [x] Validate expiry_str is 1-12 digits using regex
- [x] Validate signature is exactly 64 hex characters using regex
- [x] If any validation fails, return `("invalid", "", "")`

### Step 5: Implement `check_token()` function - Part B (Signature verification)
- [x] Convert expiry_str to integer: `expires_at = int(expiry_str)`
- [x] Rebuild the payload: `payload = f"{claim_id}.{decision}.{expires_at}"`
- [x] Compute expected signature: `expected_sig = sign(payload, key)`
- [x] Compare using `hmac.compare_digest(signature, expected_sig)`
- [x] If signatures don't match, return `("invalid", "", "")`

### Step 6: Implement `check_token()` function - Part C (Expiry check)
- [x] Check if expired: `if now >= expires_at`
- [x] If expired, return `("expired", claim_id, decision)`
- [x] If not expired, return `("ok", claim_id, decision)`
- [x] Remove the `NotImplementedError` placeholder

### Step 7: Implement `record_decision()` function
- [x] Execute UPDATE with WHERE clause: `cursor = conn.execute("UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = ?", (new_status, 'manager', claim_id, 'manager_review'))`
- [x] Check the rowcount: `return cursor.rowcount == 1`
- [x] Remove the `NotImplementedError` placeholder

### Step 8: Run unit tests
- [ ] Run `uv run pytest tests/test_module5.py` and verify all tests pass

### Step 9: Run regression tests
- [ ] Run `uv run pytest` and verify all earlier tests still pass

### Step 10: Run integration tests
- [ ] Run `uv run approvals.py list` and verify a waiting claim shows with links
- [ ] Run `uv run approvals.py decide "<approve link>"` and verify it records the decision
- [ ] Run the same decide command again and verify it prints "Decision already recorded"

### Step 11: Run code quality checks
- [ ] Run `uv run check.py` and verify all checks pass
