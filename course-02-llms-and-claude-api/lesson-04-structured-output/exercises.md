# Exercises · Lesson 4 · Structured output

Run each one and compare with the expected output.

**Exercise 1 – Typed extraction**
Define a Pydantic `LoanSummary` (borrower, amount, status, risks: list[str]) and use `client.messages.parse(..., output_format=LoanSummary)` on the repo's `data/memo.txt`. Print `parsed_output`.

**Exercise 2 – Validation failure**
Add a validator that rejects negative amounts, feed it a memo with a bad amount, and handle the error cleanly.

**Exercise 3 – Enums**
Restrict `status` to an Enum and confirm the model only returns allowed values.
