"""Lesson 1 · Embeddings: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Creating embeddings
# ----------------------------------------------------------------------

import voyageai
vo = voyageai.Client()          # reads VOYAGE_API_KEY

chunks = ["Late fees apply after a 15-day grace period.",
          "Escrow is reviewed once a year."]
doc_vecs = vo.embed(chunks, model="voyage-4", input_type="document").embeddings

q_vec = vo.embed(["When do late fees start?"], model="voyage-4",
                 input_type="query").embeddings[0]

# ----------------------------------------------------------------------
# Cosine similarity
# ----------------------------------------------------------------------

import numpy as np

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(round(cosine([1, 2, 3], [2, 4, 6]), 3))
print(round(cosine([1, 0, 0], [0, 1, 0]), 3))

scores = [cosine(q_vec, d) for d in doc_vecs]
best = int(np.argmax(scores))

# Output:
#   1.0
#   0.0

# ----------------------------------------------------------------------
# Back-of-the-envelope sizing
# ----------------------------------------------------------------------

chunks     = 1_000_000
dimensions = 1024
bytes_each = 4                     # float32

print(chunks * dimensions * bytes_each / 1e9, "GB of vectors")

dimensions = 256
print(chunks * dimensions * bytes_each / 1e9, "GB of vectors")

# Output:
#   4.096 GB of vectors
#   1.024 GB of vectors
