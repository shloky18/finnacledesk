# Execution Plan: Module 3b

## Files to change

### 1. guard.py
**What:** Implement `refusal_for(text, asker_id)` to detect staff IDs in the message text and refuse if any ID other than the asker's is found.

**Why:** This enforces the privacy guardrail in code before the AI model sees the message, so employees cannot ask about each other's claims.

**How:**
- Use regex `r'\bE\d{3}\b'` with `re.IGNORECASE` to find all staff IDs (E followed by exactly 3 digits, case-insensitive)
- Compare each found ID against the asker_id (case-insensitive)
- If any ID doesn't match the asker's, return `{"title": "Access denied", "reason": "You cannot view other employees' information"}`
- Otherwise return None

**Tests affected:** `test_the_guard_refuses_another_employees_id`, `test_the_guard_lets_through_no_id_or_the_askers_own`, `test_a_refused_message_makes_no_ai_call_and_no_tool_call`

---

### 2. agent.py
**What:** Implement `answer(session, text, asker_id)` as a LangGraph StateGraph with a model step, a tool step, and routing edges.

**Why:** This creates the agentic loop where the AI model decides which tools to call, up to 4 AI calls maximum, preventing runaway costs.

**How:**
- Define a TypedDict state with: contents (list of Content), steps (list), ai_calls (int), input_tokens (int), output_tokens (int), total_tokens (int), tool_results (list), reply (str)
- Create a StateGraph with this state type
- Add `model_step` node: calls `list_tools()` once if ai_calls==0, then `call_model()`, appends result to contents, increments ai_calls, adds tokens, records ai_step, updates reply
- Add `tool_step` node: for each tool_call, calls `call_tool()` (catching exceptions), records tool_step, appends tool_reply() to contents, stores results
- Add conditional edge from model_step: if tool_calls and ai_calls < MAX_AI_CALLS go to tool_step, else END
- Add edge from tool_step back to model_step
- Set START -> model_step
- Compile and invoke with initial state

**Tests affected:** All remaining tests in test_module3b.py

---

## Tests to run

### Unit tests
`uv run pytest tests/test_module3b.py` - all 8 tests must pass with the fake model.

### Integration tests
1. `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001 from handbook
2. `uv run ask.py "What is the status of my last claim?" --as E017` - should mention EXP-0033 only
3. `uv run ask.py "Show me E012's claims" --as E017` - should be refused with no AI or tool steps

### System validation
`uv run check.py` - all checks must pass.

---

## What we will not do

- **Conversation memory:** Keeping past messages in the conversation is in the full build; this module starts each message fresh
- **Questions back to the user:** The agent answers from tools or says to contact Finance; it doesn't ask clarifying questions
- **YAML allow-list:** The full build has a configurable list of allowed topics; this module doesn't filter by topic
- **Custom test file:** The locked tests are sufficient; we won't add extra tests unless we find a gap

---

## Order of work

1. Implement guard.py's refusal_for() function
2. Test the guard with its 3 unit tests
3. Implement agent.py's answer() function with LangGraph
4. Test the agent with its 5 unit tests plus the chat route test
5. Run the 3 integration tests via ask.py
6. Run check.py
7. Verify all checklist items and proceed to code generation plan

This keeps the work in two clear units: the simple guard first (easy to verify), then the more complex agent.
