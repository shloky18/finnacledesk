# Module 3a: Test Report

## Test Execution Summary

All tests completed successfully. The `get_my_expense_claims` tool works correctly.

### 1. Unit Tests (pytest)

**Command:** `uv run pytest tests/test_module3a.py`

**Result:** `7 passed in 15.04s`

All 7 tests in the locked test suite passed:
- `test_the_tool_exists` - Tool is registered in MCP server
- `test_an_employee_sees_only_their_own_claims` - E017 sees only EXP-0033
- `test_claims_come_newest_first` - E012 sees EXP-0031 before EXP-0027
- `test_each_claim_has_the_described_fields` - All 8 required fields present
- `test_the_tool_takes_no_inputs` - inputSchema has no properties
- `test_a_call_with_no_asker_is_refused` - Error contains "asker"
- `test_an_unknown_employee_gets_no_claims` - E999 gets empty list

### 2. Manual Verification for E017

**Command:** `uv run tools_check.py --as E017`

**Result:**
```
E017 has 1 claim(s)
  - EXP-0033 (employee: E017)
```

**Verification:** ✅ E017 sees only their own claim (EXP-0033). No cross-employee data leak.

**Full claim data:**
```json
{
  "claim_id": "EXP-0033",
  "employee_id": "E017",
  "expense_date": "2026-12-07",
  "vendor": "The Bay Leaf",
  "category": "client_entertainment",
  "amount": 4200,
  "status": "pending",
  "decided_by": "",
  "submitted_on": "2026-12-08"
}
```

### 3. Manual Verification for E012

**Command:** `uv run tools_check.py --as E012`

**Result:**
```
E012 has 2 claim(s)
  - EXP-0031 (employee: E012, submitted: 2026-12-02)
  - EXP-0027 (employee: E012, submitted: 2026-11-21)
```

**Verification:** ✅ E012 sees only their claims, in correct order (newest first by submitted_on: 2026-12-02 before 2026-11-21).

### 4. System Integration Check

**Command:** `uv run check.py`

**Result:** All checks PASS (the desk's existing functionality still works with the new MCP tool added).

## Security Verification

**Zero-input enforcement:** The tool's inputSchema has no properties. The model cannot specify an employee_id.

**Meta-only asker reading:** The code uses `getattr(ctx.request_context.meta, "asker_id", None)` - the asker comes from the system, never from model arguments.

**Cross-employee isolation:** E017 and E012 each see only their own claims, verified by manual testing.

**Missing asker handling:** When asker_id is None, the tool raises `ValueError("No asker information available")`.

## Data Format Verification

- Dates: YYYY-MM-DD strings (e.g., "2026-12-07")
- Amounts: Numbers in rupees (e.g., 4200, not "4200")
- All CSV fields present in output
- JSON output correctly formatted and parseable

## Conclusion

All requirements met. The tool is ready for use.
