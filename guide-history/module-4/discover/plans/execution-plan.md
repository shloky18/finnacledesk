# Execution Plan: Module 4 - decide_claim()

## Files to change

### 1. `claim_rules.py` (modify)
Replace the `NotImplementedError` stub in `decide_claim()` with the implementation:

1. Parse the expense_date string to a datetime.date object
2. Build a set of (normalized_vendor, expense_date) pairs from earlier_claims for duplicate detection
3. Check FIN-001: Look up the grade in rules["meal_limit"]; if found, compare claim amount ≤ limit
4. Check FIN-003: Calculate age as (today - expense_date).days and compare ≤ 30
5. Check FIN-008: Normalize the claim's vendor and check if (normalized_vendor, expense_date) is in the set
6. Build the checks list with all three rules showing what was checked and whether each passed
7. Return the decision dict based on which rules failed: duplicate wins over deadline; deadline wins over meal limit; all pass = approved; meal limit or unknown grade = manager review

**Vendor normalization:** Strip leading/trailing spaces, collapse consecutive internal spaces to single space, convert to lowercase.

## Tests to run

1. **Module 4 tests:** `uv run pytest tests/test_module4.py` (13 tests, all locked, no changes)
2. **All tests:** `uv run pytest` (verify earlier modules still pass)
3. **Code quality:** `uv run check.py` (style, types, security)
4. **End-to-end:** `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` (expect "Approved automatically (AUTO-001)")

## What I will not do

- Change `tests/test_module4.py` (locked test file)
- Change any other files (`claim_decision.py`, `receipt_reader.py`, etc. are given and working)
- Add AI calls, file access, database queries, or system clock calls to `decide_claim()`
- Create user stories (this module's prompt does not ask for them)
- Build extra features beyond the three rules

## Notes

This is a one-file change with one function implementation. The function is pure Python with no external dependencies beyond datetime.date for date parsing and comparison. All logic is deterministic and testable with the provided test cases.
