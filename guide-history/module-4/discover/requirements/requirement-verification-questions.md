# Requirements Verification Questions: Module 4

## Questions

### Q1: When comparing vendors for duplicates, how should we normalize spaces?
The docstring says "ignoring capitals and extra spaces" and the test shows "Cafe  Aroma " (with trailing space and double space) should match "CAFE AROMA". Should we:

A. Strip leading/trailing spaces, then collapse all internal consecutive spaces to one space **(Recommended)**  
B. Remove all spaces completely  
C. Only strip leading/trailing spaces  
D. Other (please describe)

**Why A:** The test shows double internal spaces and trailing spaces should be ignored, so collapsing consecutive spaces handles both internal and edge cases consistently.

[Answer]:

---

### Q2: If the grade field is an empty string, should that go to manager review?
The docstring says "or no limit known for the grade" goes to manager review, and the test `test_no_known_limit_for_the_grade_goes_to_the_manager` passes `grade=""`.

A. Yes, empty string means no limit known, so manager review **(Recommended)**  
B. No, empty string should be treated differently  
C. Other (please describe)

**Why A:** The test explicitly checks this case and the docstring covers it.

[Answer]:

---

### Q3: For FIN-008 duplicate detection, if a claim has the same vendor but a different date, is it a duplicate?
The test `test_same_vendor_on_another_day_is_not_a_duplicate` says no. So we only refuse if **both** vendor AND date match?

A. Yes, both vendor and date must match for it to be a duplicate **(Recommended)**  
B. Only vendor matters  
C. Other (please describe)

**Why A:** The test explicitly confirms this, and the handbook says "the same vendor and date".

[Answer]:

---

### Q4: When a claim fails multiple rules, which decided_by value should be returned?
The test `test_a_duplicate_wins_over_the_deadline` shows a duplicate that is also late should return `decided_by == "FIN-008"`. Should we:

A. Return the first rule that fails in order: FIN-001, then FIN-003, then FIN-008 **(Recommended)**  
B. Prioritize duplicates (FIN-008) over all others  
C. Other (please describe)

**Why A:** The docstring says "in this order", but we need to verify: does "first fail wins" or does the test imply FIN-008 has priority?

[Answer]:

---

### Q5: For the age calculation in FIN-003, what counts as "30 days old"?
The tests show `expense_date="2026-11-09"` with `today=2026-12-09` passes (exactly 30 days), and `expense_date="2026-11-08"` fails (31 days). Should we:

A. Calculate `(today - expense_date).days` and pass if ≤ 30 **(Recommended)**  
B. Use a different calculation  
C. Other (please describe)

**Why A:** The simple day difference matches the test cases exactly.

[Answer]:

---

### Q6: In the checks list, what format should the "checked" field use?
Each check needs a "checked" string showing what was compared. Should we:

A. Use a natural English sentence like "₹2,600 against the limit of ₹2,500 for grade 3" **(Recommended)**  
B. Use a simple format like "2600 > 2500"  
C. Follow a specific format you'll provide  
D. Other (please describe)

**Why A:** The test `test_each_check_says_what_was_compared` only requires that `check["checked"]` exists and is truthy, so clear English helps the student understand what happened.

[Answer]:

---

## Assumptions

1. **The expense_date in the claim dict is a string in YYYY-MM-DD format**, which we'll parse to a date object for comparison.

2. **The earlier_claims list items only have "vendor" and "expense_date" fields** (as shown in the test), so we don't need to handle other fields.

3. **The rules dict structure is exactly `{"meal_limit": {"1": 1500.0, ...}, "max_age_days": 30}`** as shown in the test.

4. **The claim's grade field is a string** like "1", "2", "3", or "" (empty string).

5. **We should return all three checks in the checks list**, even if the claim fails early, so the student can see all the rule evaluations.

6. **The order of precedence for refusal is**: check all three rules, but if FIN-008 (duplicate) fails, it takes precedence as decided_by over FIN-003 (deadline); otherwise the first failure decides.

Please fill in your answers above, and I'll write the requirements document.
