# Requirements: Module 1 - The Gemini Call

## Goal
Implement `call_gemini(message_text, system_instruction)` in `gemini_client.py` to send questions to Google's Gemini AI model and return answers with accurate token usage. The function must handle failures gracefully by retrying up to 3 times, and must report real token counts for cost tracking in LangSmith.

## Functional Requirements

### FR1: Call Gemini API
The function must call Google's Gemini API using:
- `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` to create an authenticated client
- `client.models.generate_content()` with:
  - `model=MODEL_NAME` (the given constant "gemini-3.5-flash-lite")
  - `contents=message_text` (the user's question)
  - `config=types.GenerateContentConfig(system_instruction=system_instruction)` (the desk's persona)

**Test:** `test_it_sends_the_question_and_the_instruction` verifies the correct API call structure.

### FR2: Return answer text
Extract the answer text from the response and return it in a dict with key `reply`.
- If the response has text, return it as-is
- If the response has no text or empty text, return empty string ""

**Test:** `test_it_returns_the_answer` checks that the reply field contains Gemini's response text.

### FR3: Return real token counts
Read token usage from the response's `usage_metadata` and return it in the dict with key `usage_metadata` containing:
- `input_tokens`: from `prompt_token_count`
- `output_tokens`: from `candidates_token_count`
- `total_tokens`: from `total_token_count`

Never estimate or invent these numbers - they determine LangSmith cost tracking.

**Test:** `test_it_returns_the_real_token_counts` validates that exact counts are read from the response, not fabricated.

### FR4: Return call duration
Measure the total time from start to finish (including all retry waits) and return it in seconds in the dict with key `duration`.

**Test:** `test_it_reports_how_long_the_call_took` checks that duration is a number >= 0.

### FR5: Retry on failures
If the API call fails with any exception, retry with exponential backoff:
- Maximum 3 attempts total (not 3 retries - the first call counts as attempt 1)
- Wait time grows exponentially: 1 second, 2 seconds, 4 seconds (using tenacity's `wait_exponential(multiplier=1, min=1, max=4)`)
- Apply retry to all exceptions from `generate_content()`

**Test:** `test_a_failure_is_retried` verifies that one failure leads to a second attempt that succeeds.

### FR6: Raise error after exhausting retries
If all 3 attempts fail, raise `GeminiAPIError` with the message: "Gemini API unavailable after 3 attempts"

**Test:** `test_it_gives_up_after_three_attempts` confirms exactly 3 attempts are made before raising the error.

### FR7: Log retry attempts
Use the existing logger to record retry attempts at DEBUG level for troubleshooting without cluttering production logs.

**Test:** Manual verification during development (not in automated tests).

## Guardrails

### G1: API key security
The API key must NEVER be:
- Printed to console or logs
- Written to any file
- Included in error messages or tracebacks

The key is read from environment variable `GEMINI_API_KEY` only, which is loaded from `.env` by the module's `load_dotenv()` call.

**Enforcement:** Code reads key only via `os.getenv()`. The finish checklist includes a grep command that searches staged files for key patterns.

### G2: Preserve given code
These parts of `gemini_client.py` must remain unchanged:
- All imports
- `MODEL_NAME` constant
- `GeminiAPIError` class
- `@traceable` decorator line above `call_gemini()`
- Function signature and docstring

Only the function body (currently `raise NotImplementedError(...)`) is replaced.

**Enforcement:** Code review during execution plan and code generation stages.

### G3: Use specified library versions
Library versions in `pyproject.toml` must not change. The pinned versions are:
- `pytest==9.2.0`
- Other dependencies (fastapi, google-genai, langsmith, tenacity, etc.) use their current specifications

**Enforcement:** No changes to `pyproject.toml` during this module.

## Testing Strategy

### Unit tests (tests/test_module1.py)
The locked test file has 7 tests using a fake Gemini client:
1. Answer text is returned
2. Real token counts are returned (not invented)
3. Question and instruction are sent correctly
4. Call duration is reported
5. Failures are retried
6. Function gives up after 3 attempts
7. Live test (skipped unless RUN_LIVE=1)

**Success:** All 7 tests pass, with the live test skipped.

### Integration test via CLI (ask.py)
Run `uv run ask.py "What is FinnacleDesk?" --as E012` and verify:
- A reply is printed
- The usage section shows input_tokens, output_tokens, total_tokens all > 0

**Success:** The CLI prints a JSON response with non-zero token counts.

### System validation (check.py)
Run `uv run check.py` which validates:
- Environment variables are set
- Chat page loads
- Employees endpoint works
- Chat endpoint returns reply, steps, usage
- Gemini API responds
- LangSmith tracing is configured
- Handler function returns a reply

**Success:** All 7 checks print "PASS".

## Summary
This module implements one function - `call_gemini()` - that connects FinnacleDesk to Google's Gemini AI. It must call the API correctly, retry on failures, return real token counts for cost tracking, and protect the API key. When complete, the help desk will be able to answer employee questions reliably while tracking usage costs.

**Word count:** ~850 words
