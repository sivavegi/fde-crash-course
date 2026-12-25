# Test

Answer each question before opening the answer.

## Question 1

Two texts have embeddings with cosine similarity close to 1. What does that mean?

- A. They have the same length
- B. They have similar meaning
- C. They share no words
- D. One is a query

<details><summary>Answer</summary>

**B.** Cosine similarity near 1 means the vectors point the same way: similar meaning.

</details>

## Question 2

A user searches for loan "L-1002". Which search is most likely to find it?

- A. Semantic search only
- B. Keyword search (BM25)
- C. Reranking only
- D. A bigger embedding model

<details><summary>Answer</summary>

**B.** Exact IDs and codes are where keyword search beats embeddings. Hybrid gets both.

</details>

## Question 3

Where should document permissions be enforced?

- A. In the system prompt
- B. In the search query, before Claude sees results
- C. After Claude answers
- D. In the UI only

<details><summary>Answer</summary>

**B.** Filter in retrieval. Claude can't leak a document it never received.

</details>

## Question 4

"What is our total past-due balance?" What's the best approach?

- A. RAG over policy documents
- B. A read-only database query or tool
- C. Ask Claude from memory
- D. Embed every loan record

<details><summary>Answer</summary>

**B.** Aggregates need exact math over all rows: SQL or a parameterized tool.

</details>

## Question 5

What does contextual retrieval add to each chunk before embedding?

- A. A summary of the whole corpus
- B. A short sentence of document context
- C. The user's question
- D. Random noise

<details><summary>Answer</summary>

**B.** Claude writes 50–100 tokens of context per chunk; prompt caching keeps it cheap.

</details>

## Question 6

You switch to a new embedding model. What must you do?

- A. Nothing
- B. Re-embed all chunks
- C. Only embed new chunks
- D. Lower the temperature

<details><summary>Answer</summary>

**B.** Vectors from different models aren't comparable, so the whole index is rebuilt.

</details>

## Notes

Time for the test. Pause the video for each question, then press play to check your answer.
