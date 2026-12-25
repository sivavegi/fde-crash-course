# Build

Part of [Course 4: RAG and Enterprise Data](../README.md).

The build: a policy question and answer feature for Loan Ops Copilot, with citations.

### Architecture

Here's the architecture for this build. An ingestion job chunks the policies, adds context, and embeds each chunk. The vectors go into a vector store, with metadata for sources and permissions. A FastAPI ask endpoint runs hybrid search, filtered by the user's groups, then reranks. Claude answers with citations turned on. And the Angular UI shows the answer, with clickable sources.

**Ingest job** (chunk + context + embed) → **Vector store** (pgvector with metadata) → **FastAPI /ask** (hybrid search + rerank) → **Claude** (answers with citations) → **Angular UI** (answer + clickable sources)

### Done when...

You're done when these are all true. Every answer cites the policy, section and page. When the answer isn't in the policies, it says so instead of guessing. Users never see content outside their groups. Retrieval finds the right chunk in the top twenty for at least ninety percent of a thirty question test set. And everything is logged. That's the end of the RAG course. Great work, and see you in the Agents course!

- Answers cite policy, section and page
- Says "not found in the policies" instead of guessing
- Users never see chunks outside their groups
- Recall@20 ≥ 90% on a 30-question test set
- Every question, source and answer is logged


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
