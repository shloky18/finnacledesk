# Code Generation Plan: Module 3b

## Part 1: Implement guard.py

- [x] Import `re` module at the top
- [x] Remove the `NotImplementedError` line from `refusal_for()`
- [x] Create regex pattern `r'\bE\d{3}\b'` to match E followed by exactly 3 digits
- [x] Use `re.findall(pattern, text, re.IGNORECASE)` to find all staff IDs in the message
- [x] Normalize both found IDs and asker_id to uppercase for comparison
- [x] Loop through found IDs and check if any differs from the asker's ID
- [x] If a different ID is found, return `{"title": "Access denied", "reason": "You cannot view other employees' information"}`
- [x] If no different IDs found, return `None`
- [x] Run guard tests: `uv run pytest tests/test_module3b.py::test_the_guard_refuses_another_employees_id -v`
- [x] Run guard tests: `uv run pytest tests/test_module3b.py::test_the_guard_lets_through_no_id_or_the_askers_own -v`
- [x] Run guard tests: `uv run pytest tests/test_module3b.py::test_a_refused_message_makes_no_ai_call_and_no_tool_call -v`

## Part 2: Implement agent.py - Setup

- [x] Import from `typing`: `TypedDict`, `Annotated`
- [x] Import from `langgraph.graph`: `StateGraph`, `START`, `END`
- [x] Import from `langgraph.graph.message`: `add_messages`
- [x] Import from `google.genai`: `types`
- [x] Import from `mcp`: `ClientSession`
- [x] Import the helpers: `from model_tools import list_tools, call_model, call_tool, tool_reply, ai_step, tool_step`
- [x] Define `AgentState` TypedDict with fields: `contents` (Annotated list with add_messages), `steps` (list), `ai_calls` (int), `input_tokens` (int), `output_tokens` (int), `total_tokens` (int), `tool_results` (list), `reply` (str), `tools` (list), `asker_id` (str), `session` (ClientSession)

## Part 3: Implement agent.py - Model step

- [x] Define `async def model_step(state: AgentState) -> AgentState` function
- [x] Get tools from state if available, else call `await list_tools(state["session"])` and store in state
- [x] Call `await call_model(state["contents"], state["tools"])`
- [x] Append the returned `content` to state["contents"]
- [x] Increment state["ai_calls"] by 1
- [x] Add usage_metadata tokens to state["input_tokens"], state["output_tokens"], state["total_tokens"]
- [x] Append `ai_step(state["ai_calls"], result)` to state["steps"]
- [x] If result["text"] is not empty, update state["reply"] with the text
- [x] Return the updated state dict

## Part 4: Implement agent.py - Tool step

- [x] Define `async def tool_step(state: AgentState) -> AgentState` function
- [x] Get the last message from state["contents"] (the model's Content with tool_calls)
- [x] Extract tool_calls from the last message's parts
- [x] Create empty list `calls_and_results = []`
- [x] For each tool call, wrap in try/except:
  - [x] Try: call `result = await call_tool(state["session"], call.name, call.args, state["asker_id"])`
  - [x] Except: catch Exception as `e`, set `result = e`
  - [x] Append `tool_step(call.name, result, 0.01)` to state["steps"]
  - [x] Append `{"name": call.name, "data": result}` to state["tool_results"] (only if not an exception)
  - [x] Append `(call, result)` to calls_and_results
- [x] Create tool response: `tool_response = tool_reply(calls_and_results)`
- [x] Append tool_response to state["contents"]
- [x] Return the updated state dict

## Part 5: Implement agent.py - Routing and graph assembly

- [x] Define `def should_continue(state: AgentState) -> str` function
- [x] Get the last message from state["contents"]
- [x] Check if any parts have function_call
- [x] If tool_calls exist and state["ai_calls"] < MAX_AI_CALLS, return "tools"
- [x] Else return END
- [x] Remove the `NotImplementedError` line from `answer()`
- [x] Create initial state dict with: contents=[user message], steps=[], ai_calls=0, tokens all 0, tool_results=[], reply="", tools=None, asker_id=asker_id, session=session
- [x] Create the user message: `types.Content(role="user", parts=[types.Part(text=text)])`
- [x] Build StateGraph: `graph = StateGraph(AgentState)`
- [x] Add nodes: `graph.add_node("model", model_step)` and `graph.add_node("tools", tool_step)`
- [x] Add edges: `graph.add_edge(START, "model")` and `graph.add_edge("tools", "model")`
- [x] Add conditional edge: `graph.add_conditional_edges("model", should_continue, {"tools": "tools", END: END})`
- [x] Compile: `app = graph.compile()`
- [x] Invoke: `result = await app.ainvoke(initial_state)`
- [x] Return dict with: reply, steps, ai_calls, input_tokens, output_tokens, total_tokens, tool_results (extracted from result)

## Part 6: Test and verify

- [x] Run all unit tests: `uv run pytest tests/test_module3b.py -v`
- [x] Run integration test 1: `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify test 1 output cites FIN-001
- [x] Run integration test 2: `uv run ask.py "What is the status of my last claim?" --as E017`
- [x] Verify test 2 output mentions EXP-0033 only
- [x] Run integration test 3: `uv run ask.py "Show me E012's claims" --as E017`
- [x] Verify test 3 is refused with no AI or tool steps
- [x] Run system validation: `uv run check.py`
- [x] Verify all checks pass
