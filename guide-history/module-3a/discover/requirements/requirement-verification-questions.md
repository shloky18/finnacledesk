# Module 3a: Requirements verification questions

## Q1: Return format for claims
The tool should return claims as JSON. Should each claim be a dictionary with all columns from the CSV, or only specific fields?

**Options:**
- A. Return all columns from expense_claims.csv exactly as they are
- B. Return only selected fields (claim_id, amount, status)
- C. Transform or rename some fields for the API
- D. Other (please describe)

**Recommended:** A
**Why:** The tests check for specific fields (claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on), so all columns should be included.

[Answer]:A

## Q2: Sorting order for "newest first"
The requirement says "newest first". Which date field determines this order?

**Options:**
- A. expense_date (when the expense occurred)
- B. submitted_on (when the claim was submitted)
- C. Either is fine
- D. Other (please describe)

**Recommended:** B
**Why:** "Newest first" in a claims context typically means most recently submitted, which is submitted_on. The test with E012 expects EXP-0031 before EXP-0027, and EXP-0031 was submitted on 2026-12-02 while EXP-0027 was submitted on 2026-11-21.

[Answer]:B

## Q3: Handling unknown employee IDs
If an employee ID doesn't exist in employees.csv, what should the tool return?

**Options:**
- A. Empty list (no claims)
- B. Raise an error saying "Unknown employee"
- C. Return None
- D. Other (please describe)

**Recommended:** A
**Why:** The test `test_an_unknown_employee_gets_no_claims` expects an empty list for E999.

[Answer]:A

## Q4: Error message when asker_id is missing
When there's no asker_id in the request's _meta, the tool should raise an error. What should the message say?

**Options:**
- A. "No asker_id provided"
- B. "Missing asker information"
- C. Any message containing the word "asker" (lowercase)
- D. Other (please describe)

**Recommended:** C
**Why:** The test checks that "asker" appears in the error message (case-insensitive), so any clear message with that word will pass.

[Answer]:C

## Q5: Date format in returned claims
Should dates in the returned JSON use the same format as in the CSV, or be transformed?

**Options:**
- A. Keep CSV format exactly (YYYY-MM-DD strings)
- B. Convert to ISO 8601 with time (YYYY-MM-DDTHH:MM:SSZ)
- C. Convert to Unix timestamps
- D. Other (please describe)

**Recommended:** A
**Why:** The test `test_each_claim_has_the_described_fields` expects `claim["expense_date"] == "2026-12-07"`, which is the YYYY-MM-DD string format from the CSV.

[Answer]:A

## Q6: Input validation
The tool should take no inputs. Should we validate this with a Pydantic model, a plain class, or just check in the function?

**Options:**
- A. Use a Pydantic BaseModel with no fields (like SearchHandbookInput but empty)
- B. Use an empty dataclass
- C. No explicit model, just ensure the function signature has no parameters
- D. Other (please describe)

**Recommended:** A
**Why:** The rules explicitly say "Check that with a Pydantic model that accepts no fields", and it matches the existing pattern with SearchHandbookInput.

[Answer]:A

---

## Assumptions

1. **CSV reading:** The tool will read `data/expense_claims.csv` directly on each call, similar to how the system works. No caching is needed for this module.

2. **Path handling:** The CSV file path will be relative to the project root, using `Path(__file__).parent.parent / "data/expense_claims.csv"` or similar.

3. **Field names:** The JSON output will use the exact column names from the CSV (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on).

4. **No data transformation:** Amounts stay as numbers from the CSV; no currency formatting. Status values stay as-is (approved, pending, etc.).

5. **Logging level:** When logging the call, use `logger.info()` like the existing `search_handbook` tool does.

6. **Error handling:** If the CSV file doesn't exist or is malformed, let the exception propagate rather than catching it, since this is a development/learning environment.
