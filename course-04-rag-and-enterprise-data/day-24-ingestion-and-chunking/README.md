# Day 24 · Ingestion and chunking

Part of [Course 4: RAG and Enterprise Data](../README.md).


### The ingestion pipeline

Before you can search, you have to ingest the documents. First, load them from wherever they live: PDFs, Word files, SharePoint. Clean the text, removing repeated page headers and fixing broken lines. Split each document into chunks. Embed each chunk, and store the vector together with the text and its metadata. This runs again whenever documents change.

**Load** (PDFs, Word, SharePoint) → **Clean** (remove headers, fix text) → **Chunk** (split by section) → **Embed** (one vector per chunk) → **Store** (vector + text + metadata)

### Chunking choices

Chunking has a big effect on quality. Aim for chunks of a few hundred words, so each one holds a single idea. A little overlap between neighboring chunks stops an idea being cut in half. Split on the document's own structure, like headings and sections, instead of a fixed character count. And keep each table together with its header row, or the numbers lose their meaning.

| Choice | Guidance |
| --- | --- |
| Size | a few hundred words: one idea per chunk |
| Overlap | 10–20% so ideas aren't cut in half |
| Boundaries | split on headings and sections, not mid-sentence |
| Tables | keep a table with its header row |

### Metadata on every chunk

Every chunk should carry metadata. The source and section let you cite where an answer came from. The page number lets a reviewer check it. The effective date lets you prefer the current policy over an old one. And the allowed groups let you filter out chunks a user isn't permitted to see. We'll come back to that on day twenty six.

```python
{
  "text": "Late fees apply after a 15-day grace period...",
  "source": "Collections Policy v7.pdf",
  "section": "4.2 Late fees",
  "page": 12,
  "effective_date": "2026-03-01",
  "allowed_groups": ["loan-ops", "collections"]
}
```

### Contextual retrieval

Here's a common problem. A chunk like the fee is five percent of the overdue payment doesn't say which fee, or which policy. Anthropic's contextual retrieval technique fixes this. Before embedding, Claude writes a short sentence of context for each chunk, using the whole document. That context is added to the front of the chunk. In Anthropic's tests, it cut failed retrievals by thirty five percent on its own, and prompt caching keeps the cost low.

| Plain chunk | With context added |
| --- | --- |
| "The fee is 5% of the | "From the Collections Policy, section 4.2, |
|  overdue payment." |  on late fees for consumer loans: The fee |
|  |  is 5% of the overdue payment." |

### Ingestion tips

A few tips. If all your documents fit in the context window, you may not need RAG at all. Just put them in the prompt, and use caching. When a policy changes, re-ingest it and remove the old version, or you'll cite outdated rules. Keep ingestion as a separate job from question answering. And always read a sample of chunks yourself. Bad chunks are the most common cause of bad answers.

- If the whole corpus fits in the context window, skip RAG
- Re-ingest when documents change; delete old versions
- Keep ingestion code separate from question answering
- Spot-check chunks by eye before you trust the index

### Worked example: chunking one section

Here's structure-aware chunking on a real-looking policy section. The section on late fees has its rule, and a subsection on waivers. Chunk one holds the late fee rule, with its heading kept at the front. Chunk two holds the waiver rule, and also notes its parent heading, so it still makes sense on its own. Both carry the section and page as metadata, ready for citations.

```python
## 4.2 Late fees
A late fee applies when a payment is more than 15 days past due.
The fee is 5% of the overdue payment, with a maximum of $50.
### 4.2.1 Waivers
Fees may be waived once per 12 months at a supervisor's discretion.

# -> chunk 1: "4.2 Late fees: A late fee applies when ... maximum of $50."
#    metadata: section=4.2, page=12
# -> chunk 2: "4.2.1 Waivers (under 4.2 Late fees): Fees may be waived ..."
#    metadata: section=4.2.1, page=12
```

### Messy documents

Real enterprise documents are messy. Repeated page headers and footers pollute every chunk, so strip them first. Tables often break across pages. Rejoin them, and keep the header row with every part. Scanned PDFs are just images, so run text recognition first, and check the quality. When several versions of a policy exist, index only the effective one, or mark the others as superseded. And repair words split by line breaks. Cleaning is unglamorous, but it decides your quality.

| Problem | What to do |
| --- | --- |
| Repeated headers/footers | strip before chunking |
| Tables split across pages | rejoin; keep header row |
| Scanned PDFs (images) | run OCR first, then check |
| Old and new versions | keep only the effective one |
| Hyphenated line breaks | repair words in cleaning |

### Generating chunk context

Here's the kind of prompt used for contextual retrieval. It gives Claude the whole document, then one chunk, and asks for a single sentence that places the chunk in context. You add that sentence to the front of the chunk before embedding it, and before keyword indexing it. Because the whole document is identical for every chunk, you mark it for prompt caching. That makes generating context for hundreds of chunks affordable.

```python
CONTEXT_PROMPT = """<document>{whole_document}</document>
Here is a chunk from that document:
<chunk>{chunk}</chunk>
Write one short sentence that situates this chunk within the document,
to improve search retrieval. Answer with only the sentence."""

# The whole document is the same for every chunk -> cache it
# so each chunk only pays full price for its own few tokens.
```

### Keeping the index fresh

An index is only as good as its freshness. Store a hash of each document, and re-ingest only documents that changed. When a document is removed or replaced, delete its chunks too. Stale chunks produce confidently wrong answers. Record when each chunk was ingested, so you can tell users how current the information is. And run ingestion on a schedule, with alerts when it fails, because a silently broken pipeline looks fine until someone gets an outdated answer.

- Store a hash of each document; re-ingest only changes
- Delete chunks when a document is removed or superseded
- Record the ingestion date on every chunk
- Run ingestion on a schedule, and alert on failures

### Quick check

**A chunk reads "The fee is 5% of the overdue payment." What's the main problem?**

- A. It's too long
- B. It lacks context: which fee, which policy
- C. It has a number
- D. Nothing

<details><summary>Answer</summary>

**B.** Contextual retrieval adds a sentence naming the document and section.

</details>
