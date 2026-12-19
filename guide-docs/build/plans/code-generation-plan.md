# Code Generation Plan: Module 4 - decide_claim()

## File: claim_rules.py

### Step 1: Import datetime.date for date handling
- [x] Add `from datetime import date` import at the top (already imported, verify it's there)

### Step 2: Create helper function to normalize vendor names
- [x] Write `_normalize_vendor(vendor: str) -> str` function
- [x] Strip leading/trailing whitespace
- [x] Collapse consecutive spaces to single space using `" ".join(vendor.split())`
- [x] Convert to lowercase for case-insensitive comparison

### Step 3: Parse the expense date
- [x] Parse `claim["expense_date"]` string (YYYY-MM-DD format) to date object using `date.fromisoformat()`

### Step 4: Build duplicate detection set
- [x] Create a set of (normalized_vendor, expense_date) tuples from earlier_claims
- [x] Iterate through earlier_claims, normalize each vendor, pair with expense_date

### Step 5: Check FIN-001 (meal limit)
- [x] Get the grade from claim["grade"]
- [x] Look up grade in rules["meal_limit"] dict
- [x] If grade not found (including empty string), set passed = False
- [x] If grade found, compare claim["amount"] <= limit, set passed accordingly
- [x] Create check dict: {"rule_id": "FIN-001", "name": "Meal limit", "checked": "...", "passed": ...}
- [x] In "checked" field, show the amount, limit, and grade for clarity

### Step 6: Check FIN-003 (deadline)
- [x] Calculate age_days = (today - expense_date).days
- [x] Get max_age_days from rules["max_age_days"]
- [x] Check if age_days <= max_age_days
- [x] Create check dict: {"rule_id": "FIN-003", "name": "Submission deadline", "checked": "...", "passed": ...}
- [x] In "checked" field, show the age in days and the limit

### Step 7: Check FIN-008 (duplicate)
- [x] Normalize the current claim's vendor
- [x] Check if (normalized_vendor, expense_date) exists in the duplicate set
- [x] Set passed = False if duplicate found, True otherwise
- [x] Create check dict: {"rule_id": "FIN-008", "name": "Duplicate claim", "checked": "...", "passed": ...}
- [x] In "checked" field, describe whether a duplicate was found

### Step 8: Determine decision and decided_by
- [x] If FIN-008 failed (duplicate), return "refused" with decided_by "FIN-008"
- [x] Else if FIN-003 failed (late), return "refused" with decided_by "FIN-003"
- [x] Else if all three checks passed, return "approved" with decided_by "AUTO-001"
- [x] Else (FIN-001 failed or any other case), return "manager_review" with decided_by ""

### Step 9: Build and return result dict
- [x] Return {"decision": decision, "decided_by": decided_by, "checks": [check1, check2, check3]}
- [x] Ensure checks are in order: FIN-001, FIN-003, FIN-008

## Verification

After implementation:
- [ ] Run `uv run pytest tests/test_module4.py` - all 13 tests must pass
- [ ] Run `uv run pytest` - all earlier tests must still pass
- [ ] Run `uv run check.py` - code quality checks must pass
- [ ] Run end-to-end test with RC-14.png receipt - must approve automatically
