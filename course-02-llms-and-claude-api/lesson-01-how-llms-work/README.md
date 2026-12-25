# Lesson 1 · How LLMs work

Part of [Course 2: LLMs and the Claude API](../README.md).


### Next-token prediction

At its core, a language model does one thing: it predicts the next piece of text. You give it some text, like the borrower missed three consecutive, and the model scores every possible next piece. It picks one, here the word payments. Then it adds that word to the text, and predicts again, over and over, until it decides to stop. Everything Claude writes, from a summary to working code, is built this way, one piece at a time.

**Prompt** ("The borrower missed three consecutive") → **Model** (scores every possible next token) → **Pick one** (" payments") → **Repeat** (until it stops)

Loop: append the token, predict again

### Tokens

Models don't read words. They read tokens, which are chunks of text, usually parts of words. A word like delinquent may split into several tokens. IDs and numbers split into even more, which matters when your data is full of loan numbers. A handy rule of thumb: a hundred tokens is about seventy five words. So the token count is always larger than the word count. Fifteen hundred words is about two thousand tokens.

| Text | Tokens (roughly) |
| --- | --- |
| "Delinquent loan" | Del | inqu | ent | loan |
| "LN-2025-0107" | LN | - | 2025 | - | 0107 |
| 100 tokens | ≈ 75 words |
| 1,500 words | ≈ 2,000 tokens |

### Why tokens matter

Tokens drive almost everything. Cost: you pay per token, with input and output priced separately, and output costs more. Speed: the answer is written one token at a time, so long answers take longer. Limits: the max tokens setting caps how long an answer can be. And the context window, everything the model can see in one request, is measured in tokens too.

| Area | Effect |
| --- | --- |
| Cost | priced per token; output costs more than input |
| Speed | output is written one token at a time |
| Limits | max_tokens caps the answer length |
| Context window | everything must fit: prompt + history + answer |

### The model has no memory

Here's something that surprises many people: the model has no memory between calls. Every API call starts completely from zero. Chat apps seem to remember because they resend the whole conversation with every request. So each request gets longer, turn after turn, and costs more. When users say it forgot what I told it, the earlier message usually just wasn't in the latest request, because the app trimmed the history.

- Every API call starts from zero
- Apps "remember" by resending the conversation
- Requests grow longer every turn
- "It forgot" usually means the app trimmed history

### Temperature and sampling

After scoring the possible tokens, a sampling step picks one. Temperature controls how adventurous that choice is. Low temperature gives focused, consistent output. Use it for extraction, classification, and anything feeding a system of record. High temperature gives more variety, which suits brainstorming. Two misconceptions to avoid. Temperature zero isn't guaranteed to be perfectly identical every time. And a low temperature doesn't stop hallucinations. It just makes a wrong answer consistently wrong.

| Setting | Use for |
| --- | --- |
| Low temperature | extraction, classification, records |
| High temperature | brainstorming, creative drafts |
| Temperature 0 | not guaranteed identical every time |
| Low ≠ truthful | it can be consistently wrong |

### Hallucinations and defenses

A hallucination is a confident, fluent statement that's false: invented facts, wrong numbers, fake citations. It happens because the model predicts plausible text, not verified text. So we layer defenses. Ground it, by putting the real documents in the prompt. Give it permission to say I don't know. Require citations, and check them in code. Let databases and code do facts and math. And keep people approving high stakes outputs, while evals measure the real error rate.

| Defense | How |
| --- | --- |
| Ground it | put the source documents in the prompt |
| Allow "I don't know" | say so when sources lack it |
| Require citations | ask for quotes; verify in code |
| Tools for facts and math | databases and code compute |
| Humans + evals | approve high stakes; measure errors |

### Quick check

**Why does a chat app seem to remember earlier messages?**

- A. The model stores them
- B. The app resends the conversation each call
- C. Temperature is low
- D. Tokens are cached forever

<details><summary>Answer</summary>

**B.** The API is stateless; history is resent on every request.

</details>

### Context engineering

Context engineering means deciding what goes into the context window on each call. RAG retrieves only the relevant passages, instead of sending every document. Summarizing history replaces old turns with a short summary. Tools fetch data only when it's needed. Chunking processes a big document in pieces. And prompt caching makes a large unchanging prefix cheap to reuse. You'll use every one of these later in the course.

| Technique | What it does |
| --- | --- |
| RAG | retrieve only relevant passages |
| Summarize history | replace old turns with a summary |
| Tools | fetch data on demand |
| Chunking | process big documents in pieces |
| Prompt caching | reuse a big unchanging prefix |

### Bigger context isn't free

Context windows are huge now. Current Claude models can take about a million tokens in one request. But bigger isn't free. More input means higher cost, and a slower response. And in very long contexts, important details are easier to miss. So the skill isn't fitting everything in. It's sending what's relevant.

- Current Claude models have a 1M-token window
- More input = more cost and more latency
- Details can get missed in very long contexts
- Send what's relevant, not everything you have
