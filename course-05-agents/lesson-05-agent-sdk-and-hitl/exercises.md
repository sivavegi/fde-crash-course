# Exercises · Lesson 5 · Agent SDK and HITL

Run each one and compare with the expected output.

**Exercise 1 – Claude Agent SDK**
Build the exception review agent with `query`, your loan tools as an in-process MCP server, `max_turns` and `max_budget_usd`.

**Exercise 2 – Human in the loop**
Use a permission callback so any write tool needs approval. Deny one call and check that the agent adapts.

**Exercise 3 – Hooks**
Add a PreToolUse hook that blocks payments above a limit and logs every tool call.
