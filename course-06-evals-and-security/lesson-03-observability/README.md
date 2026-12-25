# Lesson 3 · Observability

Part of [Course 6: Evals and Security](../README.md).


### A trace

When something goes wrong in production, you need to see exactly what happened. That's what tracing gives you. A trace follows one request from start to finish. Each step is a span: every model call, with the model, tokens and latency, every tool call, with its input, output and timing, and the final model call. The trace ends with the response, its total cost, and any user feedback.

**Request** (user, question, time) → **LLM call** (model, tokens, latency) → **Tool call** (get_loan(L-1003): 40 ms) → **LLM call** (final answer) → **Response** (answer, cost, feedback)

### What to record

Here's what each trace should record. The model and the prompt version, so you know what produced an answer. Tokens and cost, to watch budgets and spot runaway loops. Latency for each step, to find what's slow. Tool inputs and outputs, which is where most wrong answers can be explained. And stop reasons and errors, to catch truncated or failed responses.

| Field | Why |
| --- | --- |
| model + prompt version | know what produced the answer |
| input/output tokens, cost | budget and spot runaways |
| latency per step | find the slow part |
| tool inputs and outputs | debug wrong answers |
| stop_reason, errors | catch truncation and failures |

### Instrumenting a call

OpenTelemetry is the standard way to record traces, and most observability tools accept it. Wrap each model call in a span, and attach attributes: the model, your prompt version, the token counts, and the stop reason. OpenTelemetry has emerging naming conventions for generative AI, which start with gen underscore ai. Do the same for tool calls, and you can follow every request end to end.

```python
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
```

### Using traces

A few rules for using traces well. Redact personal data before logs leave the application. Traces are full of sensitive text. Build dashboards for cost, latency, error rates and escalation rates. Alert on spikes, like a sudden jump in cost, refusals, or responses cut off by max tokens. Regularly sample production traces, and turn interesting ones into new eval cases. And store user feedback with the trace, so you know which answers people didn't trust.

- Redact personal data before logs leave the app
- Dashboards: cost, latency, error and escalation rates
- Alerts on spikes in cost, refusals or max_tokens stops
- Sample production traces into new eval cases
- Capture thumbs up / down feedback with the trace

### Worked example: debugging with a trace

Here's how traces turn a complaint into a fix. An analyst reports that the assistant quoted the old late fee. You find the trace, using their user id and the time. The search span shows that the retrieved chunks came from version six of the policy, not version seven. The root cause: when version seven was ingested, the old chunks were never deleted. You fix ingestion, and add an eval case so it can never silently come back. Without the trace, this could have taken days.

**Complaint** ("It quoted the old late fee") → **Find trace** (by user and time) → **Inspect spans** (search returned policy v6) → **Root cause** (v6 chunks never deleted) → **Fix + test** (delete on supersede; add eval case)

### Dashboards and alerts

Here are useful dashboard metrics, with example alerts. Cost per day, alerting when it doubles, which often means a runaway loop. Latency at the ninety fifth percentile, because averages hide the slow cases users complain about. The error rate. Responses cut off by max tokens, which means truncated answers. And the escalation rate. A sudden drop can be as worrying as a rise, because it may mean the agent stopped asking for help when it should.

| Metric | Example alert |
| --- | --- |
| Cost per day | > 2× the 7-day average |
| p95 latency | > 8 seconds for 10 minutes |
| Error rate | > 2% of requests |
| stop_reason = max_tokens | any sudden rise |
| Escalation rate | sharp change either way |

### Redacting before logging

Traces contain real conversations, so redact before they leave the application. This simple example replaces anything shaped like a social security number, and long digit strings that look like account numbers. Loan ids are kept, because you need them for debugging. Patterns like these catch the obvious cases. In production, banks usually add a dedicated detection service, and test it like any other control.

```python
import re

PATTERNS = [(re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[SSN]"),
            (re.compile(r"\b\d{10,16}\b"), "[ACCOUNT]")]

def redact(text):
    for pattern, label in PATTERNS:
        text = pattern.sub(label, text)
    return text

print(redact("SSN 123-45-6789, acct 4111111111111111, loan L-1002"))
```

Output:

```
SSN [SSN], acct [ACCOUNT], loan L-1002
```

### Common mistakes

Common observability mistakes. Logging only errors. The confusing cases are often successful requests with bad answers. Not recording the prompt version, so you can't tell which version produced an answer. Raw personal data in traces. And dashboards that nobody watches. Every alert needs an owner.

| Mistake | Fix |
| --- | --- |
| Logging only errors | trace every request |
| No prompt version in logs | record it on every call |
| Raw PII in traces | redact first |
| Dashboards nobody watches | alerts with owners |

### Quick check

**Users say answers are getting cut off. Which trace field confirms it?**

- A. user_id
- B. stop_reason = max_tokens
- C. prompt_version
- D. latency

<details><summary>Answer</summary>

**B.** max_tokens as the stop reason means the response hit your limit.

</details>
