"""Day 15 · Build: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A streaming endpoint
# ----------------------------------------------------------------------

from fastapi.responses import StreamingResponse

@app.post("/chat")
def chat(req: ChatRequest):
    def gen():
        with client.messages.stream(model=MODEL, max_tokens=1500,
                                    system=SYSTEM, messages=req.history) as s:
            for text in s.text_stream:
                yield text
    return StreamingResponse(gen(), media_type="text/plain")
