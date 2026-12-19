# Requirements - Module 2: RAG over the Handbook

## Goal

Replace Gemini's general knowledge with handbook-based answers. When an employee asks a Finance question, the desk searches the handbook for relevant rules, passes them to Gemini as context, and shows only the rules that the search actually found as sources. This makes answers verifiable: a finance team member can check that every cited rule was truly retrieved from the handbook, and made-up rule IDs like FIN-099 never appear as sources.

## Functional Requirements

### FR1: Split handbook into searchable rules
The handbook must be parsed into 12 individual rule passages. Each passage contains:
- `rule_id`: The rule identifier (e.g., FIN-001)
- `title`: The rule title (e.g., "Meals")
- `text`: The rule's content, from the end of its heading to the start of the next heading, with leading and trailing whitespace stripped
- `full_content`: The text that gets embedded, formatted as `"{rule_id} {title}\n\n{text}"`

**Test:** `test_the_handbook_splits_into_its_12_rules()` checks that 12 rules are extracted, each with a valid ID. `test_each_rule_has_its_id_title_and_text()` verifies FIN-001 contains "2,500" but not "FIN-003", proving rules don't swallow each other.

### FR2: Search by semantic similarity
When given a question, the system must find the TOP_K (5) most relevant handbook passages using embeddings and cosine similarity. Each result includes the passage's metadata (rule_id, title, text, source) plus a similarity score from 0 to 1, where 1 means nearly identical meaning and 0 means unrelated. The score is calculated as `1 - cosine_distance`, clamped to [0, 1] to handle floating-point edge cases. Results are sorted best-match first.

**Test:** `test_the_closest_rule_comes_first()` verifies that a fake question vector [0.05, 1.0, 0.0] retrieves FIN-003 (vector [0, 1, 0]) first with score > 0.99. `test_passages_are_best_first_with_all_their_fields()` confirms descending score order and presence of all required fields.

### FR3: Filter citations to verified rules only
After Gemini generates a reply citing rule IDs, we must extract only the IDs that the search actually found. If the reply mentions FIN-001, FIN-003, and FIN-099, but the search only found FIN-001 and FIN-003, we return `["FIN-001", "FIN-003"]` in the order the reply first mentions them (duplicates removed). Made-up IDs like FIN-099 are silently dropped.

Rule IDs are matched case-sensitively using the pattern `\b[A-Z]+-\d{3}\b`. If passages is empty (no search results), return an empty list.

**Test:** `test_only_rule_ids_the_search_found_are_kept()` checks that FIN-099 is filtered out when passages contain only FIN-001 and FIN-003. `test_a_made_up_rule_is_never_shown_as_a_source()` runs the full handler flow and verifies that only FIN-001 appears in citations, not the made-up FIN-099.

## Guardrails

**G1: No hallucinated sources**  
The system must never show a rule ID as a source unless it was in the search results. This prevents the finance team from wasting time looking up non-existent rules.  
**Enforcement:** `found_rule_ids()` filters the reply's citations against the passages list. The handler uses this filtered list to build the citations section shown to the user.

**G2: Preserve given code**  
The download, cleaning, embedding, and storing logic in `build_index.py` must not change. The `open_collection()` and `embed_question()` helpers in `handbook_search.py` are given and must be used as-is. `handler.py`, `main.py`, `ui/`, and `tests/test_module2.py` are locked.  
**Enforcement:** Only `split_into_rules()`, `search()`, and `found_rule_ids()` are modified. Code review confirms no other files changed.

**G3: Keys remain secure**  
The `.env` file containing GEMINI_API_KEY must never be opened, printed, or committed.  
**Enforcement:** At Finish stage, run key check on staged files: `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` must find nothing.

## How Requirements Will Be Tested

1. **Unit tests pass:** `uv run pytest tests/test_module2.py` completes with all tests passing (live test skipped). This validates FR1, FR2, FR3, and G1.

2. **Index builds correctly:** `uv run build_index.py` completes and prints "Rules indexed: 12", confirming FR1.

3. **Real query works:** `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001 (and possibly other meal-related rules), and the citations section lists only rules that appear in the reply, confirming FR2 and FR3.

4. **Hallucinated IDs blocked:** `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099, since it doesn't exist in the handbook, confirming G1.

5. **Code quality:** `uv run check.py` passes all checks, ensuring code meets project standards.
