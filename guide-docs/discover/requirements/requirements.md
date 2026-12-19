# Module 3a: Requirements

## Goal
Add a tool to the MCP server that returns an employee's own expense claims and nothing more. The model can call this tool, but it cannot choose whose claims to fetch: the system decides that.

## Functional Requirements

**FR1: Return only the asker's claims**  
The tool returns expense claims where employee_id matches the asker, newest first by submitted_on date. Each claim includes all CSV columns: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on.  
*Test:* Call as E017; verify the result contains only EXP-0033. Call as E012; verify the result contains EXP-0031 and EXP-0027 in that order.

**FR2: Take no input from the model**  
The tool accepts zero parameters. A Pydantic model with no fields enforces this.  
*Test:* Check the tool's inputSchema; verify properties is empty or missing.

**FR3: Read the asker from request metadata**  
The tool reads `asker_id` from `ctx.request_context.meta` using `getattr()`. If asker_id is missing, raise an error containing the word "asker".  
*Test:* Call the tool with no meta; verify it fails with "asker" in the error message.

**FR4: Return empty list for unknown employees**  
If the asker_id doesn't match any claim's employee_id, return an empty JSON list.  
*Test:* Call as E999; verify the result is [].

**FR5: Preserve CSV data formats**  
Dates stay as YYYY-MM-DD strings. Amounts stay as numbers. All field names match the CSV columns exactly.  
*Test:* Check one claim; verify expense_date equals "2026-12-07" as a string.

**FR6: Return JSON**  
The tool returns a JSON string (a list of claim dictionaries), not Python objects.  
*Test:* Parse the tool's return value with json.loads(); verify it's a list.

## Guardrails

**GR1: The model cannot name an employee (enforced by zero-parameter design)**  
The tool signature includes no employee_id parameter. The Pydantic input model accepts no fields. The model writes tool arguments from the schema, so it has no mechanism to specify an employee. The test suite checks that the inputSchema has no properties.

**GR2: The asker comes from the system, not the model (enforced by meta-only reading)**  
The code reads asker_id only from `ctx.request_context.meta`, which the desk sets in `mcp_runtime.py` before calling MCP. The model never sees or writes the meta. The test suite calls the tool through the same runtime the desk uses, proving the meta path works.

**GR3: No cross-employee data leaks (enforced by filtering on asker_id)**  
The code filters the CSV rows to `employee_id == asker_id` before returning. The test suite calls as E017 and verifies no E012 claims appear, and vice versa.

**GR4: No silent failures when asker is missing (enforced by explicit check and error)**  
If `getattr(ctx.request_context.meta, "asker_id", None)` returns None, the tool raises an error immediately, before reading the CSV. The test suite calls with no meta and verifies the tool fails with a clear message.
