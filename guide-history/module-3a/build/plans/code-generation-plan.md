# Module 3a: Code Generation Plan

## Steps

- [x] **Step 1:** Create the empty Pydantic input model `GetMyExpenseClaimsInput(BaseModel)` with no fields, following the pattern of `SearchHandbookInput` but with an empty class body (just `pass`).

- [x] **Step 2:** Write the tool function `get_my_expense_claims` with the `@mcp.tool()` decorator, taking only `ctx: Context` as a parameter (no other parameters).

- [x] **Step 3:** Write the docstring describing what the tool returns: "Get the expense claims of the employee who is asking. Takes no input. Returns a JSON list of claims, newest first by submission date. Each claim has: claim_id (string), employee_id (string), expense_date (YYYY-MM-DD string), vendor (string), category (string), amount (number in rupees), status (string), decided_by (string or empty), submitted_on (YYYY-MM-DD string)."

- [x] **Step 4:** Read the asker_id from the context with `asker_id = getattr(ctx.request_context.meta, "asker_id", None)`. Log the call with `logger.info("get_my_expense_claims called by %s", asker_id)`.

- [x] **Step 5:** Check if asker_id is None. If so, raise `ValueError("No asker information available")`.

- [x] **Step 6:** Build the path to the CSV file using `Path(__file__).parent.parent / "data" / "expense_claims.csv"`.

- [x] **Step 7:** Read the CSV file with Python's csv.DictReader. Parse each row into a dictionary. Convert the amount field from string to float or int.

- [x] **Step 8:** Filter the claims to only those where `claim["employee_id"] == asker_id`.

- [x] **Step 9:** Sort the filtered claims by `claim["submitted_on"]` in descending order (newest first).

- [x] **Step 10:** Return the sorted list as a JSON string using `json.dumps(claims, ensure_ascii=False)`.

- [x] **Step 11:** Run `uv run pytest tests/test_module3a.py` and verify all tests pass.

- [x] **Step 12:** Run `uv run tools_check.py --as E017` and verify it shows only EXP-0033.

- [x] **Step 13:** Run `uv run tools_check.py --as E012` and verify it shows EXP-0031 and EXP-0027 in that order.

- [x] **Step 14:** Run `uv run check.py` and verify all checks pass.
