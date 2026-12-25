"""Lesson 4 · Citations and permissions: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Claude's citations feature
# ----------------------------------------------------------------------

content = [
  {"type": "document",
   "source": {"type": "text",
              "media_type": "text/plain",
              "data": chunk_text},
   "title": "Collections Policy v7, section 4.2",
   "citations": {"enabled": True}},
  {"type": "text", "text": "When do late fees start?"},
]
messages = [{"role": "user", "content": content}]
response = client.messages.create(model=MODEL, max_tokens=1024, messages=messages)

# ----------------------------------------------------------------------
# Reading citations in code
# ----------------------------------------------------------------------

for block in response.content:
    if block.type != "text":
        continue
    print(block.text)
    for c in (block.citations or []):
        print(f"   [{c.document_title}] \"{c.cited_text}\"")

# Output:
#   Late fees start after a 15-day grace period.
#      [Collections Policy v7, section 4.2] "Late fees apply after a 15-day grace period."

# ----------------------------------------------------------------------
# A grounded system prompt
# ----------------------------------------------------------------------

SYSTEM = """You answer questions about the bank's loan policies.
Use only the documents provided in this conversation.
If the documents don't contain the answer, say:
"I couldn't find this in the current policies." and suggest who to ask.
Never give legal advice; flag legal questions for the compliance team.
Today's date is {today}. Prefer the most recent effective policy."""

# ----------------------------------------------------------------------
# Checking citations automatically
# ----------------------------------------------------------------------

def norm(s):
    return " ".join(s.lower().split())

def citations_valid(response, sources):
    for block in response.content:
        for c in (getattr(block, "citations", None) or []):
            if norm(c.cited_text) not in norm(sources[c.document_index]):
                return False
    return True
