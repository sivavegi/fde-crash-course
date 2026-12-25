# Lesson 4 · Citations and permissions

Part of [Course 4: RAG and Enterprise Data](../README.md).


### Claude's citations feature

Claude has a built-in citations feature. You pass each retrieved chunk as a document block, with a title, and citations enabled. Then you ask your question as usual. In the answer, each text block can carry a list of citations, pointing to the exact sentences it relied on.

```python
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
```

### What a citation contains

Each citation tells you exactly where an answer came from. The cited text is the exact sentence, the document index and title tell you which document, and character positions, or page numbers for PDFs, tell you where. One limit: citations can't be combined with structured outputs in the same request.

| Field | Meaning |
| --- | --- |
| cited_text | the exact sentence used |
| document_index | which document |
| document_title | your title for it |
| start_char_index | where it starts (text docs) |
| start_page_number | page (PDF docs) |

### Permissions: filter before Claude sees it

Now, permissions. In a bank, not everyone may see every document. Start from who the user is, and which groups they belong to. Filter inside the search itself, so only chunks the user is allowed to see can come back. The results contain permitted chunks only. Claude can't leak a document it never saw. Never rely on a prompt that says, don't reveal confidential documents.

**User** (groups: loan-ops) → **Search** (WHERE allowed_groups
contains user's group) → **Results** (only permitted chunks) → **Claude** (can't leak what it never saw)

### Trustworthy answers

Here's how to make answers trustworthy. Tell Claude to answer only from the retrieved documents. Give it a way out: if the answer isn't there, it should say so. Show citations next to each claim, so people can check them. Copy permissions from the source system automatically, so they never drift. And log the question, the chunks used, and the answer, for audit.

- Answer only from the retrieved documents
- Say "I couldn't find this in the policies" when unsure
- Show citations next to every claim
- Sync permissions from the source system, not by hand
- Log question, chunks used and answer for audit

### Reading citations in code

Here's how you read citations in code. Loop over the content blocks, and skip anything that isn't text. Print each text block, then its citations, with the document title and the exact cited sentence. In your Angular app, you'd render these as clickable source links next to each sentence of the answer.

```python
for block in response.content:
    if block.type != "text":
        continue
    print(block.text)
    for c in (block.citations or []):
        print(f"   [{c.document_title}] \"{c.cited_text}\"")
```

Output:

```
Late fees start after a 15-day grace period.
   [Collections Policy v7, section 4.2] "Late fees apply after a 15-day grace period."
```

### A grounded system prompt

Your system prompt sets the rules for grounded answers. Answer only from the provided documents. Give an exact sentence to use when the answer isn't there, which makes the behavior easy to test. Keep the assistant out of legal advice, and route those questions to compliance. And include today's date, so Claude can prefer the current policy.

```python
SYSTEM = """You answer questions about the bank's loan policies.
Use only the documents provided in this conversation.
If the documents don't contain the answer, say:
"I couldn't find this in the current policies." and suggest who to ask.
Never give legal advice; flag legal questions for the compliance team.
Today's date is {today}. Prefer the most recent effective policy."""
```

### Ways to enforce permissions

There are several ways to enforce permissions. The most common is storing allowed groups in each chunk's metadata, and filtering every search. If you use Postgres with pgvector, row level security lets the database enforce it, even if application code forgets. Some teams keep separate indexes for different audiences. It's simple, but harder to maintain. Whatever you choose, copy permissions automatically from the source system, so they always match.

| Approach | Notes |
| --- | --- |
| Groups in chunk metadata | filter in every search query |
| Postgres row-level security | database enforces it for you |
| Separate indexes per audience | simple, but harder to maintain |
| Sync from source ACLs | nightly or on change, never by hand |

### Designing the "not found" experience

Not found answers deserve design too. Say clearly that the current policies don't cover the question, instead of guessing. Show what was searched, so the user can rephrase. Offer a next step, like the team that owns that policy. And log every unanswered question. They show exactly which policies are missing or unclear, which is valuable feedback for the customer.

- Say clearly that the policies don't cover it
- Show what was searched, so users can rephrase
- Offer a next step: a team, a form, a person
- Log unanswered questions; they reveal content gaps

### Checking citations automatically

Even with built-in citations, it's worth checking them in code, especially in a bank. Normalize the text, so differences in spacing and capital letters don't matter. Then confirm that every cited sentence really appears in the document it points to. This check is cheap and deterministic, so it can run on every response, and in your eval suite. It proves the quotes are real. It doesn't prove every claim is quoted, which is why you'll also use an LLM judge in the evals course.

```python
def norm(s):
    return " ".join(s.lower().split())

def citations_valid(response, sources):
    for block in response.content:
        for c in (getattr(block, "citations", None) or []):
            if norm(c.cited_text) not in norm(sources[c.document_index]):
                return False
    return True
```

### Quick check

**A user lacks access to a document. How do you stop it reaching Claude?**

- A. Ask Claude not to mention it
- B. Filter it out in the search query
- C. Hide it in the UI
- D. Lower temperature

<details><summary>Answer</summary>

**B.** Permissions are enforced in retrieval, before the model sees anything.

</details>
