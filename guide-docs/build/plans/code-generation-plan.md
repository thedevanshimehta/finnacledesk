# Code Generation Plan - Module 2

## Step 1: Implement split_into_rules() in build_index.py
- [x] Read the existing build_index.py to understand RULE_ID_PATTERN and function signature
- [x] Use `RULE_ID_PATTERN.finditer(text)` to find all rule headings with positions
- [x] Convert matches to list to enable indexing
- [x] Loop through matches, extracting rule_id (group 1) and title (group 2)
- [x] For each rule, calculate text boundaries: from match.end() to next match.start() (or end of text for last rule)
- [x] Extract and strip the text between boundaries
- [x] Build full_content as f"{rule_id} {title}\n\n{text}"
- [x] Construct dict with keys: rule_id, title, text, full_content
- [x] Return list of dicts

## Step 2: Implement search() in handbook_search.py
- [x] Read the existing handbook_search.py to understand imports and given functions
- [x] Call embed_question(question) to get the query vector
- [x] Call open_collection() to get the ChromaDB collection
- [x] Use collection.query(query_embeddings=[vector], n_results=TOP_K, include=["metadatas", "distances"])
- [x] Extract results: metadatas[0] (list of metadata dicts) and distances[0] (list of floats)
- [x] Loop through results, building passage dicts:
  - Extract rule_id, title, text, source from metadata
  - Calculate score as max(0, min(1, 1 - distance))
  - Build dict with all fields including score
- [x] Return list of passage dicts (already sorted best-first by ChromaDB)

## Step 3: Implement found_rule_ids() in handbook_search.py
- [x] Extract passage rule IDs into a set for O(1) lookup
- [x] Use RULE_ID.findall(reply) to find all rule IDs mentioned in reply
- [x] Filter found IDs: keep only those in the passages set
- [x] Deduplicate while preserving order (use dict.fromkeys() or manual list iteration)
- [x] Return filtered list

## Step 4: Run tests and verify
- [ ] Run `uv run pytest tests/test_module2.py -v` to check all tests pass
- [ ] Verify test output shows all 6 non-live tests passed
- [ ] Run `uv run build_index.py` and verify it ends with "Rules indexed: 12"
- [ ] Run `uv run ask.py "What is my meal limit?" --as E012` and verify FIN-001 is cited
- [ ] Run `uv run ask.py "What does rule FIN-099 say?" --as E012` and verify no FIN-099 citation
- [ ] Run `uv run check.py` and verify all checks pass

