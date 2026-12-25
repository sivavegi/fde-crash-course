# Lesson 2 · The Claude API

Part of [Course 2: LLMs and the Claude API](../README.md).


### Setup and your first call

Let's call Claude from Python. Install the anthropic package and python.env, and keep your API key in a .env file, which is listed in git ignore. Never put keys in code. Load the environment before creating the client. A call needs three things: the model, max tokens, and the list of messages. Each message has a role, user or assistant, and its content.

```python
# pip install anthropic python-dotenv
# .env  ->  ANTHROPIC_API_KEY=sk-ant-...   (and .env in .gitignore)
from dotenv import load_dotenv
import anthropic

load_dotenv()                      # must run before creating the client
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Explain a loan covenant in one sentence."}],
)
```

### Reading the response

The response content is a list of blocks, not a single string. Blocks can be thinking, text, and later tool use. So filter by type, and never assume the first block is text. Join the text blocks to get the reply. Check the stop reason, to see why the model stopped. And the usage field tells you exactly how many input and output tokens you used, which is how you track cost.

```python
for block in message.content:
    print(block.type)

reply = "".join(b.text for b in message.content if b.type == "text")
print(message.stop_reason)
print(message.usage.input_tokens, message.usage.output_tokens)
```

### System prompts and multi-turn chat

A system prompt holds standing instructions, like the role and the rules, separate from the conversation. For a multi-turn chat, your code keeps the history. Append the user's message, send the whole history, then append Claude's reply. Messages start with a user turn, and alternate between user and assistant. And never save an empty reply to the history. Check first, or the conversation breaks on the next turn.

```python
SYSTEM = "You are a loan operations assistant. If you are not sure, say so."
history = []

def chat(user_text):
    history.append({"role": "user", "content": user_text})
    msg = client.messages.create(model=MODEL, max_tokens=1000,
                                 system=SYSTEM, messages=history)
    reply = "".join(b.text for b in msg.content if b.type == "text")
    if reply:
        history.append({"role": "assistant", "content": reply})
    return reply
```

### Stop reasons

Always read the stop reason before trusting a response. End turn means Claude finished naturally. Max tokens means it was cut off at your limit, so the answer is incomplete. Stop sequence means it hit a string you asked it to stop at. Tool use means it wants to call a tool, which is the next course. And refusal means it declined. Show a fallback message, and log it.

| stop_reason | What to do |
| --- | --- |
| end_turn | finished naturally: use it |
| max_tokens | cut off: raise the limit |
| stop_sequence | hit your stop string |
| tool_use | run the tool (Tools course) |
| refusal | fall back; log it |

### Streaming

Streaming shows the answer as it's being written. The total time is the same, but the first words appear almost immediately. In a typical test, the first text appeared in under a second, while the full answer took several seconds. Time to first token is the latency users actually feel, so stream anything user-facing. At the end, get final message gives you the complete response, including usage.

```python
with client.messages.stream(model=MODEL, max_tokens=2000, messages=msgs) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final = stream.get_final_message()

# Same total time - but the first words appear in under a second
```

### Common API errors

Here are the errors you'll hit most often. A four oh one means the key is wrong, or wasn't loaded. Check that load.env runs first. A four hundred means the request shape is wrong. Read the error path, it often points straight to a typo. A 404 usually means a misspelled model id. A four twenty nine means too many requests, so wait and retry. And an attribute error about a thinking block means your code assumed the first block was text.

| Error | Usual cause |
| --- | --- |
| 401 authentication | key wrong or not loaded |
| 400 bad request | request shape wrong, often a typo |
| 404 not found | model ID misspelled |
| 429 rate limit | too many requests: wait, retry |
| 'ThinkingBlock' has no 'text' | assumed content[0] was text |

### Quick check

**A response has stop_reason "max_tokens". What does that mean?**

- A. It finished normally
- B. It was cut off at your limit
- C. It wants a tool
- D. It refused

<details><summary>Answer</summary>

**B.** Treat it as incomplete; raise max_tokens or ask for less.

</details>

### Choosing a model

Claude comes in different sizes. Opus is for the most complex work, and agents. Sonnet balances quality and cost. Haiku is fast and cheap, for high-volume, simpler tasks. A good strategy: prototype with a strong model, then move each step to the cheapest model your evals say still holds quality.

| Model | Use for |
| --- | --- |
| Claude Opus | complex work, agents |
| Claude Sonnet | balance of quality and cost |
| Claude Haiku | high-volume, simple tasks |
| Strategy | prototype strong, then move down |

### Count tokens before you send

You can check how many tokens a request will use before sending it. Count tokens takes the same model and messages, and returns the input token count, without generating a reply. Use it to estimate cost, or to catch oversized documents before they cause slow, expensive calls. If a document is too big, chunk it, or retrieve only the relevant parts, which is exactly what the RAG course teaches.

```python
count = client.messages.count_tokens(
    model="claude-haiku-5-5",
    messages=[{"role": "user", "content": policy_text}],
).input_tokens

if count > 150_000:
    print("Too big: chunk it or retrieve only the relevant parts")
```
