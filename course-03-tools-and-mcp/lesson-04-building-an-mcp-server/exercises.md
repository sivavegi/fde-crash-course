# Exercises · Lesson 4 · Building an MCP server

Run each one and compare with the expected output.

**Exercise 1 – Minimal server**
Build an MCP server with `get_loan` and `get_payments` tools using the official Python SDK, and test both in the MCP Inspector.

**Exercise 2 – Resource and prompt**
Add `policy://collections` as a resource and a `delinquency_summary(loan_id)` prompt.

**Exercise 3 – Typed results**
Return a Pydantic model from `get_loan` and check the output schema in the Inspector.

**Exercise 4 – Break it on purpose**
Add a `print()` to a tool and watch the standard I/O connection fail. Fix it by logging to stderr.
