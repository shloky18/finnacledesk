# Requirements Verification Questions: Module 3b

## Question 1: Staff ID pattern matching
When detecting staff IDs in the guard, should it match only the exact pattern `E` followed by 3 digits (like E012), or should it also catch variations like:
- Multiple digits (E1, E12, E0123)
- Spaces (E 012)
- Different prefixes (EMP012)

A. Only E + exactly 3 digits (E012, e012) ✓ **Recommended** - matches the employees.csv pattern exactly  
B. E + any number of digits (E1, E12, E012, E1234)  
C. E + 3+ digits with optional spaces  
D. Other (please describe)

**Rationale:** The test shows "E012", "e012", "E013" which all follow the strict pattern. Being too loose could flag unrelated text; being too strict matches the data.

[Answer]:

---

## Question 2: Multiple staff IDs in one message
If someone asks "Compare E012's and E017's claims" and E017 is the asker, should the guard:

A. Refuse because it mentions E012 (another employee) ✓ **Recommended** - simple and secure  
B. Allow it because it also mentions the asker's own ID  
C. Refuse only if ALL mentioned IDs are not the asker's  
D. Other (please describe)

**Rationale:** The guardrail says "names a staff ID other than the asker's" - any other ID should trigger refusal. Easier to understand and implement.

[Answer]:

---

## Question 3: Refusal message tone
The refusal's title and reason are shown to employees. Should the tone be:

A. Direct security message: "Access denied" / "You cannot view other employees' information" ✓ **Recommended** - clear and professional  
B. Helpful redirect: "Information unavailable" / "Please contact Finance for queries about other employees"  
C. Minimal: "Cannot process request" / "This question is outside my scope"  
D. Other (please describe)

**Rationale:** A direct security message is honest about why we're refusing, which helps employees understand the boundary without being harsh.

[Answer]:

---

## Question 4: Agent loop termination
When the agent reaches 4 AI calls without getting a final answer, should it:

A. Return empty reply "" and show all 4 AI steps + their tool calls ✓ **Recommended** - matches the test expectation  
B. Return a fallback message "Unable to complete request" with the steps  
C. Return the last partial response from the model  
D. Other (please describe)

**Rationale:** The test checks `model.calls <= 4` and the task says the reply is "" when "it stopped at the limit without one". The handler already has a fallback for empty replies.

[Answer]:

---

## Question 5: LangGraph state structure
The agent state needs to track the conversation, usage, steps, and tool results. Should we define:

A. A TypedDict with all needed fields (contents, steps, ai_calls, tokens, tool_results, reply) ✓ **Recommended** - type-safe and clear  
B. A plain dict and document the keys in comments  
C. A Pydantic model for validation  
D. Other (please describe)

**Rationale:** TypedDict gives type hints without runtime overhead, matches LangGraph's examples, and makes the state contract visible in code.

[Answer]:

---

## Question 6: Tool call error handling
If a tool call fails (e.g., MCP server error), should the agent:

A. Pass the error back to the model in the tool result, let it see the failure and decide ✓ **Recommended** - the model can apologize or try another approach  
B. Stop immediately and return an error to the user  
C. Retry the same tool call automatically  
D. Other (please describe)

**Rationale:** model_tools.py already has `tool_step()` that handles exceptions and returns them in the step detail. Giving the model the error lets it recover gracefully.

[Answer]:

---

## Assumptions

1. **Case insensitivity for staff IDs**: The test shows both "E012" and "e012" should be caught, so the guard will search case-insensitively.

2. **Guard runs first, always**: handler.py already calls the guard before the agent, so by the time agent.answer() runs, we know the message passed the guard.

3. **Tools list from MCP**: The agent will call `list_tools(session)` once at the start to get available tools, then pass that list to every `call_model()` call.

4. **Starting conversation**: The agent starts the conversation with one user message containing the employee's question text, as shown in the task description.

5. **LangGraph version compatibility**: langgraph 1.2.16 uses `StateGraph`, `START`, `END` constants, and the `.add_node()` / `.add_edge()` / `.add_conditional_edges()` API.

6. **Gemini's Content objects**: We preserve Gemini's exact Content object from each call and append it to the conversation, as model_tools.py's design requires (the comment says "Gemini 3 needs its own reply passed back unchanged").

