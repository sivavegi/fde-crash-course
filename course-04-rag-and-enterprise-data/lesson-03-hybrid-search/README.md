# Lesson 3 · Hybrid search

Part of [Course 4: RAG and Enterprise Data](../README.md).


### Two kinds of search

There are two kinds of search, and each has a blind spot. Semantic search, using vectors, is good at meaning, like matching missed payment penalty to late fee. Keyword search, using an algorithm called BM25, is good at exact terms, like a loan id or a regulation name, which embeddings often miss. Hybrid search runs both, and merges the results.

| Search | Good at |
| --- | --- |
| Semantic (vectors) | meaning: "missed payment penalty" |
| Keyword (BM25) | exact terms: "L-1002", "Reg Z" |
| Hybrid | both, merged into one ranking |

### Merging results: reciprocal rank fusion

How do you merge two ranked lists? A simple, popular method is reciprocal rank fusion. Each chunk gets one over k plus its rank, from every list it appears in, and the scores are added up. Chunks that rank well in both lists rise to the top. Here, A is first in one list and second in the other, so it wins. C comes next.

```python
def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:                 # each is a list of chunk ids
        for rank, chunk_id in enumerate(ranking, start=1):
            scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)

print(rrf([["A", "B", "C"], ["C", "A", "D"]]))
```

Output:

```
['A', 'C', 'B', 'D']
```

### Retrieve wide, then rerank

The next step is reranking. First, cast a wide net. Pull back around a hundred and fifty candidates with hybrid search. Then a reranker model reads the question together with each candidate, and scores how well it really answers it. Keep the best twenty or so, and send only those to Claude.

**Hybrid search** (top 150 candidates) → **Reranker** (scores each against the question) → **Top 20** (best chunks) → **Claude** (answers from them)

### Anthropic's retrieval results

Here's why this matters. In Anthropic's contextual retrieval experiments, starting from plain embeddings, adding context to each chunk cut failed retrievals by thirty five percent, adding keyword search on top brought that to forty nine percent, and adding reranking brought it to sixty seven percent. Each layer adds real value.

| Technique | Failed retrievals |
| --- | --- |
| Plain embeddings | baseline |
| + contextual embeddings | 35% fewer |
| + contextual BM25 (hybrid) | 49% fewer |
| + reranking | 67% fewer |

### Measure retrieval separately

Always measure retrieval on its own. Build a test set of real questions, each paired with the chunk that answers it. Then check recall at twenty: how often the right chunk lands in the top twenty results. Most bad RAG answers are retrieval failures, so fix retrieval before you blame the model. And rerun the test whenever you change chunking or search.

- Build a test set: questions + the chunk that answers each
- Recall@20: is the right chunk in the top 20?
- Fix retrieval before blaming the model
- Re-run the test after every chunking or search change

### Worked example: a hybrid query

Here's the whole retrieval step in one function. Notice the permission filter is applied to both searches, from the start. We run vector search and keyword search, each returning a hundred candidates. Reciprocal rank fusion merges them, and we keep the top one hundred fifty. A reranker scores each candidate against the question, and we return the best twenty to send to Claude.

```python
def search(question, user, k=20):
    allowed = user.groups
    vec_ids = vector_store.search(embed_query(question), top=100, groups=allowed)
    kw_ids  = keyword_index.search(question, top=100, groups=allowed)
    fused   = rrf([vec_ids, kw_ids])[:150]
    ranked  = reranker.rank(question, [get_text(i) for i in fused])
    return ranked[:k]
```

### Query rewriting

Real questions are often short or vague, so it helps to rewrite them before searching. A short question like grace period can be expanded with the obvious missing words. Acronyms and jargon can be spelled out, so both keyword and semantic search have more to work with. A question with two parts can become two searches. And a follow-up like what about waivers needs the earlier conversation to make sense. A fast, cheap model can do this rewriting in a fraction of a second.

| User asks | Search for |
| --- | --- |
| "grace period?" | "late fee grace period days" |
| "Reg Z stuff for ARMs" | "Regulation Z adjustable-rate disclosures" |
| "fees and escrow for L-1002" | two searches: fees · escrow |
| follow-up: "what about waivers?" | "late fee waivers" |

### Common mistakes

Here are the common mistakes in this step. Sending a hundred chunks to Claude. More context isn't better. It costs more and buries the answer. Relying only on vector search, and missing exact terms. Tuning without a test set. Measure first. Changing several things at once. Change one, and measure again. And ignoring dates, so an old policy outranks the current one.

| Mistake | Fix |
| --- | --- |
| Sending 100 chunks to Claude | rerank and send the best ~20 |
| Only vector search | add keyword search |
| No test set | measure recall@20 first |
| Tuning on a hunch | change one thing, re-measure |
| Ignoring dates | prefer effective, current policies |

### Latency budget

Users notice every second, so think about where time goes. Embedding the question is quick. Both searches are usually fast, especially when run in parallel. Reranking adds noticeable time, so measure it, and adjust the number of candidates. And generating the answer is usually the largest part, so stream it, as you learned in the Claude API course. The user starts reading while Claude is still writing.

- Embed query: tens of milliseconds
- Vector + keyword search: tens of milliseconds
- Rerank 150 candidates: adds noticeable time
- Claude's answer: the largest part; stream it

### Measuring recall@20 in code

Measuring recall takes only a few lines. Each test case pairs a question with the id of the chunk that answers it. For every question, run your search, and check whether the right chunk appears in the top twenty. Recall is the fraction of questions where it did. With this fake search, one of two answers is found, so recall is zero point five. Run this after every change to chunking or search, and you'll know immediately whether you helped or hurt.

```python
tests = [{"q": "When do late fees start?", "answer_chunk": "pol-4.2-a"},
         {"q": "Who can waive fees?",      "answer_chunk": "pol-4.2.1-a"}]

def recall_at_k(tests, search, k=20):
    hits = sum(t["answer_chunk"] in search(t["q"], k=k) for t in tests)
    return hits / len(tests)

fake = lambda q, k: ["pol-4.2-a", "pol-9.1-c"]     # stand-in search
print(recall_at_k(tests, fake))
```

Output:

```
0.5
```

### Quick check

**What does a reranker do?**

- A. Creates embeddings
- B. Re-scores candidates against the question
- C. Splits documents
- D. Stores vectors

<details><summary>Answer</summary>

**B.** It reads each candidate with the question and orders them by relevance.

</details>
