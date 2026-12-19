# Module 3a: Execution Plan

## Files to change

**1. finnacle_mcp_server/server.py**  
Add the `get_my_expense_claims` tool after the `search_handbook` tool. This is the only application file that changes.

The tool will:
- Declare an empty Pydantic input model (no fields)
- Use the `@mcp.tool()` decorator with a comprehensive docstring
- Read the asker from `ctx.request_context.meta` using `getattr()`
- Raise an error if asker_id is None
- Read and parse `data/expense_claims.csv`
- Filter to claims where employee_id equals the asker
- Sort by submitted_on descending (newest first)
- Return the claims as a JSON string

## Tests to run

**1. uv run pytest tests/test_module3a.py**  
The locked test suite covers all requirements: tool existence, isolation (E017 sees only their claims), sorting (E012's claims in newest-first order), field presence and format, zero inputs, error on missing asker, and empty list for unknown employees.

**2. uv run tools_check.py --as E017**  
Manual verification that E017 sees only EXP-0033.

**3. uv run tools_check.py --as E012**  
Manual verification that E012 sees EXP-0031 and EXP-0027 in that order.

**4. uv run check.py**  
Verify the desk still works end-to-end with all existing functionality.

## What will NOT be done

- No changes to `mcp_runtime.py`, `handler.py`, `main.py`, or the existing tests
- No caching of CSV data (read on each call)
- No new endpoints or routes
- No agent to decide when to call this tool (that's Module 3b)
- No validation that the employee_id exists in employees.csv (unknown employees just get an empty list)
- No transformation of amounts or dates (return them as they appear in the CSV)
