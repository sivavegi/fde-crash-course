# Lesson 5 · Production essentials

Part of [Course 2: LLMs and the Claude API](../README.md).


### Retries with backoff and timeouts

In production, calls sometimes fail, so retry with backoff. Wait longer after each failure: one second, then two, four, eight. Always cap the number of attempts. And always set a timeout, so a call can never hang forever. The official SDK also retries some errors automatically, so check its settings before adding your own layer.

```python
import time, anthropic

def call_with_retries(**kwargs):
    for attempt in range(5):
        try:
            return client.messages.create(timeout=60, **kwargs)
        except (anthropic.RateLimitError, anthropic.APIConnectionError):
            time.sleep(2 ** attempt)            # 1, 2, 4, 8, 16 seconds
    raise RuntimeError("Claude unavailable after 5 attempts")
```

### Rate limits and concurrency

A four twenty nine error means you've hit a rate limit. It usually happens when someone fires hundreds of calls at once with asyncio.gather. Instead, limit how many calls run at the same time, for example with a semaphore of five. Spread large jobs out over time. Or, if results aren't needed right away, use the Batch API.

- 429 means too many requests or tokens per minute
- Don't fire everything at once with asyncio.gather
- Limit concurrency, e.g. a semaphore of 5
- Spread big jobs out, or use the Batch API

### Prompt caching

Prompt caching is the biggest cost lever for document heavy apps. Mark a large prefix that doesn't change, like a policy manual or a long system prompt, as cacheable. Later calls that start with the same prefix read it from the cache, at a much lower price. Only the new part of each request is billed at the full rate. For a hundred questions about the same manual, the savings are dramatic.

**Call 1** (writes the big prefix to cache) → **Calls 2…N** (read the prefix cheaply) → **Only new part** (billed at full price)

### Batch API and cost tracking

Two more tools for cost. The Batch API is for work that doesn't need an instant answer, like summarizing every new loan overnight. It costs about half as much. And it works with structured outputs. Calculate cost per call from the usage numbers: tokens divided by a million, times the price, separately for input and output. And log every call with the feature, model, tokens and cost, so you always know where the money goes.

| Tool | Use |
| --- | --- |
| Batch API | overnight jobs, about 50% cheaper |
| Works with | structured outputs |
| Cost per call | tokens ÷ 1M × price, in and out |
| Log every call | feature, model, tokens, cost |

### Estimating a job's cost

Customers will ask what a job costs, so learn to estimate it quickly. Ten thousand files, at four thousand input tokens each, is forty million input tokens. Two hundred seventy output tokens each is two point seven million output tokens. Multiply each by the model's price per million, and add them up. With caching and batches, it can be much less.

```python
files          = 10_000
input_tokens   = 4_000 * files        # 40M
output_tokens  = 270 * files          # 2.7M

print(input_tokens / 1e6, "M input tokens")
print(output_tokens / 1e6, "M output tokens")
# cost = 40 x input price + 2.7 x output price (per million)
```

Output:

```
40.0 M input tokens
2.7 M output tokens
```

### Quick check

**Which feature most reduces cost when 100 questions share the same long policy manual?**

- A. Higher temperature
- B. Prompt caching
- C. Streaming
- D. More retries

<details><summary>Answer</summary>

**B.** The unchanged prefix is read from cache at a lower price.

</details>

### Limiting concurrency

Here's how to run many calls without hitting rate limits. Use the async client, and a semaphore that allows at most five calls at the same time. Each call waits for a free slot before it starts. You still use gather to run them all, but now they flow through five at a time, instead of all at once.

```python
import asyncio, anthropic
aclient = anthropic.AsyncAnthropic()
sem = asyncio.Semaphore(5)          # at most 5 calls at once

async def summarize(loan):
    async with sem:
        return await aclient.messages.create(
            model=MODEL, max_tokens=500,
            messages=[{"role": "user", "content": loan}])

async def main(loans):
    return await asyncio.gather(*(summarize(l) for l in loans))
```

### Logging cost per call

Track cost on every call. This small function turns the usage numbers into dollars, using the price per million tokens for input and output. With example prices, four thousand input tokens and two hundred seventy output tokens costs about half a cent. Log that with the feature name, and you'll always know which part of your app costs the most. Always check current prices for the model you use.

```python
def call_cost(usage, in_price, out_price):          # prices per 1M tokens
    return usage.input_tokens / 1e6 * in_price + usage.output_tokens / 1e6 * out_price

class U: input_tokens, output_tokens = 4_000, 270   # example usage
print(f"${call_cost(U, in_price=1.00, out_price=5.00):.4f} per call (example prices)")
```

Output:

```
$0.0054 per call (example prices)
```

### Common mistakes

Common production mistakes. No timeout, so a call can hang forever. Retrying forever. Cap the attempts, and back off. Firing a thousand calls at once. Use a semaphore, or the Batch API. Not tracking cost. And resending large documents on every call without caching.

| Mistake | Fix |
| --- | --- |
| No timeout | always set one |
| Retrying forever | cap attempts, back off |
| gather() on 1,000 calls | semaphore or Batch API |
| Not tracking cost | log tokens per call |
| Re-sending big docs uncached | prompt caching |
