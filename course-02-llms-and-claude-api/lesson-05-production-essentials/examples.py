"""Lesson 5 · Production essentials: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Retries with backoff and timeouts
# ----------------------------------------------------------------------

import time, anthropic

def call_with_retries(**kwargs):
    for attempt in range(5):
        try:
            return client.messages.create(timeout=60, **kwargs)
        except (anthropic.RateLimitError, anthropic.APIConnectionError):
            time.sleep(2 ** attempt)            # 1, 2, 4, 8, 16 seconds
    raise RuntimeError("Claude unavailable after 5 attempts")

# ----------------------------------------------------------------------
# Estimating a job's cost
# ----------------------------------------------------------------------

files          = 10_000
input_tokens   = 4_000 * files        # 40M
output_tokens  = 270 * files          # 2.7M

print(input_tokens / 1e6, "M input tokens")
print(output_tokens / 1e6, "M output tokens")
# cost = 40 x input price + 2.7 x output price (per million)

# Output:
#   40.0 M input tokens
#   2.7 M output tokens

# ----------------------------------------------------------------------
# Limiting concurrency
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Logging cost per call
# ----------------------------------------------------------------------

def call_cost(usage, in_price, out_price):          # prices per 1M tokens
    return usage.input_tokens / 1e6 * in_price + usage.output_tokens / 1e6 * out_price

class U: input_tokens, output_tokens = 4_000, 270   # example usage
print(f"${call_cost(U, in_price=1.00, out_price=5.00):.4f} per call (example prices)")

# Output:
#   $0.0054 per call (example prices)
