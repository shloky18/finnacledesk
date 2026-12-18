# Code Generation Plan - Module 1: The Gemini Call

## Overview
Implement the body of `call_gemini()` in `gemini_client.py` by replacing the `NotImplementedError` with working code that calls Google's Gemini API with retry logic and returns the answer with token counts.

## Implementation Steps

### Step 1: Set up timing and retry wrapper
- [x] Record start time using `time.time()` before any API call attempts
- [x] Create an inner function that will be decorated with retry logic
- [x] Apply `@retry` decorator from tenacity with:
  - `stop=stop_after_attempt(3)` - maximum 3 attempts total
  - `wait=wait_exponential(multiplier=1, min=1, max=4)` - wait 1s, 2s, 4s between retries
  - `reraise=True` - let the last exception bubble up if all attempts fail

**Why:** We need to measure total time including retries, so we start the timer outside the retry wrapper. The retry decorator handles the exponential backoff automatically.

### Step 2: Implement the API call inside the retry wrapper
- [x] Create Gemini client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Build the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] Add debug logging before the call: `logger.debug(f"Calling Gemini API (attempt will retry on failure)")`
- [x] Return the response object

**Why:** This is the core API call that follows the exact pattern specified in the task rules. Debug logging helps troubleshoot retry behavior without cluttering production logs.

### Step 3: Call the retry wrapper and handle exceptions
- [x] Call the inner retry-wrapped function to get the response
- [x] Wrap this in try/except to catch all exceptions after retries are exhausted
- [x] In the except block, log the error at ERROR level
- [x] Raise `GeminiAPIError("Gemini API unavailable after 3 attempts")`

**Why:** When all 3 attempts fail, tenacity will raise the last exception. We catch it, log it, and raise our custom error that handler.py knows how to turn into a friendly message.

### Step 4: Extract the reply text
- [x] Get the text from response: `reply_text = getattr(response, 'text', '')`
- [x] Use `getattr` with empty string default to handle missing or empty text gracefully

**Why:** `getattr` with a default is safer than direct attribute access and matches the requirement to return "" if there's no text.

### Step 5: Extract token counts from usage_metadata
- [x] Get the usage_metadata object from response
- [x] Read `prompt_token_count` → `input_tokens`
- [x] Read `candidates_token_count` → `output_tokens`
- [x] Read `total_token_count` → `total_tokens`
- [x] Build the usage_metadata dict with these three keys

**Why:** These exact field names are what LangSmith expects for cost calculation. The @traceable decorator reads this dict from our return value.

### Step 6: Calculate duration
- [x] Record end time using `time.time()`
- [x] Calculate duration: `duration = end_time - start_time`

**Why:** Duration includes all retry waits, giving the caller the total time they had to wait.

### Step 7: Build and return the result dict
- [x] Create dict with three keys:
  - `reply`: the extracted reply text
  - `usage_metadata`: the token counts dict
  - `duration`: the calculated duration in seconds
- [x] Return this dict

**Why:** This is the contract specified in the docstring - these exact keys with these exact values.

## Code Structure
```
def call_gemini(message_text: str, system_instruction: str) -> dict:
    start_time = time.time()
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(...), reraise=True)
    def _call_with_retry():
        logger.debug(...)
        client = genai.Client(...)
        config = types.GenerateContentConfig(...)
        response = client.models.generate_content(...)
        return response
    
    try:
        response = _call_with_retry()
    except Exception as e:
        logger.error(...)
        raise GeminiAPIError("Gemini API unavailable after 3 attempts")
    
    reply_text = getattr(response, 'text', '')
    
    usage = response.usage_metadata
    usage_metadata = {
        "input_tokens": usage.prompt_token_count,
        "output_tokens": usage.candidates_token_count,
        "total_tokens": usage.total_token_count
    }
    
    end_time = time.time()
    duration = end_time - start_time
    
    return {
        "reply": reply_text,
        "usage_metadata": usage_metadata,
        "duration": duration
    }
```

## Validation After Implementation
1. Run `uv run pytest tests/test_module1.py` - expect all tests to pass
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - expect reply with token counts
3. Run `uv run check.py` - expect all 7 checks to pass

## Notes
- All needed imports are already at the top of the file (time, genai, types, tenacity decorators)
- The logger is already configured and available as `logger`
- The `@traceable` decorator above the function stays unchanged - it reads our returned dict
- No changes to function signature, docstring, or any other part of the file
