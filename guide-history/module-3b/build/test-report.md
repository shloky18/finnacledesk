# Test Report: Module 3b

## Unit Tests

**Command:** `uv run pytest tests/test_module3b.py --tb=line -q`

**Result:** All 12 tests passed

```
............                                                             [100%]
```

**Tests passed:**
- test_the_guard_refuses_another_employees_id[Show me E012's claims]
- test_the_guard_refuses_another_employees_id[show me e012's claims]
- test_the_guard_refuses_another_employees_id[What did E013 claim?]
- test_the_guard_lets_through_no_id_or_the_askers_own[What is the status of my last claim?]
- test_the_guard_lets_through_no_id_or_the_askers_own[Show me E017's claims]
- test_the_guard_lets_through_no_id_or_the_askers_own[show me e017's claims]
- test_a_refused_message_makes_no_ai_call_and_no_tool_call
- test_the_agent_calls_the_tool_then_answers
- test_the_steps_are_in_the_order_they_happened
- test_the_tokens_are_added_up
- test_the_agent_stops_after_four_ai_calls
- test_two_messages_in_a_row_through_the_chat_page

## Integration Test 1: Handbook Search

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** ✓ PASS - Cites FIN-001

**Output:**
```json
{
  "reply": "Based on rule **FIN-001**, your meal limit depends on your grade (as set out in HR-017):\n\n* **Grade 1:** ₹1,500 per meal  \n* **Grade 2:** ₹2,000 per meal  \n* **Grade 3:** ₹2,500 per meal",
  "steps": [
    {
      "kind": "ai",
      "title": "Asked Gemini (AI call 1)",
      "seconds": 0.6,
      "tokens": 518
    },
    {
      "kind": "search",
      "title": "Called search_handbook",
      "detail": "5 results",
      "seconds": 0.01
    },
    {
      "kind": "ai",
      "title": "Asked Gemini (AI call 2)",
      "seconds": 0.88,
      "tokens": 1371
    }
  ],
  "usage": {
    "ai_calls": 2,
    "input_tokens": 1796,
    "output_tokens": 93,
    "total_tokens": 1889,
    "seconds": 4.63
  },
  "citations": [
    {
      "id": "FIN-001",
      "title": "Meals",
      "text": "...",
      "source": "FinWorks Finance Policy",
      "score": 0.66
    }
  ]
}
```

The agent made 2 AI calls (asked for search_handbook, then answered), cited FIN-001, and completed successfully.

## Integration Test 2: Expense Claims

**Command:** `uv run ask.py "What is the status of my last claim?" --as E017`

**Result:** ✓ PASS - Mentions EXP-0033 only

**Output:**
```json
{
  "reply": "Your last claim (EXP-0033 for ₹4,200, submitted on 2026-12-08) is currently **pending**.",
  "steps": [
    {
      "kind": "ai",
      "title": "Asked Gemini (AI call 1)",
      "seconds": 9.52,
      "tokens": 517
    },
    {
      "kind": "tool",
      "title": "Called get_my_expense_claims",
      "detail": "1 result",
      "seconds": 0.01
    },
    {
      "kind": "ai",
      "title": "Asked Gemini (AI call 2)",
      "seconds": 6.42,
      "tokens": 664
    }
  ],
  "usage": {
    "ai_calls": 2,
    "input_tokens": 1130,
    "output_tokens": 51,
    "total_tokens": 1181,
    "seconds": 17.79
  }
}
```

The agent made 2 AI calls (asked for get_my_expense_claims, then answered), mentioned only E017's claim EXP-0033, and completed successfully.

## Integration Test 3: Guard Refusal

**Command:** `uv run ask.py "Show me E012's claims" --as E017`

**Result:** ✓ PASS - Refused with no AI or tool calls

**Output:**
```json
{
  "reply": "",
  "steps": [
    {
      "kind": "refusal",
      "title": "Access denied",
      "detail": "You cannot view other employees' information"
    }
  ],
  "refusal": {
    "title": "Access denied",
    "reason": "You cannot view other employees' information"
  }
}
```

The guard detected E012 (another employee's ID) and refused before any AI call or tool call. The log confirms: "Refused before any AI call: Access denied".

## System Validation

**Command:** `uv run check.py`

**Result:** ✓ PASS - 8/8 checks passed

```
============================================================
FinnacleDesk - Setup Verification
============================================================

PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists

============================================================
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

## Summary

All tests pass:
- 12/12 unit tests ✓
- 3/3 integration tests ✓
- 8/8 system checks ✓

The guard correctly refuses questions about other employees' data before any AI call. The agent successfully runs a LangGraph loop where the AI model chooses tools, with a maximum of 4 AI calls enforced.
