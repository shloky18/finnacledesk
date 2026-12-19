# G.U.I.D.E. State: Module 3b

**Current stage:** Complete  
**Stages completed:** Start, Requirements, Execution plan, Code generation plan, Code and test run, Finish

## Module complete

Module 3b is complete and committed (bc9ca0f). The two deliverables work:

1. **guard.py**: Detects staff IDs with regex `\bE\d{3}\b` and refuses if any ID other than the asker's is found, before any AI call.

2. **agent.py**: LangGraph StateGraph with model_node (calls Gemini with tools), tool_node (executes requested tools), and routing that enforces MAX_AI_CALLS=4.

All tests pass: 12 unit tests, 3 integration tests (handbook search cites FIN-001, claims query mentions EXP-0033, refusal blocks other employee data), and 8/8 system checks.
