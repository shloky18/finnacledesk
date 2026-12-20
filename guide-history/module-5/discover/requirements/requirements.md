# Requirements: Module 5 - Signed Links and First Click Wins

## Goal
Implement four functions in `links.py` that enable secure manager approval links with cryptographic signatures and enforce that only the first decision for each claim is recorded, even if multiple clicks arrive simultaneously.

## Functional Requirements

### FR1: HMAC-SHA256 Signature Generation
The `sign()` function generates an HMAC-SHA256 signature for a payload string using a secret key.

**Details:**
- Input: payload string and secret key (bytes)
- Output: 64 lowercase hexadecimal characters
- Uses Python's `hmac` and `hashlib` modules
- Payload is encoded as UTF-8 before signing

**Test:** `test_the_signature_is_hmac_sha256_in_hex()` verifies the signature format, consistency, and that different inputs or keys produce different signatures.

---

### FR2: Token Creation
The `make_token()` function creates a signed token in the format `claim_id.decision.expiry.signature`.

**Details:**
- Input: claim_id (e.g., "EXP-0035"), decision ("approve" or "reject"), expiry timestamp (int), secret key (bytes)
- Output: token string with four dot-separated parts
- The signature covers the first three parts: `claim_id.decision.expiry`
- Uses `sign()` to generate the signature

**Test:** `test_a_good_link_works()` verifies that a properly formed token is created with the correct structure and passes validation.

---

### FR3: Token Validation
The `check_token()` function validates a token's format, signature, and expiry, returning the outcome and extracted values.

**Details:**
- Input: token string, secret key (bytes), current timestamp (int)
- Output: tuple of (outcome, claim_id, decision)
  - `"ok"`: valid token, not expired
  - `"invalid"`: wrong form, mismatched signature, or wrong key
  - `"expired"`: valid signature but at or after expiry time
- Validates token structure: claim_id matches `EXP-\d+`, decision is "approve" or "reject", expiry is digits, signature is 64 hex characters
- Compares signatures using `hmac.compare_digest()` to prevent timing attacks
- Returns `("invalid", "", "")` for any structural or signature problem
- Returns `("expired", claim_id, decision)` for expired but otherwise valid tokens

**Tests:**
- `test_a_changed_letter_is_refused()`: changing any part of the token invalidates it
- `test_a_link_signed_with_another_key_is_refused()`: wrong key is detected
- `test_a_badly_formed_token_is_refused()`: malformed tokens are rejected
- `test_an_expired_link_is_refused()`: expired tokens are detected (including boundary case where `now == expires_at`)

---

### FR4: First Click Wins Decision Recording
The `record_decision()` function records the manager's decision using a guarded UPDATE that ensures only the first click is recorded, even with concurrent requests.

**Details:**
- Input: database connection, claim_id, new_status ("approved" or "rejected")
- Output: `True` if this was the first click (decision recorded), `False` if already decided
- Executes: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- The WHERE clause ensures only waiting claims are updated
- Row count determines the return value: 1 row changed = first click, 0 rows = already decided
- Does not commit; the caller manages transactions

**Tests:**
- `test_the_first_click_records_the_decision()`: first click sets status and decided_by
- `test_a_second_click_changes_nothing()`: second click returns False and leaves status unchanged
- `test_a_claim_that_is_not_waiting_is_never_changed()`: claims with other statuses are never modified

---

## Guardrails

### G1: Signature Timing Attack Prevention
**Threat:** An attacker could forge signatures by measuring how long signature comparison takes, learning which bytes are correct.

**Enforcement:** The code uses `hmac.compare_digest()` instead of `==` for all signature comparisons. This function takes constant time regardless of where the mismatch occurs, preventing timing-based attacks.

**Test:** Code review confirms `hmac.compare_digest()` is used in `check_token()`.

---

### G2: Race Condition Prevention
**Threat:** Two clicks at the same moment could both read "manager_review" and both write a decision, causing the second click to overwrite the first.

**Enforcement:** The code uses a single guarded UPDATE with `status = 'manager_review'` in the WHERE clause. The database's row locking ensures only one UPDATE can match the condition. The row count tells us whether we won the race.

**Test:** 
- Code review confirms no separate SELECT before UPDATE
- `test_a_second_click_changes_nothing()` verifies the second click returns False and changes nothing

---

### G3: Token Forgery Prevention
**Threat:** An attacker could create fake approval links or modify existing ones (e.g., change reject to approve, or change the claim ID).

**Enforcement:**
- Every token includes an HMAC-SHA256 signature covering claim_id, decision, and expiry
- The secret key never leaves `approvals.py` and is stored in `data/approval.key` (already in `.gitignore`)
- Any change to the token invalidates the signature
- Signature verification happens before the token is used

**Tests:**
- `test_a_changed_letter_is_refused()`: any character change breaks the signature
- `test_a_link_signed_with_another_key_is_refused()`: signatures from other keys are rejected

---

### G4: Key Confidentiality
**Threat:** The secret signing key could be leaked through logs, commits, or error messages.

**Enforcement:**
- `links.py` never prints, logs, or returns the key
- `data/approval.key` is already in `.gitignore`
- The Finish checklist verifies the key is not staged for commit

**Test:** Key check command at Finish stage ensures no key material is committed.

---

## Summary
This module implements cryptographically signed approval links with four pure functions that handle signature generation, token creation, token validation, and atomic decision recording. The implementation prevents timing attacks, race conditions, and token forgery through careful use of HMAC-SHA256 and database transaction semantics.
