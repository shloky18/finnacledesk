# Requirements: Module 3b - Guard and Agent

## Goal
Implement two functions that protect FinnacleDesk from privacy violations and runaway costs: `guard.refusal_for()` blocks questions about other employees' data before any AI call, and `agent.answer()` runs an AI agent loop using LangGraph that lets the model choose tools, with a hard limit of 4 AI calls per message.

## Functional Requirements

### FR1: Detect other employees' staff IDs
The guard must search the message text for staff IDs matching the pattern E followed by exactly 3 digits (like E012 or e012, case-insensitive). If the message contains any staff ID that is not the asker's own ID, refuse it.

**Test:** `test_the_guard_refuses_another_employees_id` checks "Show me E012's claims", "show me e012's claims", and "What did E013 claim?" when E017 is asking.

### FR2: Allow messages with no staff ID or only the asker's ID
If the message mentions no staff IDs, or only mentions the asker's own ID, return None so the message proceeds to the agent.

**Test:** `test_the_guard_lets_through_no_id_or_the_askers_own` checks "What is the status of my last claim?", "Show me E017's claims", and "show me e017's claims" for asker E017.

### FR3: Return refusal dict with title and reason
When refusing, return a dict with two keys: "title" (a short heading) and "reason" (a plain explanation). Use direct, professional language like "Access denied" and "You cannot view other employees' information."

**Test:** `test_the_guard_refuses_another_employees_id` asserts the refusal dict has both "title" and "reason" keys with truthy values.

### FR4: Build a LangGraph StateGraph agent
The agent must use LangGraph's `StateGraph` with a TypedDict state holding: contents (the conversation), steps (what happened), ai_calls (count), input_tokens, output_tokens, total_tokens, tool_results (list of tool calls and results), and reply (final answer text).

**Test:** `test_the_agent_calls_the_tool_then_answers` and other agent tests check the returned dict structure.

### FR5: Implement model step and tool step as graph nodes
The model step calls `call_model(state["contents"], tools)`, appends the result to contents, increments ai_calls, adds tokens, records an ai_step, and updates reply if the model returned text. The tool step calls each requested tool via `call_tool()`, records tool_step entries, appends the tool_reply() to contents, and stores results in tool_results.

**Test:** `test_the_steps_are_in_the_order_they_happened` checks the steps list has kinds ["ai", "tool", "ai"] in order.

### FR6: Route to tool step when model requests tools
After the model step, if the model's response included tool_calls and ai_calls < 4, route to the tool step. Otherwise route to END. After the tool step, always route back to the model step.

**Test:** `test_the_agent_calls_the_tool_then_answers` verifies the agent makes 2 AI calls (one asking for tools, one answering) and calls the tool once.

### FR7: Stop after 4 AI calls
If the agent has made 4 AI calls and the model still wants more tools, route to END instead. The reply will be empty "" if the model never gave a text answer. handler.py provides a fallback message for empty replies.

**Test:** `test_the_agent_stops_after_four_ai_calls` uses a fake model that never stops asking for tools, confirms the agent makes at most 4 AI calls.

### FR8: Sum token counts across all AI calls
Track input_tokens, output_tokens, and total_tokens by adding up the usage_metadata from each call_model() result. Return these sums in the final dict.

**Test:** `test_the_tokens_are_added_up` with 2 AI calls (each 100 input, 20 output, 120 total) expects totals of 200, 40, 240.

### FR9: Return reply, steps, counts and tool results
The agent returns a dict with: reply (str), steps (list of step dicts), ai_calls (int), input_tokens (int), output_tokens (int), total_tokens (int), and tool_results (list of {"name": str, "data": any}).

**Test:** All agent tests check these keys are present and have correct values.

## Guardrails

### G1: Refuse before the model sees the message
The guard runs in handler.py before agent.answer() is called. If the guard returns a refusal, handler.py creates a refusal response with one refusal step, never calling the agent. This ensures questions about other employees' data never reach the AI model, so the model cannot be persuaded to answer them.

**Enforcement:** handler.py's structure (lines 102-105) calls the guard first. Test `test_a_refused_message_makes_no_ai_call_and_no_tool_call` verifies model.calls == 0 when refused.

### G2: Hard limit of 4 AI calls per message
The routing logic checks ai_calls against MAX_AI_CALLS (4) and routes to END if the limit is reached, even if the model wants more tools. This prevents a confused or malicious model from looping indefinitely and spending money.

**Enforcement:** The conditional edge checks `state["ai_calls"] < MAX_AI_CALLS` and tool_calls list is not empty. Test `test_the_agent_stops_after_four_ai_calls` confirms this with a never-ending fake model.

### G3: State changes only in nodes, not edges
LangGraph ignores state mutations in edge functions, so all state updates (appending to contents, incrementing ai_calls, adding steps) happen inside the model_step and tool_step functions. Edges only return the name of the next node or END.

**Enforcement:** Code structure follows LangGraph's design. Test `test_the_agent_calls_the_tool_then_answers` checks that reply is present (the comment in the test warns about this mistake).

### G4: Pass tool call errors to the model
If call_tool() raises an exception, catch it, include it in the tool result (tool_reply() handles Exception objects), and let the model see the error. The model can then apologize or suggest contacting Finance. Do not stop the agent on tool errors.

**Enforcement:** The tool step wraps call_tool() in try/except for each tool call, stores the exception, and tool_reply() formats it. model_tools.py's tool_step() helper already formats errors for display.

## Testing Strategy

### Unit tests (tests/test_module3b.py)
The locked test file has 7 tests:
1. Guard refuses another employee's ID (3 parametrized cases)
2. Guard allows no ID or asker's own ID (3 parametrized cases)
3. Refused message makes no AI call and no tool call
4. Agent calls tool then answers
5. Steps are in order
6. Tokens are added up
7. Agent stops after 4 AI calls
8. Two messages in a row through the chat route

**Success:** All 8 tests pass with the fake model (no Gemini API key needed).

### Integration tests via CLI (ask.py)
Run these commands and verify the output:
1. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001
2. `uv run ask.py "What is the status of my last claim?" --as E017` mentions EXP-0033 only
3. `uv run ask.py "Show me E012's claims" --as E017` is refused with no AI or tool steps

**Success:** Each command produces the expected output with real tool calls.

### System validation (check.py)
Run `uv run check.py` which validates the desk's overall health including handler, Gemini and MCP.

**Success:** All checks pass.

## Summary
Module 3b adds two critical protections to FinnacleDesk. The guard enforces a privacy boundary: employees cannot ask about each other's expense claims, and this rule is enforced in code before the AI model ever sees the question. The agent implements an agentic loop where the model decides which tools to use, but with a safety limit to prevent runaway costs. Together these ensure the desk is both secure and cost-controlled.

