# Requirement Verification Questions: Module 5

These questions clarify the security behavior and edge cases for the signed approval links.

---

## Question 1: Token expiry boundary
When checking if a link has expired, should a token with `expires_at` exactly equal to `now` be considered expired or still valid?

**Options:**
- A. Expired (at or after the expiry means expired)  ← **Recommended**: matches common practice where expiry is exclusive
- B. Still valid (only strictly after the expiry means expired)
- C. Other (please describe)

**Why recommended:** The test `test_an_expired_link_is_refused()` checks both `NOW - 1` (clearly expired) and `NOW` (boundary case), expecting both to be "expired". This confirms expiry is inclusive.

[Answer]:

---

## Question 2: Invalid token parts
If a token has the right number of parts (4) but the claim_id doesn't match the pattern `EXP-\d+`, should this be rejected as "invalid"?

**Options:**
- A. Yes, reject it as invalid  ← **Recommended**: the docstring says "claim IDs look like EXP-0035"
- B. No, accept any claim_id format as long as signature matches
- C. Other (please describe)

**Why recommended:** The docstring explicitly states the form requirement for claim IDs, suggesting validation is needed.

[Answer]:

---

## Question 3: Decision validation
Should `check_token()` validate that the decision field is exactly "approve" or "reject", or accept any value as long as the signature matches?

**Options:**
- A. Validate that decision is "approve" or "reject" only  ← **Recommended**: the docstring lists these two values explicitly
- B. Accept any decision value if signature is valid
- C. Other (please describe)

**Why recommended:** The docstring specifies "the decision is approve or reject", and the tests only use these two values.

[Answer]:

---

## Question 4: Expiry timestamp validation
Should we validate that the expiry timestamp is a reasonable value (e.g., positive integer, not absurdly large)?

**Options:**
- A. No extra validation, just check it's digits and can be converted to int  ← **Recommended**: keeps the function simple
- B. Yes, reject timestamps that are negative or unreasonably far in the future
- C. Other (please describe)

**Why recommended:** The docstring says "the expiry is digits", not "valid timestamp". Signature verification already prevents tampering, so format checking is sufficient.

[Answer]:

---

## Assumptions

Based on the module prompt, given files, and tests, I'm making these assumptions:

1. **HMAC uses SHA-256**: The signature is HMAC-SHA256 (hex), 64 characters long, generated using Python's `hmac` and `hashlib` modules.

2. **Payload encoding**: The payload to sign is the first three parts joined with dots, encoded as UTF-8 bytes.

3. **Case sensitivity**: The signature comparison is case-insensitive (or normalized to lowercase) since the signature is specified as "lower-case hexadecimal characters".

4. **Database atomicity**: The `record_decision()` function relies on SQLite's transaction handling in the calling code (`approvals.py`), so we don't manage transactions inside the function.

5. **Return value semantics**: `record_decision()` returns `True` when the UPDATE changes exactly 1 row (first click), and `False` when it changes 0 rows (already decided or not waiting).

6. **No logging in links.py**: Since this is a pure function module with no imports beyond standard library, we don't add logging. The calling code in `approvals.py` handles that.
