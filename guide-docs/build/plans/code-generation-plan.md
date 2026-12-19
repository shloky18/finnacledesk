# Code Generation Plan - Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] Convert matches to list to access by index
- [x] Loop through matches with enumeration to get current and next positions
- [x] For each match, extract `rule_id` from group(1) and `title` from group(2)
- [x] Get text slice from `match.end()` to next match's `match.start()` (or end of text for last rule)
- [x] Strip leading/trailing whitespace from text
- [x] Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- [x] Append dict with `rule_id`, `title`, `text`, `full_content` to results list
- [x] Return the results list

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get query embedding vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Query collection with `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
- [x] Extract results from query response (ids, distances, metadatas)
- [x] Loop through results to build passage dicts
- [x] For each result, calculate `score = max(0.0, min(1.0, 1.0 - distance))`
- [x] Build dict with metadata fields (`rule_id`, `title`, `text`, `source`) plus `score`
- [x] Return list of passage dicts

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Build set of rule IDs from passages list for fast lookup
- [x] Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in reply
- [x] Initialize empty result list and seen set
- [x] Loop through found IDs in order
- [x] For each ID, check if it's in passages set and not in seen set
- [x] If both conditions true, add to result list and seen set
- [x] Return result list

## Step 4: Run tests and verify
- [x] Run `uv run pytest tests/test_module2.py -v` to check all tests pass
- [x] Run `uv run build_index.py` to verify index builds with 12 rules
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` to test real query
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012` to test hallucination filtering
- [x] Run `uv run check.py` to verify code quality

## Step 5: Create test report
- [x] Document test results with actual output quotes
- [x] Confirm all success criteria met
- [x] List any issues found and resolved
