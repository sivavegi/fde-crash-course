"""Lesson 3 · Hybrid search: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Merging results: reciprocal rank fusion
# ----------------------------------------------------------------------

def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:                 # each is a list of chunk ids
        for rank, chunk_id in enumerate(ranking, start=1):
            scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)

print(rrf([["A", "B", "C"], ["C", "A", "D"]]))

# Output:
#   ['A', 'C', 'B', 'D']

# ----------------------------------------------------------------------
# Worked example: a hybrid query
# ----------------------------------------------------------------------

def search(question, user, k=20):
    allowed = user.groups
    vec_ids = vector_store.search(embed_query(question), top=100, groups=allowed)
    kw_ids  = keyword_index.search(question, top=100, groups=allowed)
    fused   = rrf([vec_ids, kw_ids])[:150]
    ranked  = reranker.rank(question, [get_text(i) for i in fused])
    return ranked[:k]

# ----------------------------------------------------------------------
# Measuring recall@20 in code
# ----------------------------------------------------------------------

tests = [{"q": "When do late fees start?", "answer_chunk": "pol-4.2-a"},
         {"q": "Who can waive fees?",      "answer_chunk": "pol-4.2.1-a"}]

def recall_at_k(tests, search, k=20):
    hits = sum(t["answer_chunk"] in search(t["q"], k=k) for t in tests)
    return hits / len(tests)

fake = lambda q, k: ["pol-4.2-a", "pol-9.1-c"]     # stand-in search
print(recall_at_k(tests, fake))

# Output:
#   0.5
