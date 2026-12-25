# Lesson 1 · Embeddings

Part of [Course 4: RAG and Enterprise Data](../README.md).


### The RAG idea

Here's RAG in four steps. A user asks a question, like what's the grace period for late fees? We retrieve the most relevant passages from the bank's documents. We add those passages to the prompt. And Claude answers using only those passages, and cites them. The hard part is step two: finding the right passages.

**Question** ("Grace period for late fees?") → **Retrieve** (find the 5 most relevant passages) → **Augment** (put them in the prompt) → **Generate** (Claude answers with citations)

### What is an embedding?

An embedding is a list of numbers, called a vector, that captures the meaning of a piece of text. Texts that mean similar things get vectors that point in similar directions. So late fee and penalty for a missed payment end up close together, even though they share almost no words. A typical embedding has about a thousand numbers.

- A list of numbers (a vector) that represents meaning
- Similar meaning → vectors point in similar directions
- "late fee" and "penalty for missed payment" land close
- Typical size: 1,024 numbers per chunk

### Creating embeddings

Anthropic doesn't make an embedding model. Its documentation recommends Voyage AI, and suggests evaluating other vendors too. You embed your document chunks once, with input type set to document. At question time, you embed the question with input type set to query. Using the right input type for each side improves the match.

```python
import voyageai
vo = voyageai.Client()          # reads VOYAGE_API_KEY

chunks = ["Late fees apply after a 15-day grace period.",
          "Escrow is reviewed once a year."]
doc_vecs = vo.embed(chunks, model="voyage-4", input_type="document").embeddings

q_vec = vo.embed(["When do late fees start?"], model="voyage-4",
                 input_type="query").embeddings[0]
```

> ("Anthropic doesn't offer embeddings; its docs recommend Voyage AI", '#38bdf8', 0)

### Cosine similarity

To compare two vectors, we use cosine similarity. It measures the angle between them. One means they point the same way, and zero means they're unrelated. To search, score the question against every chunk, and keep the highest scores. Here, the first pair points the same way, so it scores one. The second pair is at a right angle, so it scores zero.

```python
import numpy as np

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(round(cosine([1, 2, 3], [2, 4, 6]), 3))
print(round(cosine([1, 0, 0], [0, 1, 0]), 3))

scores = [cosine(q_vec, d) for d in doc_vecs]
best = int(np.argmax(scores))
```

Output:

```
1.0
0.0
```

### Where vectors live

You don't compare against every chunk by hand in production. You use a vector store. Popular options include pgvector, which adds vectors to Postgres, and Azure AI Search. Each record stores the vector, the original text, and metadata like the source document and who's allowed to see it. Vector stores use approximate nearest neighbor search, which stays fast even with millions of chunks. One warning: if you change embedding models, you have to re-embed everything, because vectors from different models don't mix.

- Vector store: pgvector (Postgres), Azure AI Search, others
- Stores vector + text + metadata (source, section, access)
- Approximate nearest-neighbor search: fast at millions of chunks
- Changing the embedding model means re-embedding everything

### Worked example: ranking chunks

Let's see retrieval in action. The question is: when do late fees start? These scores are illustrative, but the pattern is typical. The chunk about the fifteen day grace period scores highest, so it's the top result. The fee waiver chunk is related, so it scores in the middle. Escrow is a different topic, so it scores low. And branch hours are unrelated. In practice, you keep the top few chunks, and the exact numbers matter less than the order.

| Chunk | Similarity to question |
| --- | --- |
| "Late fees apply after a 15-day grace period." | 0.82  (top result) |
| "Fees are waived for active-duty members." | 0.55 |
| "Escrow is reviewed once a year." | 0.21 |
| "Branch hours are 9 to 5." | 0.08 |

### Common mistakes

Here are the most common embedding mistakes. Using one model for documents and a different one for queries. Their vectors live in different spaces, so the scores are meaningless. Using the same input type for both. Mark stored text as documents, and questions as queries. Embedding whole documents. One vector can't represent fifty pages, so embed focused chunks. Storing only the vectors. You need the original text to show Claude, and metadata to cite and filter. And trusting search without testing it on real user questions.

| Mistake | Fix |
| --- | --- |
| Mixing embedding models | one model for docs and queries |
| Same input_type for both | document vs query |
| Embedding whole documents | embed focused chunks |
| Storing only vectors | store text + metadata too |
| Trusting it untested | measure on real questions |

### Choosing an embedding model

How do you choose an embedding model? Don't pick from a leaderboard. Test two or three models on real questions from your customer, and choose the one that retrieves the right chunks most often. Many models let you choose smaller vectors, like two hundred fifty six numbers instead of a thousand. That saves storage and speeds up search, so check whether quality holds. Lighter models are cheaper and faster, which matters when you embed millions of chunks. And check the practical details: languages supported, how data is handled, and whether it can run where the customer needs it.

- Test 2–3 models on your own questions; pick by recall
- Smaller dimensions (e.g. 256) save storage; check quality
- Lighter models cut cost and latency
- Check languages, data handling and hosting options

### Back-of-the-envelope sizing

FDEs get asked how big this will be, so it helps to do quick math. A million chunks, each with a thousand twenty four numbers, stored as four byte floats, comes to about four gigabytes of vectors, before indexes and text. With two hundred fifty six dimensions, it's about one gigabyte. A rough estimate like this helps you choose infrastructure in the first meeting.

```python
chunks     = 1_000_000
dimensions = 1024
bytes_each = 4                     # float32

print(chunks * dimensions * bytes_each / 1e9, "GB of vectors")

dimensions = 256
print(chunks * dimensions * bytes_each / 1e9, "GB of vectors")
```

Output:

```
4.096 GB of vectors
1.024 GB of vectors
```

### Quick check

**Your index was built with model A. Queries are embedded with model B. What happens?**

- A. Slightly better results
- B. Scores become meaningless
- C. It's faster
- D. Nothing changes

<details><summary>Answer</summary>

**B.** Vectors from different models aren't comparable; use one model for both.

</details>
