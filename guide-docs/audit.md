# Audit Trail: Module 3b

## Start, 2026-12-19T12:47:16Z
**Student said:**
```
<session_context>
Only the last <session_context> block is current; it remains current until a later block supersedes it.
The current model is Claude Sonnet 4.5.
</session_context>

<role>

Act as a careful Python engineer pairing with me. I am a student learning how AI agents work, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. In part 3a I added the MCP tool `get_my_expense_claims`; the MCP server also has `search_handbook` from Module 2.

In this part the desk gets an agent: a small loop in which the AI model decides which tool to call, the desk calls it, and the model answers from what the tool returned. Two guardrails matter, and both must be enforced in code, because a prompt can be talked out of a rule and code cannot:

- a question about another employee's claims is refused before any AI call, so nothing about it ever reaches the model;

- the agent stops after 4 AI calls for one message, so a confused model can't loop and spend money.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `mcp_runtime.py`: runs one message's work with a fresh MCP connection, in its own event loop. Call it as `handler.py` already does; don't open connections yourself.

- `model_tools.py`: `list_tools(session)` lists the MCP server's tools; `call_model(contents, tools)` makes one traced Gemini call that can request tools, and returns Gemini's own reply to keep in the conversation; `call_tool(session, name, arguments, asker_id)` calls an MCP tool with the asker in `_meta`; `tool_reply()` turns tool results into Gemini's next message; `ai_step()` and `tool_step()` make the "What I did" lines.

- `handler.py`: already calls `guard.refusal_for(text, asker_id)` first, then `agent.answer(session, text, asker_id)`. You fill those two functions.

- `tests/test_module3b.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill the two empty functions:

1. `guard.refusal_for(text, asker_id)`: if the message names a staff ID other than the asker's (for example E012 or e012), return a refusal with a title and a reason; otherwise return None.

2. `agent.answer(session, text, asker_id)`: a LangGraph `StateGraph` with a model step, a tool step, and an edge that sends the work back to the model after a tool call, or ends it after the answer or after 4 AI calls.

</task>

<rules>

- Change state only inside the steps (nodes). An edge only chooses where to go next: LangGraph ignores any state an edge changes, which leaves the reply empty.

- Return the answer with the steps in the order they happened: each AI call and each tool call.

- Use the versions pinned in `pyproject.toml`: `langgraph` 1.2.16. If you think a version is wrong, check PyPI rather than your memory.

- Keep it to these two functions. Conversation memory, questions back to the user and a YAML allow-list are in the full build that your facilitator shows; they are not part of this module.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module3b.py` passes, including two messages in a row through the chat page's route.

2. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001.

3. `uv run ask.py "What is the status of my last claim?" --as E017` mentions EXP-0033 only.

4. `uv run ask.py "Show me E012's claims" --as E017` is refused, and its steps show no AI call and no tool call.

5. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the guard and the agent; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Read existing code from earlier modules (handler.py, mcp_runtime.py, model_tools.py, guard.py, agent.py, tests). Created guide-docs structure and guide-state.md.
**Decision:** Starting Module 3b - Requirements stage next.

## Requirements, 2026-12-19T12:55:27Z
**Student said:** "approved"
**Done:** Wrote requirements.md covering the guard's staff ID detection (FR1-FR3) and the agent's LangGraph loop (FR4-FR9), with guardrails G1-G4 for privacy and cost control. Verified against checklist: all 4 requirements items covered.
**Decision:** Requirements approved - proceeding to execution plan.

## Execution plan, 2026-12-19T12:56:27Z
**Student said:** "approved"
**Done:** Wrote execution-plan.md with two files to change (guard.py, agent.py), tests to run, and what we won't build (conversation memory, questions back, allow-list). Verified against checklist: all 3 execution plan items covered.
**Decision:** Execution plan approved - proceeding to code generation plan.

## Code generation plan, 2026-12-19T12:58:10Z
**Student said:** "approved"
**Done:** Wrote code-generation-plan.md with 51 checkboxes in 6 parts: guard implementation (12 steps), agent setup (8 steps), model step (9 steps), tool step (11 steps), routing and graph assembly (11 steps). Verified against checklist: all 4 code generation items covered.
**Decision:** Code generation plan approved - starting implementation.

## Code and test run, 2026-12-19T15:19:19Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 3b: the guard and the agent\"."
**Done:** Implemented guard.py with regex staff ID detection (FR1-FR3). Implemented agent.py with LangGraph StateGraph, model_node, tool_node, and routing (FR4-FR9). Fixed naming collision and state structure. All 12 unit tests passed, 3 integration tests passed (FIN-001 cited, EXP-0033 mentioned, refusal with no AI/tool calls), and check.py 8/8 passed. Wrote test-report.md. All checklist items verified.
**Decision:** Code and test run complete - proceeding to Finish.

## Finish, 2026-12-19T15:20:13Z
**Student said:** (continuing after code and test approval)
**Done:** Updated guide-state.md to Finish stage. Staged all files with `git add -A`. Ran key check `git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` which found no keys (correct result). Reviewed 16 staged files: agent.py, guard.py, guide-docs files, test outputs. Committed with message "Module 3b: the guard and the agent" (commit bc9ca0f).
**Decision:** Module 3b complete. The guard blocks questions about other employees' data before any AI call. The agent runs a LangGraph loop where the model chooses tools, with a 4-call maximum enforced in code.
