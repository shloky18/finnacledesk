# Requirements: Module 4 - decide_claim()

## Goal

Implement `decide_claim()` in `claim_rules.py` to decide whether an expense claim is approved, refused, or needs manager review by applying three Finance rules in plain Python. The function must be pure—no AI calls, no file access, no database queries, no clock—so it can be tested easily and cannot be manipulated by text on a receipt.

## Functional Requirements

### FR1: Apply FIN-001 meal limit by grade
Check the claim amount against the meal limit for the employee's grade from the rules dict. A claim at or under the limit passes; a claim over the limit fails. If the grade has no known limit in the rules dict (including empty string ""), the check fails—anything not clearly fine goes to manager review, never to approval.

**Test:** `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`

### FR2: Apply FIN-003 deadline (30-day maximum age)
Parse the claim's expense_date string (YYYY-MM-DD format) to a date object and compare it with today's date. Calculate the age in days as `(today - expense_date).days`. A claim 30 days old or less passes; a claim 31 days old or more fails and is refused with decided_by "FIN-003".

**Test:** `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`

### FR3: Apply FIN-008 duplicate detection
Build a set of (normalized_vendor, expense_date) pairs from earlier_claims once at the start. Normalize vendors by stripping leading/trailing spaces and collapsing consecutive internal spaces to one space, all in lowercase. Check if the current claim's normalized vendor and date pair exists in the set. If it does, the claim is refused with decided_by "FIN-008".

**Test:** `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`

### FR4: Return the correct decision and decided_by
- If FIN-008 (duplicate) fails, return `{"decision": "refused", "decided_by": "FIN-008", ...}`
- Else if FIN-003 (deadline) fails, return `{"decision": "refused", "decided_by": "FIN-003", ...}`
- Else if all three rules pass, return `{"decision": "approved", "decided_by": "AUTO-001", ...}`
- Else (FIN-001 fails, or any other case not clearly approved), return `{"decision": "manager_review", "decided_by": "", ...}`

When a duplicate is also late, FIN-008 takes precedence as decided_by.

**Test:** `test_a_claim_that_passes_all_three_rules_is_approved`, `test_a_duplicate_wins_over_the_deadline`

### FR5: Return all three checks with details
Each check in the checks list must include:
- `rule_id`: "FIN-001", "FIN-003", or "FIN-008"
- `name`: a short description of the rule
- `checked`: a string showing what was compared (e.g., "₹2,600 against the limit of ₹2,500 for grade 3")
- `passed`: True or False

The checks list must contain all three rules in order, even if the claim fails early.

**Test:** `test_each_check_says_what_was_compared`

## Guardrails

**G1: No side effects**  
`decide_claim()` is pure: it performs no AI calls, reads no files, accesses no database, and reads no system clock. Everything it needs is passed as arguments. This makes the function easy to test and impossible to manipulate with text on a receipt.

**Enforced by:** Function signature and implementation—no imports of `genai`, file I/O modules, database clients, or `datetime.datetime.now()`.

**G2: Safe default to manager review**  
Anything that is not clearly approved or refused goes to manager review, never to automatic approval. This includes: unknown grades, grades with no limit, amounts over the limit, or any unexpected data.

**Enforced by:** Explicit checks for grade in rules dict; default case returns "manager_review".

**G3: Duplicates are always refused**  
A duplicate claim (same vendor and date) is refused, even if it also violates other rules. This prevents employees from filing the same claim twice with minor variations.

**Enforced by:** FIN-008 check runs and its failure takes precedence as decided_by over FIN-003.

## Testing

All tests are in the locked file `tests/test_module4.py`:
- Run `uv run pytest tests/test_module4.py` to verify all 13 tests pass
- Run `uv run pytest` to verify all earlier modules' tests still pass
- Run `uv run check.py` to verify code style and type checks
- End-to-end test: `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` returns "Approved automatically (AUTO-001)"
