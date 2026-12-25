# LLM and Claude API Reference

December 2026

Every LLM concept from Course 2 (LLMs and the Claude API) of the FDE course, each with a one-line
description and an example. API details reflect Anthropic’s docs as of
this date; check them before quoting a customer.

## Lesson 1 – How LLMs work

**Next-token prediction**: an LLM predicts the most likely next piece of
text, adds it, and repeats until it stops.

"The borrower missed three consecutive" → " payments" → "," → "
triggering" → ...

**Tokens**: the chunks a model reads and writes, usually parts of words.
IDs, numbers and rare words split into more tokens.

"Delinquent loan LN-2025-0107" → "Del" \| "inqu" \| "ent" \| " loan" \|
" LN" \| "-" \| ...

**Token rules of thumb**: tokens = words ÷ 0.75, so the token count is
always larger than the word count.

1,500 words ÷ 0.75 = 2,000 tokens  
100 tokens ≈ 75 words

**Why tokens matter**: they drive cost (input and output priced
separately, output higher), speed (output is written one token at a
time) and limits.

**Cost estimate**: tokens ÷ 1,000,000 × the price per million, for input
and output separately.

10,000 files × 4,000 input tokens = 40M input  
10,000 files × 270 output tokens = 2.7M output  
cost = 40 × input price + 2.7 × output price

**Context window**: everything the model sees in one request: system
prompt, tool definitions, documents, history, the question and the
answer. Current Claude models have a 1M-token window.

**max_tokens**: caps the answer length and reserves room for it in the
window; thinking counts toward it.

**No memory (statelessness)**: every API call starts from zero; apps
"remember" by resending the conversation each time, so requests grow
with each turn.

Call 2 = \[system\] + \[turn 1 question\] + \[turn 1 answer\] + \[turn 2
question\]

**"It forgot what I told it"**: the earlier message wasn't in the
current request, usually because the app trimmed the history.

**Bigger context isn't free**: more input means more cost, more latency,
and a higher chance details get missed.

**Context engineering**: deciding what goes into the window on each
call.

| Technique           | What it does                                  |
|---------------------|-----------------------------------------------|
| RAG                 | Retrieve only the relevant passages           |
| Summarizing history | Replace old turns with a summary              |
| Tools               | Fetch data on demand instead of preloading it |
| Chunking            | Process a big document in pieces              |
| Prompt caching      | Reuse a large unchanging prefix cheaply       |

**Sampling**: the model scores every possible next token, then a
sampling step picks one.

**Temperature**: low is focused and consistent; high is varied and
creative. Use low for extraction, classification and anything feeding a
system of record.

**Temperature misconceptions**: temperature 0 isn't guaranteed
deterministic, and low temperature doesn't stop hallucinations; it makes
a wrong answer consistently wrong.

**Other sampling settings**: top_p, top_k, stop_sequences. Change one at
a time.

**Hallucination**: a confident, fluent false statement: invented facts,
fake citations, wrong numbers, invented fields.

**Why it happens**: the model predicts plausible text, not verified
text; it lacks the customer's data unless provided, has a knowledge
cutoff, and does exact math poorly.

**Defenses (layered)**

| Defense                  | How                                                    |
|--------------------------|--------------------------------------------------------|
| Ground it                | Put the source documents or data in the context        |
| Allow "I don't know"     | Tell it to say so when the answer isn't in the sources |
| Require citations        | Ask for quotes, then verify them in code               |
| Tools for facts and math | Databases and code compute numbers, not the model      |
| Validate structure       | Schemas reject missing or impossible values            |
| Human in the loop        | People approve high-stakes outputs                     |
| Measure                  | Evals give the real error rate                         |

**Customer framing**: "Models can make confident mistakes, so we ground
every answer in your documents, verify citations, use your systems for
numbers, keep people in the loop on decisions, and measure the error
rate."

## Lesson 2 – The Claude API

**Setup**: install the SDK in a venv, and keep the API key in .env
(listed in .gitignore), never in code.

pip install anthropic python-dotenv  
\# .env  
ANTHROPIC_API_KEY=sk-ant-...

**Loading the key**: load_dotenv() must run before the client is
created.

from dotenv import load_dotenv  
import anthropic  
load_dotenv()  
client = anthropic.Anthropic()

**The basic call**: model, max_tokens and messages are required.

message = client.messages.create(  
model="claude-haiku-5-5",  
max_tokens=1000,  
messages=\[{"role": "user", "content": "Explain a loan covenant in one
sentence."}\],  
)

**Content blocks**: message.content is a list of blocks (thinking, text,
later tool_use). Filter by type; never assume content\[0\] is text.

reply = "".join(b.text for b in message.content if b.type == "text")

**System prompt**: standing instructions (role, audience, rules) kept
separate from the messages.

client.messages.create(  
...,  
system="You are a loan operations assistant. If you are not sure, say
so.",  
)

**Models and prices** (per 1M tokens, input / output)

| Model             | API ID            | Price                | Use for                     |
|-------------------|-------------------|----------------------|-----------------------------|
| Claude Fable 5.2  | claude-fable-5-2  | \$8 / \$40           | The hardest reasoning       |
| Claude Opus 5.5   | claude-opus-5-5   | \$4 / \$20           | Complex work, agents        |
| Claude Sonnet 5.5 | claude-sonnet-5-5 | \$2 / \$10           | Balance of quality and cost |
| Claude Haiku 5.5  | claude-haiku-5-5  | from \$0.10 / \$0.50 | High-volume, simple tasks   |

**Model strategy**: prototype with a strong model, then move each step
to the cheapest model that your evals say holds quality.

**Multi-turn messages**: roles user and assistant, starting with user
and alternating; your code keeps the history and resends it.

history.append({"role": "user", "content": user_text})  
message = client.messages.create(..., messages=history)  
history.append({"role": "assistant", "content": reply})

**Trimming history**: keep the last N messages; it must start with a
user message. Saves cost but causes “forgetting”.

recent = history\[-6:\]  
if recent and recent\[0\]\["role"\] == "assistant":  
recent = recent\[1:\]

**Never save an empty reply**: check before appending to history.

if not reply:  
history.pop()  
continue

**Stop reasons**

| stop_reason                   | Meaning                        | Action                                   |
|-------------------------------|--------------------------------|------------------------------------------|
| end_turn                      | Finished naturally             | Use the answer                           |
| max_tokens                    | Cut off at your limit          | Raise the limit; don’t treat as complete |
| stop_sequence                 | Hit a stop_sequences string    | Expected if you set one                  |
| tool_use                      | Wants to call a tool           | Run the tool, return the result          |
| pause_turn                    | A long server-side step paused | Send it back to continue                 |
| refusal                       | Declined                       | Fallback message; log it                 |
| model_context_window_exceeded | Out of context                 | Trim history or retrieve less            |

**stop_sequences**: stop generating at a given string.

client.messages.create(..., stop_sequences=\["3."\])

**Usage**: token counts on every response; thinking counts as output.

message.usage.input_tokens  
message.usage.output_tokens

**Cost per call**

cost = input_tokens / 1_000_000 \* input_price + output_tokens /
1_000_000 \* output_price

**Token counting**: check size and cost before sending.

client.messages.count_tokens(model="claude-haiku-5-5",
messages=\[...\]).input_tokens

**Streaming**: show text as it’s written; same total time, much faster
first text.

with client.messages.stream(model="claude-haiku-5-5", max_tokens=2000,
messages=msgs) as stream:  
for text in stream.text_stream:  
print(text, end="", flush=True)  
final = stream.get_final_message()

**Stream events**: message_start, then per block content_block_start /
content_block_delta / content_block_stop, then message_delta,
message_stop; ping can appear anywhere. Skip unknown event types.

**Time to first token**: the latency users feel. Your measurement: 0.7 s
streaming vs 4.3 s for the full answer.

**Common API errors**

| Error                                                         | Usual cause                                |
|---------------------------------------------------------------|--------------------------------------------|
| 401 AuthenticationError                                       | Key wrong or not loaded                    |
| “Could not resolve authentication method”                     | Key not found in the environment           |
| 400 BadRequestError (e.g. messages.0.content: Field required) | Request shape wrong, often a typo in a key |
| 404 NotFoundError                                             | Model ID misspelled                        |
| 429 RateLimitError                                            | Too many requests; wait and retry          |
| AttributeError: 'ThinkingBlock' ... 'text'                    | Code assumed content\[0\] was text         |

## Lesson 3 – Prompt engineering

**The colleague test**: if a smart colleague with minimal context would
be confused by the prompt, Claude will be too.

**Be explicit**: say exactly what you want, including audience, length
and structure.

❌ Summarize this loan.  
✅ Summarize this loan for a credit committee in 5 bullets: borrower,
terms,  
covenant status, key risks, recommended action.

**Give the reason**: a rule with a “because” lets Claude generalize.

Don't give legal opinions, because relationship managers aren't lawyers
and  
legal must review anything about enforceability. Flag legal questions
instead.

**Give a role**: one system-prompt sentence sets vocabulary, depth and
judgment.

system="You are a senior commercial credit analyst at a regional bank."

**Calm, specific instructions**: current models follow system prompts
closely, so ALL-CAPS “CRITICAL: you MUST” can over-trigger. Write “Use
this tool when...”.

**The model follows your prompt, not your intent**: a one-word typo
(“with” instead of “without”) or leftover instructions from another
prompt change the output.

**XML tags**: separate instructions, documents and the question with
descriptive, consistent tags; nest them for hierarchy.

\<instructions\>Answer using only the documents.\</instructions\>  
\<document\>...\</document\>  
\<question\>Is the loan in covenant breach?\</question\>

**Multiple documents**: one \<document\> per source, with an index, a
source and the content.

\<documents\>  
\<document
index="1"\>\<source\>memo.txt\</source\>\<document_content\>...\</document_content\>\</document\>  
\</documents\>

**Long documents first, question last**: put long inputs at the top and
the question at the end, which tests better for long, multi-document
inputs.

**Quotes first**: ask Claude to copy the relevant sentences before
answering; it stays focused, and you can verify the quotes.

First copy the exact sentences you rely on into \<quotes\> tags. Then
answer in \<answer\> tags.

**Extracting tags in code**

import re  
m = re.search(r"\<answer\>(.\*?)\</answer\>", output, re.DOTALL)  
answer = m.group(1).strip() if m else ""

**Verifying quotes**: check every quote exists in the sources. It proves
the quotes are real, not that every claim is quoted.

normalize = lambda s: " ".join(s.split())  
found = normalize(quote) in normalize(all_source_text)

**Few-shot examples**: show 3–5 relevant, diverse examples in
\<example\> tags; best for customer-specific boundaries and exact
formats.

\<examples\>  
\<example\>  
\<email\>The ACH bounced, please run it again Friday.\</email\>  
\<label\>payment_issue \| normal\</label\>  
\</example\>  
\</examples\>

**Diversity**: examples that all look alike teach surface patterns;
cover each category and the tricky edge cases, and don’t copy test
cases.

**Measure, don’t guess**: score prompt versions on a labeled test set.
Your result: zero-shot 7/8, few-shot 8/8.

**Report results honestly**: 8 cases is tiny (one case is 12.5 points),
a single run varies, and real test sets come from real labeled data.

**Adaptive thinking and effort**: you set how hard the model thinks, not
its steps. Higher effort costs more tokens and delays the first text.

client.messages.create(  
...,  
thinking={"type": "adaptive"},  
output_config={"effort": "low"}, \# low \| medium \| high \| xhigh \|
max  
)

**General over scripted reasoning**: “think thoroughly” usually beats a
hand-written step plan.

**Outdated settings**: budget_tokens returns a 400 on Claude 4.7 and
later; prefilling the assistant’s answer returns a 400 on current
models.

**Say what to do, not what to avoid**

❌ Don't use bullet points.  
✅ Write two short paragraphs of plain prose. Start directly with the
definition.

**Match your prompt’s style**: a prompt full of markdown invites
markdown back.

**Ask for conciseness explicitly**: larger models can run long by
default.

**Prompt chaining**: one job per call (draft → review against criteria →
refine); each step can be logged, checked and given its own model.

draft = call(writer_system, task)  
review = call(reviewer_system,
f"\<draft\>{draft}\</draft\>\<criteria\>{CRITERIA}\</criteria\>")  
final = call(writer_system,
f"\<draft\>{draft}\</draft\>\<review\>{review}\</review\> Rewrite to
pass.")

**Code checks vs LLM checks**

| Check                                                    | Who          |
|----------------------------------------------------------|--------------|
| Word count, required fields, numbers matching the source | Code         |
| Clarity, tone, whether anything is misleading            | LLM reviewer |

## Lessons 4–5 – Structured output and production essentials

**Why structured output**: “reply in JSON” breaks in production (extra
text, code fences, missing or misnamed fields, numbers as strings).
Structured outputs constrain the response to your schema.

**parse() with Pydantic**: the recommended Python way; the SDK builds
the schema, validates the response and returns a typed object.

from pydantic import BaseModel  
  
class LoanExtraction(BaseModel):  
loan_id: str  
amount: float  
maturity_date: str  
  
response = client.messages.parse(  
model="claude-haiku-5-5",  
max_tokens=4000,  
messages=\[{"role": "user", "content": f"\<memo\>{memo}\</memo\>"}\],  
output_format=LoanExtraction,  
)  
loan = response.parsed_output

**Raw JSON schema**: the alternative without Pydantic, sent in
output_config.

output_config={"format": {"type": "json_schema", "schema": {...}}}

**Nested models**: model lists of objects with their own classes.

class Covenant(BaseModel):  
name: str  
required: float  
actual: float \| None  
  
class LoanExtraction(BaseModel):  
covenants: list\[Covenant\]

**Never a bare dict field**: a dict becomes an object with no
properties, so Claude can only return {}. Use a nested model.

**Literal for categories**: only these values are allowed. Casing isn’t
guaranteed, so compare case-insensitively.

comparison: Literal\["minimum", "maximum"\]

**X \| None for missing data**: lets the model say “not stated” instead
of inventing a value.

**Field descriptions**: instructions at the field level that remove
ambiguity.

rate_percent: float = Field(description="Interest rate as a percent,
e.g. 7.25")

**Extract with Claude, decide with code**: get the numbers from the
model, then compute breaches and totals in Python.

status = "BREACH" if c.actual \< c.required else "OK" \# for a minimum
covenant

**What the API doesn’t enforce**: minimum, maximum, minLength,
maxLength. The Python SDK checks them, so a ValidationError is still
possible.

**Check stop_reason with structured output**: refusal can return output
that doesn’t match the schema; max_tokens can return incomplete JSON.

**Incompatible features**: citations with output_config.format return a
400; prefilling is incompatible.

**Schema = tool format**: Model.model_json_schema() produces the same
JSON Schema format used for tool definitions.

**Retries with backoff**: wait longer between attempts (1 s, 2 s, 4
s...), with a maximum number of attempts.

**Timeouts**: always set one, so a call can’t hang forever.

**Rate limits (429)**: limit how many calls run at once instead of
firing everything with asyncio.gather.

**Prompt caching**: mark a large, unchanging prefix (a policy manual, a
long system prompt) as cacheable, so repeat calls read it much more
cheaply. The biggest cost lever for document-heavy apps.

**Batch API**: for work that doesn’t need an immediate answer, like
overnight summarization; it works with structured outputs at a 50%
discount.

**Track cost per call**: log tokens and cost for every call, using your
cost.py.

## Real bugs you hit, and the lessons

Each of these happened in your own exercises. They’re the same bugs that
show up in customer codebases.

| What happened                                                  | Cause                                                                      | Lesson                                                                 |
|----------------------------------------------------------------|----------------------------------------------------------------------------|------------------------------------------------------------------------|
| “Could not resolve authentication method”                      | The key had only been set in yesterday’s terminal                          | Keep the key in .env and call load_dotenv() before creating the client |
| AttributeError: 'ThinkingBlock' object has no attribute 'text' | Code assumed content\[0\] was text; a thinking block came first            | Always filter blocks by type                                           |
| Chat replies went empty after the first turn                   | Thinking used up max_tokens=300, then the empty reply was saved to history | Raise max_tokens, check stop_reason, never save an empty reply         |
| 400 messages.0.content: Field required                         | Typo "contenr" in the message dict                                         | Read the error path (messages → item 0 → content)                      |
| The CEO email included legal threats and internal analysis     | “with” instead of “without”, plus leftover committee instructions          | The model follows your prompt, not your intent                         |
| Zero-shot rated a failed autopay as high urgency               | The bank’s definition of urgent wasn’t in the prompt                       | Use few-shot examples for customer-specific boundaries                 |
| The draft memo cited policy 7.4 and ran about 500 words        | “Short” is vague, and nothing checked the citations                        | Use checkable criteria and a review step; count words in code          |

**Habits for every LLM task**

- Read stop_reason before trusting a response.

- Filter content blocks by type.

- Validate before you save anything (history, JSON, records).

- Let code do math, counting and rule checks; let the model do language
  and judgment.

- Measure with a test set before claiming a prompt is better, and say
  how small the test set was.
