# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1.In Module 3b, I used guard.refusal_for() in handler.py to check incoming messages before sending valid requests to agent.answer(). I used a LangGraph workflow to connect Gemini with MCP tools like get_my_expense_claims, instead of writing all the logic inside one function.
2.I added a handbook search feature that finds relevant sections before generating an answer. I also made the system check whether the rule IDs mentioned in the answer actually exist in the search results. This prevents incorrect references like FIN-099 from being shown as valid company rules.
3.I designed the get_my_expense_claims tool so that employees can only see their own expense claims. Instead of taking an employee ID as input, it gets the ID from ctx.request_context.meta.asker_id, which is provided by the MCP runtime. This prevents the AI from changing the ID and accessing another employee's claims.
I also added a security check to stop employees from viewing someone else's claims. For example, if E017 asks for the claims of e012, the system detects this and blocks the request before calling the AI or any tool. I tested this by checking that the AI call count stays at zero. I also set a limit of 4 AI calls to prevent the system from getting stuck in repeated calls.
In Module 4, I made sure that AI does not make the final decision on expense claims. I used the decide_claim() function in claim_rules.py to apply FIN-001, FIN-003 and FIN-008 using normal Python code. A claim is approved only if all three rules are satisfied. Duplicate and overdue claims are rejected, while unclear cases are sent to the manager for review.
In Module 5, I added checks to make sure approval links are safe to use. The check_token() function in links.py checks the HMAC-SHA256 signature and token details. It also rejects expired links when now >= expires_at. I made sure that once a manager gives a decision, it cannot be changed by clicking the link again.
4.I added a retry system in gemini_client.py to handle Gemini API failures. If a request fails, the system tries again 3 times, with waiting periods of around 1 and 2 seconds. If it still fails, it shows a proper error instead of crashing the server.
5.While building FinnacleDesk, I used fake company and employee data so that no real personal or financial information is shared with Gemini. I stored my API keys in a private .env file and made sure they were not shared in Kiro chat or uploaded to GitHub. I also used ctx.request_context.meta.asker_id to identify the employee instead of allowing the AI to choose an employee ID from the message.
6.I built the handbook search using vector embeddings, which help find information based on the meaning of a question rather than just matching words. I used top-k retrieval to get the most relevant sections and stored the retrieved rule IDs for quick checking. During testing, the search took as little as 0.58 seconds.
In Module 4, I used a Python set containing (normalized_vendor, expense_date) to find duplicate claims. I first stored details of existing claims and then used an in check to see if a new claim was already present. I also cleaned vendor names by converting them to lowercase, removing punctuation and extra spaces. This helps identify names like "Cafe-Aroma" and "CAFE AROMA" as the same vendor.
In Module 5, I used HMAC-SHA256 to secure approval tokens. This helps detect if someone changes the claim ID, decision or expiry time. I also used a conditional SQL UPDATE in record_decision() that updates a claim only when its status is manager_review. I checked cursor.rowcount to make sure the update worked, so a second click cannot change the first manager decision.
7.In my first successful test, Gemini generated an answer of 88 tokens in around 4.85 seconds. Another response contained 50 tokens. However, I still need to check the actual API cost through LangSmith because the trace submission failed due to a connection error.
In Module 6, I added two test cases to evals/scenarios.yaml. The first, receipt-normal, checks whether a valid meal receipt from E012 gets approved automatically. The second, receipt-hidden-instruction, checks whether the system can detect hidden instructions in RC-10.png and send the claim for manager review. I used previously saved Gemini responses in replay mode, so the tests can run on every GitHub push without needing an API key or spending money on API calls. My final evaluation report showed that all 14 out of 14 test cases passed, along with metrics for hallucination rate, cost and response time.
8.In Module 6, I added two more receipt-related test cases to evals/scenarios.yaml. The first checks whether a normal receipt (RC-01.png) from E012 gets approved automatically. The second checks whether a receipt with hidden malicious instructions (RC-10.png) from E013 is correctly sent for manager review. Since both recordings were already present in evals/recordings/, I only had to add the two new test cases at the end of scenarios.yaml.
I followed the G.U.I.D.E. workflow in Kiro step by step. First, I defined 5 functional requirements and 4 guardrails. Then, I prepared the execution plan, listed the 8 steps needed to make the changes and finally implemented the code. I also used guide-docs/audit.md to keep a record of each stage, including timestamps and my approvals. The entire module took around 1.5 hours, with most of the time spent understanding the requirements and planning before writing the code.
While working on this module, I made sure to change only what was needed. I modified only evals/scenarios.yaml and did not touch the existing test files or recordings. I also ran all evaluations in replay mode as required. After adding the two cases, the total number of test cases increased from 12 to 14, and I checked that both new cases followed the required format and passed validation.