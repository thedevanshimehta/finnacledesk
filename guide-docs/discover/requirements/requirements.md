# Requirements - Module 2: RAG over the Handbook

## Goal

Enable FinnacleDesk to answer Finance policy questions using the company handbook instead of Gemini's general knowledge. The desk must show only real sources: rule IDs that the search actually found, never made-up rule IDs like FIN-099 that Gemini might hallucinate.

## Functional Requirements

### FR1: Split the handbook into searchable rules
**What:** Parse the handbook into individual rules, one passage per rule, each with its rule ID, title, text content, and a full_content field for embedding.

**How:** The `split_into_rules()` function in `build_index.py` uses the given `RULE_ID_PATTERN` regex to find headings like `### **FIN-001 Meals**`. Each rule's text runs from the end of its heading to the start of the next heading (or end of file). Leading and trailing whitespace is stripped from the text.

**Test:** The handbook splits into exactly 12 rules. Each rule has a unique ID matching `[A-Z]+-\d{3}`, a title, and text. FIN-001's text contains "2,500" (the meal limit) but not "FIN-003" (the next rule's ID).

### FR2: Find the most relevant handbook passages for a question
**What:** Search the handbook using semantic similarity (embeddings and cosine distance) to find the TOP_K most relevant passages, ranked best first, each with a relevance score from 0 (completely unrelated) to 1 (identical meaning).

**How:** The `search()` function in `handbook_search.py` uses `embed_question()` to convert the question to a vector, queries the ChromaDB collection with cosine distance metric, and calculates each passage's score as `max(0, min(1, 1 - cosine_distance))`. Results include rule_id, title, text, source (from metadata), and score.

**Test:** A question about claim deadlines finds FIN-003 as the top result with a score above 0.99 (using the fake embedder in tests). All scores are between 0 and 1, and passages are sorted best-first.

### FR3: Filter citations to only real rule IDs
**What:** Return only the rule IDs that both (1) the reply mentions AND (2) the search actually found, in the order the reply first mentions them, with no duplicates.

**How:** The `found_rule_ids()` function in `handbook_search.py` uses the `RULE_ID` regex pattern (`\b[A-Z]+-\d{3}\b`) to extract all rule IDs from the reply, then filters to keep only IDs present in the passages list, preserving first-mention order and removing duplicates.

**Test:** When the reply says "Per FIN-099 and FIN-001, meals are covered (FIN-001)" and the search found FIN-001 and FIN-003, the function returns `["FIN-001"]` only. FIN-099 (made-up) is excluded, and FIN-001 appears once despite being mentioned twice.

## Guardrails

### G1: Never show a hallucinated rule ID as a source
**Risk:** Gemini might invent plausible-looking rule IDs (e.g., FIN-099) that don't exist in the handbook. Showing these as sources would mislead users and undermine trust.

**Enforcement:** The `found_rule_ids()` function acts as a filter: it only returns IDs that exist in the passages the search found. `handler.py` builds the citations list from these filtered IDs, so a made-up ID can never reach the UI.

**Test:** When asked "What does rule FIN-099 say?", the desk's response shows no citation for FIN-099, even if Gemini mentions it in the reply text.

### G2: Preserve the handbook's exact content in search results
**Risk:** Altering rule text during parsing or retrieval could change the meaning of Finance policies.

**Enforcement:** `split_into_rules()` only strips leading/trailing whitespace; all internal formatting (line breaks, lists, indentation) is preserved exactly. The text field in search results comes directly from ChromaDB metadata, unchanged.

**Test:** FIN-001's text in search results contains the original bulleted list with Grade 1/2/3 limits formatted exactly as in the handbook markdown.

### G3: Keep API keys secure
**Risk:** Exposing the Gemini API key would allow unauthorized use and potential billing fraud.

**Enforcement:** The key stays in `.env` and is never logged, printed to console, or included in search results. The staged-files key check runs before every commit.

**Test:** `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` prints nothing (no key patterns in staged files).

