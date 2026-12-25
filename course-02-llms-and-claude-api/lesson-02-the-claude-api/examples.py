"""Lesson 2 · The Claude API: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Setup and your first call
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Reading the response
# ----------------------------------------------------------------------

for block in message.content:
    print(block.type)

reply = "".join(b.text for b in message.content if b.type == "text")
print(message.stop_reason)
print(message.usage.input_tokens, message.usage.output_tokens)

# ----------------------------------------------------------------------
# System prompts and multi-turn chat
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Streaming
# ----------------------------------------------------------------------

with client.messages.stream(model=MODEL, max_tokens=2000, messages=msgs) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final = stream.get_final_message()

# Same total time - but the first words appear in under a second

# ----------------------------------------------------------------------
# Count tokens before you send
# ----------------------------------------------------------------------

count = client.messages.count_tokens(
    model="claude-haiku-5-5",
    messages=[{"role": "user", "content": policy_text}],
).input_tokens

if count > 150_000:
    print("Too big: chunk it or retrieve only the relevant parts")
