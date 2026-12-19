"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

from typing import TypedDict

from google.genai import types
from langgraph.graph import StateGraph, START, END
from mcp import ClientSession

from model_tools import list_tools, call_model, call_tool, tool_reply, ai_step, tool_step as make_tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """State for the agent graph."""
    contents: list
    steps: list
    ai_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int
    tool_results: list
    reply: str
    tools: list
    asker_id: str
    session: ClientSession


async def model_node(state: AgentState) -> dict:
    """Call the model with the current conversation and available tools."""
    # Get tools list if not already loaded
    tools = state.get("tools")
    if tools is None:
        tools = await list_tools(state["session"])
    
    # Call the model
    result = await call_model(state["contents"], tools)
    
    # Append the model's response to the conversation
    new_contents = state["contents"] + [result["content"]]
    
    # Update state
    return {
        "contents": new_contents,
        "ai_calls": state["ai_calls"] + 1,
        "input_tokens": state["input_tokens"] + result["usage_metadata"]["input_tokens"],
        "output_tokens": state["output_tokens"] + result["usage_metadata"]["output_tokens"],
        "total_tokens": state["total_tokens"] + result["usage_metadata"]["total_tokens"],
        "steps": state["steps"] + [ai_step(state["ai_calls"] + 1, result)],
        "reply": result["text"] if result["text"] else state["reply"],
        "tools": tools,
    }


async def tool_node(state: AgentState) -> dict:
    """Execute the tools the model requested."""
    # Get the last message (the model's response with tool calls)
    last_content = state["contents"][-1]
    tool_calls = [part.function_call for part in last_content.parts if part.function_call]
    
    # Execute each tool call
    calls_and_results = []
    new_steps = []
    new_tool_results = []
    
    for call in tool_calls:
        try:
            result = await call_tool(state["session"], call.name, call.args, state["asker_id"])
            new_tool_results.append({"name": call.name, "data": result})
        except Exception as e:
            result = e
        
        new_steps.append(make_tool_step(call.name, result, 0.01))
        calls_and_results.append((call, result))
    
    # Create the tool reply message for the model
    tool_response = tool_reply(calls_and_results)
    
    # Append the tool response to the conversation
    new_contents = state["contents"] + [tool_response]
    
    return {
        "contents": new_contents,
        "steps": state["steps"] + new_steps,
        "tool_results": state["tool_results"] + new_tool_results,
    }


def should_continue(state: AgentState) -> str:
    """Decide whether to continue with tools or end."""
    # Check if the last message has tool calls
    last_content = state["contents"][-1]
    has_tool_calls = any(part.function_call for part in last_content.parts)
    
    # Continue if there are tool calls and we haven't hit the limit
    if has_tool_calls and state["ai_calls"] < MAX_AI_CALLS:
        return "tools"
    else:
        return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Create initial state
    user_message = types.Content(role="user", parts=[types.Part(text=text)])
    initial_state = {
        "contents": [user_message],
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
        "reply": "",
        "tools": None,
        "asker_id": asker_id,
        "session": session,
    }
    
    # Build the graph
    graph = StateGraph(AgentState)
    graph.add_node("model", model_node)
    graph.add_node("tools", tool_node)
    
    # Add edges
    graph.add_edge(START, "model")
    graph.add_edge("tools", "model")
    graph.add_conditional_edges("model", should_continue, {"tools": "tools", END: END})
    
    # Compile and run
    app = graph.compile()
    result = await app.ainvoke(initial_state)
    
    # Return the required dict
    return {
        "reply": result["reply"],
        "steps": result["steps"],
        "ai_calls": result["ai_calls"],
        "input_tokens": result["input_tokens"],
        "output_tokens": result["output_tokens"],
        "total_tokens": result["total_tokens"],
        "tool_results": result["tool_results"],
    }
