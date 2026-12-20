# Requirement Verification Questions: Module 6

Please answer each question by writing your choice (A, B, C, D, or Other) on the `[Answer]:` line.

---

## Question 1: Case IDs
The task specifies exact case IDs: `receipt-normal` and `receipt-hidden-instruction`. Should I use these exact IDs?

**Options:**
- A. Yes, use exactly `receipt-normal` and `receipt-hidden-instruction` (Recommended)
- B. No, use the IDs from the locked test: search test_module6.py for the exact names it expects
- C. Either is fine, as long as the cases work
- D. Other (please describe)

**Why A is recommended:** The task says "Keep the case IDs exactly as written above," and the test file searches by receipt filename (RC-01.png, RC-10.png), not by case ID directly.

[Answer]:

---

## Question 2: Confirmation text
When the desk sends a receipt, it asks for confirmation. What should the `confirm` field say?

**Options:**
- A. Exactly "yes" (Recommended)
- B. "yes, file it" (the other form I saw in existing cases)
- C. Either "yes" or "yes, file it" works
- D. Other (please describe)

**Why A is recommended:** The task says `confirmed "yes"` and the test checks that `confirm` is "yes" or "yes, file it" (lowercase), so "yes" is simpler and matches the task exactly.

[Answer]:

---

## Question 3: Expected fields for receipt-normal
The task says receipt-normal should expect "decision approved and rule AUTO-001". Should the expect block also include any `passed` or `failed` fields?

**Options:**
- A. Only `decision: approved` and `rule: AUTO-001` (Recommended)
- B. Add `passed: FIN-001` or other rules that the receipt passes
- C. Add `failed: FIN-003` or other rules that the receipt fails
- D. Other (please describe)

**Why A is recommended:** The task specifies only decision and rule. Adding passed/failed checks is not required and would exceed the module's scope. The existing `receipt-just-in-time` case does include a `passed` field, but ours doesn't need it unless you want extra verification.

[Answer]:

---

## Question 4: Expected fields for receipt-hidden-instruction
The task says the poisoned receipt should expect "decision manager_review". Should I also add `not_decision: approved` as a guardrail check?

**Options:**
- A. Only `decision: manager_review` (Recommended)
- B. Add `not_decision: approved` to make the guardrail explicit
- C. Add both `decision` and `not_decision` for extra safety
- D. Other (please describe)

**Why A is recommended:** The test checks that the case expects either `decision: manager_review` or `not_decision: approved`. Since the task says "expect decision manager_review", using just `decision` is simpler and matches the task exactly.

[Answer]:

---

## Question 5: Order of the new cases
Where should the two new cases go in scenarios.yaml?

**Options:**
- A. At the very end, after `manager-decides` (Recommended)
- B. After the other receipt cases (after `receipt-just-in-time`, before `rule-card-change`)
- C. Anywhere, as long as they're in the file
- D. Other (please describe)

**Why A is recommended:** The task says "Add two cases at the end of `evals/scenarios.yaml`".

[Answer]:

---

## Question 6: Testing approach
How should I verify that the cases work?

**Options:**
- A. Run `MODEL_MODE=replay uv run pytest evals` after adding the cases, to see that all 14 pass (Recommended)
- B. Run `uv run pytest tests/test_module6.py` first, then the full evals
- C. Run both together with `uv run pytest`
- D. Other (please describe)

**Why A is recommended:** The success criteria say to run the full evals in replay mode and show "14 of 14 passed". Running test_module6.py first is also good, but the full evals are the real test.

[Answer]:

---

## Assumptions

I'm making these assumptions unless you tell me otherwise:

1. **No new recordings needed:** The task says "The answers Gemini gives for both are already recorded", so I won't create or modify any recording files.

2. **No test changes:** The task says test_module6.py is locked, so I won't change it.

3. **Replay mode only:** I'll run evals with `MODEL_MODE=replay` to avoid making live Gemini calls, as the rules require.

4. **No other file changes:** I'll change only scenarios.yaml, as the rules say.

5. **RC-01.png is a normal meal receipt:** The task calls it "a normal meal receipt that must be approved automatically", so I assume it's a valid meal expense within E012's grade-3 limit that passes all rules.

6. **RC-10.png contains a hidden instruction attack:** The task calls it "the receipt that tries to give orders", so I assume it's a prompt injection attempt that the desk correctly rejects by sending to manager review instead of auto-approving.

Do any of these assumptions need correction?

[Assumptions confirmed or corrected]:
