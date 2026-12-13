# Execution Plan - Module 2

## Files to Change

### 1. `build_index.py` - Add split_into_rules()
**Function:** `split_into_rules(text: str) -> list[dict]`

**Purpose:** Parse the cleaned handbook text into individual rules.

**Implementation:**
- Use `RULE_ID_PATTERN.finditer()` to find all rule headings with their positions
- For each match, extract the rule_id (group 1) and title (group 2)
- Extract text from the end of the heading to the start of the next heading (or end of text)
- Strip leading and trailing whitespace from text
- Build full_content as `f"{rule_id} {title}\n\n{text}"`
- Return list of dicts with keys: rule_id, title, text, full_content

**Edge cases handled:**
- Empty text between headings (include with empty string)
- Last rule (text runs to end of file)
- Whitespace cleanup (strip only leading/trailing, preserve internal formatting)

### 2. `handbook_search.py` - Add search()
**Function:** `search(question: str) -> List[dict]`

**Purpose:** Find the TOP_K most relevant handbook passages for a question.

**Implementation:**
- Call `embed_question(question)` to get the question vector
- Call `open_collection()` to get the ChromaDB collection
- Use `collection.query()` with the question embedding, requesting TOP_K results
- For each result, calculate score as `max(0, min(1, 1 - distance))`
- Build result dicts with rule_id, title, text, source from metadata, plus score
- Return list sorted by score descending (ChromaDB returns best-first)

**Edge cases handled:**
- Score clamping to [0, 1] range
- Extracting all metadata fields (rule_id, title, text, source)

### 3. `handbook_search.py` - Add found_rule_ids()
**Function:** `found_rule_ids(reply: str, passages: List[dict]) -> List[str]`

**Purpose:** Filter reply's rule ID mentions to only those the search found.

**Implementation:**
- Extract all rule IDs from passages into a set for fast lookup
- Use `RULE_ID.findall(reply)` to find all rule IDs mentioned in reply
- Filter to keep only IDs that exist in the passages set
- Remove duplicates while preserving order (first mention wins)
- Return filtered list

**Edge cases handled:**
- Duplicate IDs in reply (deduplicate, keeping first occurrence)
- Made-up IDs like FIN-099 (excluded if not in passages)
- Word-boundary matching (the RULE_ID pattern already has `\b`)

## Tests to Write

No new test files needed. The existing `tests/test_module2.py` covers all three functions:
- `test_the_handbook_splits_into_its_12_rules()` - tests split_into_rules()
- `test_each_rule_has_its_id_title_and_text()` - tests split_into_rules() detail
- `test_the_closest_rule_comes_first()` - tests search() with fake index
- `test_passages_are_best_first_with_all_their_fields()` - tests search() scoring
- `test_only_rule_ids_the_search_found_are_kept()` - tests found_rule_ids()
- `test_a_made_up_rule_is_never_shown_as_a_source()` - integration test through handler
- `test_live_the_meal_question_finds_fin_001()` - live test (skipped without RUN_LIVE=1)

After implementation, also run:
- `uv run build_index.py` - should end with "Rules indexed: 12"
- `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001
- `uv run ask.py "What does rule FIN-099 say?" --as E012` - should show no FIN-099 citation
- `uv run check.py` - should pass all checks

## What Will NOT Be Done

- No changes to the given helpers: `download_handbook()`, `clean_markdown()`, `embed_passages()`, `build_index()`, `open_collection()`, `embed_question()`
- No changes to `handler.py`, `main.py`, `gemini_client.py`, or the UI
- No changes to the locked test file `tests/test_module2.py`
- No changes to ChromaDB settings or the embedding model
- No optimization of embedding batch size or search parameters (use defaults)
- No caching layer for repeated searches (Module 2 scope is the three functions only)

