# Exercises · Lesson 1 · Tool-use loop

Run each one and compare with the expected output.

**Exercise 1 – Your first tool (`tools_basic.py`)**
Give Claude a `get_loan(loan_id)` tool over a small in-memory `LOANS` dict. Run the loop by hand: check `stop_reason == "tool_use"`, run the function, send back a `tool_result` with the matching `tool_use_id`, and print the final answer.
- Ask about **LN-999**. Does Claude report "not found" instead of inventing data?
- Ask "What's the capital of France?" Does it answer **without** calling the tool?

**Exercise 2 – Parallel vs sequential calls**
Add `get_payments(loan_id)`. Ask "Compare LN-001 and LN-002" and print each response's tool calls. Does Claude call both tools in one turn?

**Exercise 3 – The full loop**
Turn it into a `while` loop with `MAX_TURNS`, handling several tool calls per turn. Return errors with `is_error: True` and check that Claude recovers.

**Exercise 4 – Token cost of tools**
Print `usage.input_tokens` with and without the `tools` parameter. How many tokens do your tool definitions cost on every call?
