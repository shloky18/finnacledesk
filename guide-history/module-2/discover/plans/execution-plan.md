# Execution Plan - Module 2

## Files to Change

### 1. `build_index.py` - `split_into_rules()` function
**What:** Parse the cleaned handbook text into 12 rule dictionaries.

**How:** 
- Use `RULE_ID_PATTERN.finditer()` to find all rule headings (e.g., "### **FIN-001 Meals**")
- For each match, extract `rule_id` (group 1) and `title` (group 2)
- Extract text from end of heading to start of next heading (or end of document)
- Strip leading/trailing whitespace from text
- Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- Return list of dicts with keys: `rule_id`, `title`, `text`, `full_content`

**Why this approach:** The regex is already defined and matches the handbook format. Using `finditer()` gives us both the match content and positions, making it easy to slice the text between consecutive headings.

### 2. `handbook_search.py` - `search()` function
**What:** Query the Chroma index and return TOP_K passages with scores.

**How:**
- Call `embed_question(question)` to get the query vector
- Call `open_collection()` to get the Chroma collection
- Use `collection.query(query_embeddings=[vector], n_results=TOP_K)` 
- For each result, calculate score as `max(0.0, min(1.0, 1 - distance))`
- Build result dicts with `rule_id`, `title`, `text`, `source` from metadata, plus `score`
- Return the list (already sorted by Chroma, best first)

**Why this approach:** Chroma's `query()` method handles the vector search and returns results sorted by distance. We just need to transform the response into our dict format and calculate scores.

### 3. `handbook_search.py` - `found_rule_ids()` function
**What:** Extract rule IDs from reply that appear in passages.

**How:**
- Build a set of rule IDs from passages for fast lookup
- Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in reply
- Filter to only IDs in the passages set
- Preserve order of first mention, removing duplicates
- Return the filtered list

**Why this approach:** A set for passages gives O(1) lookup. The regex `RULE_ID` pattern already exists. Using a seen-set while iterating preserves first-mention order and removes duplicates.

## Tests to Write

No new test files needed. All tests are already in `tests/test_module2.py`:
- `test_the_handbook_splits_into_its_12_rules()` - validates FR1
- `test_each_rule_has_its_id_title_and_text()` - validates FR1 details
- `test_the_closest_rule_comes_first()` - validates FR2 scoring
- `test_passages_are_best_first_with_all_their_fields()` - validates FR2 format
- `test_only_rule_ids_the_search_found_are_kept()` - validates FR3
- `test_a_made_up_rule_is_never_shown_as_a_source()` - validates FR3 integration
- `test_live_the_meal_question_finds_fin_001()` - validates live search (skipped by default)

## What We Will Not Do

- **Not changing given code:** `download_handbook()`, `clean_markdown()`, `embed_passages()`, `build_index()` in `build_index.py` remain unchanged. `open_collection()` and `embed_question()` in `handbook_search.py` remain unchanged. `handler.py`, `main.py`, `ui/`, and the test file remain locked.

- **Not adding features:** No caching, no advanced re-ranking, no passage chunking. Just the three functions as specified.

- **Not changing dependencies:** `chromadb==1.5.9` stays pinned as given.

## Order of Implementation

1. **First:** `split_into_rules()` - Foundation for everything else
2. **Second:** `search()` - Needs the index built by step 1
3. **Third:** `found_rule_ids()` - Needs search results from step 2 to test properly

This order matches the data flow: parse → embed & index → search → filter citations.
