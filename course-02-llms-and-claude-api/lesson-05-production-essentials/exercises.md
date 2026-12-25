# Exercises · Lesson 5 · Production essentials

Run each one and compare with the expected output.

**Exercise 1 – Retries**
Wrap a call with the SDK's `max_retries` setting and add your own timeout. Explain which errors are safe to retry.

**Exercise 2 – Prompt caching**
Put the long policy text in a cached system block (`cache_control`). Call twice and compare `cache_read_input_tokens` in `usage`.

**Exercise 3 – Concurrency with a limit**
Summarize 20 loans with `AsyncAnthropic`, `asyncio.gather` and a `Semaphore(5)`. Print total time and total cost.
