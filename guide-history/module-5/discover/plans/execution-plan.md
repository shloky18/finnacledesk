# Execution Plan: Module 5

## Files to Change

### 1. `links.py` (modify)
Fill in the four empty functions with their implementations:

1. **`sign(payload: str, key: bytes) -> str`**
   - Import `hmac` and `hashlib` at the top of the file
   - Create HMAC-SHA256 digest of the payload (UTF-8 encoded) using the key
   - Return the digest as 64 lowercase hexadecimal characters

2. **`make_token(claim_id: str, decision: str, expires_at: int, key: bytes) -> str`**
   - Construct the payload: `f"{claim_id}.{decision}.{expires_at}"`
   - Call `sign()` to generate the signature
   - Return: `f"{payload}.{signature}"`

3. **`check_token(token: str, key: bytes, now: int) -> tuple[str, str, str]`**
   - Import `re` at the top for pattern matching
   - Split the token by dots and validate it has exactly 4 parts
   - Validate the structure using a regex pattern:
     - claim_id matches `EXP-\d+`
     - decision is "approve" or "reject"
     - expiry is 1-12 digits
     - signature is 64 hexadecimal characters
   - If structure is invalid, return `("invalid", "", "")`
   - Reconstruct the payload from the first three parts
   - Compute the expected signature using `sign()`
   - Compare signatures using `hmac.compare_digest()` (not `==`)
   - If signature doesn't match, return `("invalid", "", "")`
   - Check expiry: if `now >= expires_at`, return `("expired", claim_id, decision)`
   - Otherwise return `("ok", claim_id, decision)`

4. **`record_decision(conn: sqlite3.Connection, claim_id: str, new_status: str) -> bool`**
   - Execute UPDATE query: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
   - Parameters: `(new_status, claim_id)`
   - Get the row count from the cursor: `cursor.rowcount`
   - Return `True` if rowcount == 1 (first click), `False` if rowcount == 0 (already decided)
   - Do not commit the transaction

---

## Tests to Run

### Module 5 Tests
Run `uv run pytest tests/test_module5.py` to verify:
- `test_the_signature_is_hmac_sha256_in_hex`: signature format and consistency
- `test_a_good_link_works`: valid token creation and validation
- `test_a_changed_letter_is_refused`: tampering detection
- `test_a_link_signed_with_another_key_is_refused`: key validation
- `test_a_badly_formed_token_is_refused`: malformed token rejection
- `test_an_expired_link_is_refused`: expiry boundary checking
- `test_the_first_click_records_the_decision`: first click recording
- `test_a_second_click_changes_nothing`: second click rejection
- `test_a_claim_that_is_not_waiting_is_never_changed`: status protection

### All Tests
Run `uv run pytest` to ensure earlier modules still pass.

### Integration Tests
1. `uv run approvals.py list` - verify a waiting claim shows with Approve/Reject links
2. `uv run approvals.py decide "<approve_link>"` - verify decision recording
3. Run the same command again - verify "already recorded" message

### Code Quality
Run `uv run check.py` to verify code style and linting.

---

## What We Will NOT Do

1. **No changes to given files**: `approvals.py`, `approval_pages.py`, and `tests/test_module5.py` remain unchanged
2. **No web server testing**: Integration testing will use the CLI tools only; web UI testing is not in scope
3. **No additional validation**: Beyond what's specified in the docstrings and tests (e.g., no extra business logic about claim amounts or expiry durations)
4. **No logging in links.py**: The module is pure functions; `approvals.py` handles all logging
5. **No key management code**: The key loading and storage is already implemented in `approvals.py`
6. **No database schema changes**: The claims table structure is already correct for the guarded UPDATE

---

## Summary

This is a one-unit implementation: fill in four functions in `links.py` using Python's standard library (`hmac`, `hashlib`, `re`, `sqlite3`). The functions are independent and can be implemented in order. Total estimated implementation: approximately 50-60 lines of code across the four functions.
