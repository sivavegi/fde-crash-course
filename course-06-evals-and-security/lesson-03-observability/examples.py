"""Lesson 3 · Observability: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Instrumenting a call
# ----------------------------------------------------------------------

from opentelemetry import trace
tracer = trace.get_tracer("loan-ops-copilot")

with tracer.start_as_current_span("claude.call") as span:
    span.set_attribute("gen_ai.request.model", MODEL)
    span.set_attribute("app.prompt_version", "policy-qa-v7")
    r = client.messages.create(model=MODEL, max_tokens=1024,
                               messages=msgs)
    u = r.usage
    span.set_attribute("gen_ai.usage.input_tokens", u.input_tokens)
    span.set_attribute("gen_ai.usage.output_tokens", u.output_tokens)
    span.set_attribute("app.stop_reason", r.stop_reason)

# ----------------------------------------------------------------------
# Redacting before logging
# ----------------------------------------------------------------------

import re

PATTERNS = [(re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[SSN]"),
            (re.compile(r"\b\d{10,16}\b"), "[ACCOUNT]")]

def redact(text):
    for pattern, label in PATTERNS:
        text = pattern.sub(label, text)
    return text

print(redact("SSN 123-45-6789, acct 4111111111111111, loan L-1002"))

# Output:
#   SSN [SSN], acct [ACCOUNT], loan L-1002
