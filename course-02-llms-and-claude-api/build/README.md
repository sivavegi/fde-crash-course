# Build

Part of [Course 2: LLMs and the Claude API](../README.md).

The build: putting Claude inside your FastAPI loan service.

### What you'll build

Here's the build for this course. The Angular UI gets a chat panel and a loan summary view. FastAPI exposes two endpoints: chat, and summarize. Chat streams Claude's answer, and summarize uses parse to return a typed loan summary. Every call logs its tokens and cost.

**Angular UI** (chat + summary views) → **FastAPI** (/chat and /summarize) → **Claude** (streaming + parse()) → **Logs** (tokens and cost per call)

### A streaming endpoint

Here's the heart of the chat endpoint. FastAPI's streaming response sends text to the browser as Claude writes it. A small generator function forwards each piece of text from the stream. The request carries the chat history, because the model has no memory of its own.

```python
from fastapi.responses import StreamingResponse

@app.post("/chat")
def chat(req: ChatRequest):
    def gen():
        with client.messages.stream(model=MODEL, max_tokens=1500,
                                    system=SYSTEM, messages=req.history) as s:
            for text in s.text_stream:
                yield text
    return StreamingResponse(gen(), media_type="text/plain")
```

### Done when...

You're done when these are true. The chat endpoint streams its first words in about a second. The summarize endpoint returns a validated loan summary object. Empty replies are never saved to the history. Retries, timeouts and a concurrency limit are in place. And every call logs its model, tokens and cost. That's the end of the LLMs and Claude API course. Great work, and see you in Tools and MCP!

- /chat streams the first words in about a second
- /summarize returns a validated LoanSummary
- Empty replies are never saved to history
- Retries, timeouts and a concurrency limit are in place
- Every call logs model, tokens and cost


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
