# Execution Plan - Module 1: The Gemini Call

## Overview
This module implements one function: `call_gemini()` in `gemini_client.py`. All other files remain unchanged as they are given and working. The implementation involves replacing the `NotImplementedError` with working code that calls Gemini with retry logic.

## Files to Change

### 1. `gemini_client.py` - MODIFY
**What changes:** Replace the function body of `call_gemini()` (currently just raises `NotImplementedError`)

**What stays the same:**
- All imports at the top
- `MODEL_NAME = "gemini-3.5-flash-lite"`
- `GeminiAPIError` class definition
- The `@traceable` decorator line
- Function signature: `def call_gemini(message_text: str, system_instruction: str) -> dict:`
- The docstring

**New code will:**
1. Create a Gemini client with the API key from environment
2. Set up retry decorator using tenacity
3. Measure total duration (start time before retries, end time after success/failure)
4. Call `generate_content()` with the model, message, and system instruction
5. Extract reply text (or empty string if none)
6. Extract token counts from `usage_metadata`
7. Return dict with `reply`, `usage_metadata`, and `duration`
8. If all 3 attempts fail, raise `GeminiAPIError`

## Files That Will NOT Change
- `handler.py` - already calls `call_gemini()` correctly
- `main.py` - the FastAPI server
- `ask.py` - the CLI tool
- `check.py` - the validation script
- `ui/` directory - the chat page frontend
- `tests/test_module1.py` - locked test file
- `pyproject.toml` - library versions stay as-is
- `.env` - API keys stay in environment

## Tests to Run

### 1. Unit tests
```bash
uv run pytest tests/test_module1.py
```
**Expected:** All 7 tests pass, with `test_live_gemini_answers` skipped (marked as `@pytest.mark.live`)

**What this validates:**
- Answer text is returned
- Real token counts are returned (not fabricated)
- Question and instruction are sent to Gemini
- Duration is reported
- Failures trigger retries
- Function gives up after 3 attempts
- (Live test skipped - only runs with RUN_LIVE=1)

### 2. CLI integration test
```bash
uv run ask.py "What is FinnacleDesk?" --as E012
```
**Expected:** JSON output with:
- `reply` field containing Gemini's answer
- `usage` section with `input_tokens`, `output_tokens`, `total_tokens` all > 0
- `steps` showing "Asked Gemini"

**What this validates:** Real Gemini API works end-to-end through the handler

### 3. Full system validation
```bash
uv run check.py
```
**Expected:** All 7 checks print "PASS":
1. Environment Settings
2. Chat Page (GET /)
3. Employees Endpoint (GET /api/employees)
4. Chat Endpoint (POST /api/chat)
5. Gemini API
6. LangSmith Tracing
7. Handler Function

**What this validates:** All components work together, including the new Gemini call

## What We Will NOT Do
- Change any files besides `gemini_client.py`
- Modify the test file `tests/test_module1.py`
- Add error handling beyond retry logic (handler.py already catches `GeminiAPIError`)
- Add conversation history support (that's Module 3)
- Add image support (handler.py already rejects images)
- Change library versions in `pyproject.toml`
- Add new dependencies
- Create additional test files (the locked tests are sufficient)
- Modify the `@traceable` decorator or its parameters

## Work Units

**Unit 1: Implement `call_gemini()` function**
- Write the function body with Gemini API call, retry logic, token extraction, and duration measurement
- Run all three test suites (unit, CLI, check.py)
- Verify all tests pass

This is a single unit of work because the function is small and all parts work together (you can't test retries without the API call, can't return tokens without extracting them, etc.).

## Implementation Order
1. Implement the core API call structure
2. Add retry logic with tenacity decorators
3. Add duration measurement
4. Extract and return reply, tokens, and duration
5. Add error handling for exhausted retries
6. Add debug logging for retry attempts
7. Run tests and verify

## Success Criteria
- `uv run pytest tests/test_module1.py` shows all tests passed
- `uv run ask.py "What is FinnacleDesk?" --as E012` returns a reply with token counts > 0
- `uv run check.py` shows 7/7 PASS
