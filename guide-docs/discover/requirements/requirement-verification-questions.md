# Requirements Verification Questions - Module 2

## Question 1: Rule text boundaries
When extracting a rule's text, what happens with blank lines between rules?

A. Keep all blank lines exactly as they appear  
B. Strip leading and trailing whitespace, keeping internal blank lines  
**C. Strip leading and trailing whitespace only (Recommended)**  
D. Other (please describe)

**Why C:** The tests check that "FIN-003" is not in FIN-001's text, meaning each rule stops cleanly at the next heading. Stripping outer whitespace makes the text clean without losing structure inside the rule.

[Answer]:C

---

## Question 2: Score clamping for edge cases
If Chroma returns a cosine distance outside [0, 1] due to numerical precision, how should we handle the score?

A. Let it be negative or above 1 as returned  
B. Raise an error  
**C. Clamp to [0, 1] range (Recommended)**  
D. Other (please describe)

**Why C:** The tests assert `0.0 <= s <= 1.0`, and cosine distance should theoretically be in [0, 2], but we want scores in [0, 1]. Clamping handles any floating-point edge cases gracefully.

[Answer]:C

---

## Question 3: Rule ID matching in found_rule_ids()
When scanning the reply for rule IDs, should we match them case-sensitively?

A. Case-insensitive (fin-001 matches)  
**B. Case-sensitive only (Recommended)**  
C. Accept both but normalize to uppercase  
D. Other (please describe)

**Why B:** The pattern `RULE_ID` regex is `\b[A-Z]+-\d{3}\b`, which is uppercase only. Gemini should cite rules in the correct format (FIN-001), and we match exactly what appears.

[Answer]:B

---

## Question 4: Duplicate rule IDs in reply
If the reply mentions FIN-001 multiple times, should it appear once or multiple times in the returned list?

**A. Once, in order of first mention (Recommended)**  
B. Multiple times for each mention  
C. Once, in order of highest score from passages  
D. Other (please describe)

**Why A:** The docstring says "in the order the reply first names them", which implies each ID appears once at its first position. The handler uses this to build citations without duplicates.

[Answer]:A

---

## Question 5: Empty search results
If the handbook search returns no passages (empty index or Chroma failure), what should `found_rule_ids()` return?

**A. Empty list (Recommended)**  
B. All rule IDs mentioned in the reply  
C. Raise an error  
D. Other (please describe)

**Why A:** If passages is empty, no rule IDs were found by search, so we return an empty list. The handler already handles the case when passages is empty by not adding citations.

[Answer]:A

---

## Question 6: Rule content format for embedding
The `full_content` field should be formatted as `"{rule_id} {title}\n\n{text}"`. Should there be exactly two newlines between title and text?

**A. Exactly two newlines (Recommended)**  
B. One newline  
C. No newlines (space only)  
D. Other (please describe)

**Why A:** The test checks `meals["full_content"].startswith("FIN-001 Meals")`, suggesting the format is "ID Title" on the first line, then the text. Two newlines (one blank line) is a standard Markdown paragraph separator.

[Answer]:A

---

## Assumptions

1. **The handbook structure is stable:** Each rule starts with `### **[ID] [Title]**` and runs until the next heading or end of document.

2. **Chroma query returns results in order:** The `query()` method with `n_results=TOP_K` returns passages sorted by distance (closest first).

3. **All rules have unique IDs:** No two rules share the same ID, so we can use rule_id as the unique identifier in Chroma.

4. **The RULE_ID_PATTERN is complete:** The pattern `r'### \*\*([A-Z]+-\d{3}) (.+?)\*\*'` matches all rule headings after cleaning.

5. **Passages metadata contains all required fields:** Each passage from Chroma has metadata with rule_id, title, text, and source.

6. **The embedder is deterministic:** For the same input text, `embed_question()` and `embed_passages()` return consistent vectors (important for testing).
