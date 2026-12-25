# Exercises · Lesson 2 · The Claude API

Run each one and compare with the expected output.

**Exercise 1 – First call + system prompt**
Set up `.env` with `ANTHROPIC_API_KEY`, call Claude with a system prompt ("You are a loan operations assistant…") and print only the text blocks (filter by `block.type == "text"`, never `content[0]`).

**Exercise 2 – Multi-turn chat**
Build a terminal chat loop that keeps a `messages` list, appends each user and assistant turn, and exits on `quit`.

**Exercise 3 – Stop reasons, usage and cost**
After each reply, print `stop_reason`, input and output tokens, and the cost of the call. Set `max_tokens=50` once to see `max_tokens` truncation, and handle it.

**Exercise 4 – Streaming**
Switch the chat to `client.messages.stream(...)`, print text as it arrives, and measure the time to the first text.
