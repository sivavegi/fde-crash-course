"""Lesson 2 · Ingestion and chunking: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Metadata on every chunk
# ----------------------------------------------------------------------

{
  "text": "Late fees apply after a 15-day grace period...",
  "source": "Collections Policy v7.pdf",
  "section": "4.2 Late fees",
  "page": 12,
  "effective_date": "2026-03-01",
  "allowed_groups": ["loan-ops", "collections"]
}

# ----------------------------------------------------------------------
# Worked example: chunking one section
# ----------------------------------------------------------------------

## 4.2 Late fees
A late fee applies when a payment is more than 15 days past due.
The fee is 5% of the overdue payment, with a maximum of $50.
### 4.2.1 Waivers
Fees may be waived once per 12 months at a supervisor's discretion.

# -> chunk 1: "4.2 Late fees: A late fee applies when ... maximum of $50."
#    metadata: section=4.2, page=12
# -> chunk 2: "4.2.1 Waivers (under 4.2 Late fees): Fees may be waived ..."
#    metadata: section=4.2.1, page=12

# ----------------------------------------------------------------------
# Generating chunk context
# ----------------------------------------------------------------------

CONTEXT_PROMPT = """<document>{whole_document}</document>
Here is a chunk from that document:
<chunk>{chunk}</chunk>
Write one short sentence that situates this chunk within the document,
to improve search retrieval. Answer with only the sentence."""

# The whole document is the same for every chunk -> cache it
# so each chunk only pays full price for its own few tokens.
