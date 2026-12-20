# Code Generation Plan: Module 5

## Implementation Steps

### Step 1: Add imports to links.py
- [x] Add `import hmac` at the top of the file
- [x] Add `import hashlib` at the top of the file
- [x] Add `import re` at the top of the file
- [x] Keep the existing `import sqlite3` (already present)

### Step 2: Implement sign() function
- [x] Remove the `raise NotImplementedError` line
- [x] Encode the payload string to UTF-8 bytes: `payload.encode("utf-8")`
- [x] Create HMAC digest: `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the digest as lowercase hex: `digest.hexdigest()`
- [x] Verify the function returns exactly 64 hex characters

### Step 3: Implement make_token() function
- [x] Remove the `raise NotImplementedError` line
- [x] Build the payload string: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the complete token: `f"{payload}.{signature}"`
- [x] Verify the token has exactly 4 dot-separated parts

### Step 4: Implement check_token() function
- [x] Remove the `raise NotImplementedError` line
- [x] Split the token by dots: `parts = token.split(".")`
- [x] Check if there are exactly 4 parts; if not, return `("invalid", "", "")`
- [x] Extract the parts: `claim_id, decision, expiry_str, provided_sig = parts`
- [x] Validate structure with regex or explicit checks:
  - claim_id matches pattern `^EXP-\d+$`
  - decision is exactly "approve" or "reject"
  - expiry_str contains only digits and is 1-12 characters
  - provided_sig is exactly 64 hex characters (matches `^[0-9a-f]{64}$`)
- [x] If any validation fails, return `("invalid", "", "")`
- [x] Convert expiry string to int: `expires_at = int(expiry_str)`
- [x] Reconstruct the payload: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Compute expected signature: `expected_sig = sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(provided_sig, expected_sig)`
- [x] If signatures don't match, return `("invalid", "", "")`
- [x] Check expiry: if `now >= expires_at`, return `("expired", claim_id, decision)`
- [x] Otherwise return `("ok", claim_id, decision)`

### Step 5: Implement record_decision() function
- [x] Remove the `raise NotImplementedError` line
- [x] Write the SQL UPDATE query: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Execute the query with parameters: `cursor = conn.execute(sql, (new_status, claim_id))`
- [x] Get the row count: `row_count = cursor.rowcount`
- [x] Return `True` if `row_count == 1`, otherwise return `False`
- [x] Verify no COMMIT is called (transaction managed by caller)

### Step 6: Run module 5 tests
- [x] Run `uv run pytest tests/test_module5.py -v`
- [x] Verify all 9 tests pass
- [x] Fix any failures before proceeding

### Step 7: Run all tests
- [x] Run `uv run pytest`
- [x] Verify all tests pass, including earlier modules
- [x] Fix any regressions

### Step 8: Run integration tests
- [x] Run `uv run approvals.py list` to see waiting claims with links
- [x] If no claim is waiting, file RC-10 as E013:
  - `uv run ask.py --receipt receipts/RC-10.png --as E013`
  - `uv run ask.py "Yes, file it" --as E013`
- [x] Copy an Approve link from the output
- [x] Run `uv run approvals.py decide "<approve_link>"`
- [x] Verify output: "Decision recorded: approved"
- [x] Run the same command again
- [x] Verify output: "Decision already recorded"

### Step 9: Run code quality checks
- [x] Run `uv run check.py`
- [x] Verify all checks pass
- [x] Fix any style or linting issues

---

## Success Criteria

All checkboxes above must be ticked, and these conditions must be met:

1. `uv run pytest tests/test_module5.py` shows all tests passed
2. `uv run pytest` shows all tests passed (no regressions)
3. `uv run approvals.py list` shows at least one waiting claim with valid links
4. `uv run approvals.py decide` works correctly for first and second clicks
5. `uv run check.py` passes all checks
6. Only `links.py` was modified
