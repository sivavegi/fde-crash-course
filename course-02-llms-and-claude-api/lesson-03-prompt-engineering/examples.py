"""Lesson 3 · Prompt engineering: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# XML tags and documents
# ----------------------------------------------------------------------

<documents>
  <document index="1">
    <source>memo.txt</source>
    <document_content>...</document_content>
  </document>
</documents>

<instructions>Answer using only the documents. First copy the exact
sentences you rely on into <quotes> tags, then answer in <answer> tags.</instructions>

<question>Is the loan in covenant breach?</question>

# ----------------------------------------------------------------------
# Few-shot examples
# ----------------------------------------------------------------------

<examples>
  <example>
    <email>The ACH bounced, please run it again Friday.</email>
    <label>payment_issue | normal</label>
  </example>
  <example>
    <email>I lost my job and can't pay this month.</email>
    <label>hardship | high</label>
  </example>
</examples>

# ----------------------------------------------------------------------
# Thinking and prompt chaining
# ----------------------------------------------------------------------

client.messages.create(...,
    thinking={"type": "adaptive"},
    output_config={"effort": "low"})   # low ... max

draft  = call(WRITER, task)
review = call(REVIEWER, f"<draft>{draft}</draft>{CRITERIA}")
final  = call(WRITER, f"<draft>{draft}</draft>{review}")

# ----------------------------------------------------------------------
# Extracting tags and verifying quotes
# ----------------------------------------------------------------------

import re

m = re.search(r"<answer>(.*?)</answer>", output, re.DOTALL)
answer = m.group(1).strip() if m else ""

normalize = lambda s: " ".join(s.split())
quotes = re.findall(r"<quote>(.*?)</quote>", output, re.DOTALL)
all_real = all(normalize(q) in normalize(source_text) for q in quotes)
