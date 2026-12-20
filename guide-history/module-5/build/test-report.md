# Test Report: Module 5

## Module 5 Tests
**Command:** `uv run pytest tests/test_module5.py -v`
**Result:** ✅ All 9 tests passed

```
============================= test session starts =============================
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\HP\Workspaces\FinnacleDesk
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.15.1
collected 9 items

tests\test_module5.py .........                                          [100%]

============================== 9 passed in 0.04s ==============================
```

**Tests verified:**
- `test_the_signature_is_hmac_sha256_in_hex`: Signature format and consistency
- `test_a_good_link_works`: Valid token creation and validation
- `test_a_changed_letter_is_refused`: Tampering detection in signature, decision, claim_id, and expiry
- `test_a_link_signed_with_another_key_is_refused`: Key validation
- `test_a_badly_formed_token_is_refused`: Malformed token rejection
- `test_an_expired_link_is_refused`: Expiry boundary checking (including `now == expires_at`)
- `test_the_first_click_records_the_decision`: First click recording with correct status and decided_by
- `test_a_second_click_changes_nothing`: Second click returns False and leaves database unchanged
- `test_a_claim_that_is_not_waiting_is_never_changed`: Claims with other statuses are protected

---

## All Tests (Including Earlier Modules)
**Command:** `uv run pytest`
**Result:** ✅ All 59 tests passed in 33.56s

This confirms no regressions were introduced in earlier modules.

---

## Integration Tests

### Filed Claim
Filed EXP-0036 as E013 (Sneha Patil) with status `manager_review`.

### Approval Links Generated
```
Approve: http://127.0.0.1:8000/approve?t=EXP-0036.approve.1797919381.4d75033cc25c377b8984aafac56b77d0536288b467cee9fd00c79b0480eb5ac5
Reject: http://127.0.0.1:8000/approve?t=EXP-0036.reject.1797919381.50774313fcea1e42e7b1c135075dcd3826a4f783cb07993c0a54138b05e57ae7
```

### First Decision
**Command:** `uv run approvals.py decide "<approve_link>"`
**Output:** `Decision recorded: approved`
**Status:** ✅ Claim status changed to 'approved', decided_by set to 'manager'

### Second Decision (Same Link)
**Command:** `uv run approvals.py decide "<approve_link>"` (repeated)
**Output:** `Decision already recorded: approved. Nothing was changed.`
**Status:** ✅ Database unchanged, confirming "first click wins"

---

## Code Quality Checks
**Command:** `uv run check.py`
**Result:** ✅ All 9/9 checks passed

```
============================================================
FinnacleDesk - Setup Verification
============================================================
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
PASS: data/approval.key is listed in .gitignore
============================================================
Results: 9/9 checks passed
```

The last check confirms that `data/approval.key` is properly excluded from version control.

---

## Summary
All tests pass. The four functions in `links.py` correctly implement:
1. HMAC-SHA256 signature generation
2. Signed token creation
3. Token validation with timing-attack-resistant comparison
4. Atomic "first click wins" decision recording

The implementation follows all security requirements: signatures use `hmac.compare_digest()`, the database update is guarded to prevent race conditions, and the secret key is never exposed.
