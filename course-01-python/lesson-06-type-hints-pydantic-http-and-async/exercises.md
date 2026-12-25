# Exercises · Lesson 6 · Type Hints, Pydantic, HTTP and async

Run each one and compare with the expected output.

**Exercise 1 – Pydantic model**
Write a `Loan` model: `loan_id` must match `^LN-\d{3}$`, `amount` must be greater than 0, `status` is one of `Active`, `Delinquent`, `Default`. Validate the five loans from the Collections exercises and print which ones fail, with the error message.

**Exercise 2 – Type hints**
Add type hints to `parse_amount` and `large_loans` from earlier days (`int | None`, `list[Loan]`). Run `mypy` or your editor's checker and fix anything it flags.

**Exercise 3 – An HTTP call**
Use `httpx` to `GET https://httpbin.org/json` (or any public JSON API), check `raise_for_status()`, and print one field from the response.

**Exercise 4 – async**
Write `async def fetch(i)` that sleeps 1 second and returns `i`. Use `asyncio.gather` to run five of them and confirm the total time is about 1 second, not 5.
