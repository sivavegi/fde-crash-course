# Lesson 2 · Designing tools

Part of [Course 3: Tools and MCP](../README.md).


### Descriptions are prompts

Claude decides what to call based only on the name, the description and the schema. So treat them like a prompt. Use specific names, like get payments, not get data. Name parameters precisely. A parameter called query invites Claude to pass anything, like a borrower's name. Say what the tool does and what it returns. And say what it can't do. That one sentence stops Claude from guessing, and makes it ask the user instead.

| Vague | Good |
| --- | --- |
| name: get_data | name: get_payments |
| param: query | param: loan_id  (L-####) |
| "Gets data." | "Lists payments for one loan" |
| (no limits stated) | "Can't search by borrower name" |

### strict mode and enums

Two features make inputs reliable. An enum limits a field to a fixed list of values, so Claude can't invent a status. And strict true guarantees the input matches your schema: the right types, no extra fields, nothing missing. But strict only checks the shape. A loan id like L nine nine nine nine is a perfectly valid string, and it still doesn't exist. So your own code must still validate the meaning.

```python
{
    "name": "get_loans_by_status",
    "description": "List loan IDs with a given status.",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {"status": {"type": "string",
                                "enum": ["current", "30_days_past_due"]}},
        "required": ["status"],
        "additionalProperties": False,
    },
}
```

> ('strict checks shape · your code still checks meaning', '#38bdf8', 0)

### tool_choice

Tool choice controls whether Claude uses tools. Auto is the default. Claude decides for itself. Any forces Claude to call one of your tools. Tool forces one specific tool. That's handy for pulling structured data out of text. And none turns tools off. One caution: some larger models don't accept forced tool use, so check the docs for the model you're using.

| Setting | Effect |
| --- | --- |
| {"type": "auto"} | Claude decides (default) |
| {"type": "any"} | Must call some tool |
| {"type": "tool", "name": ...} | Must call this tool |
| {"type": "none"} | No tools allowed |

### Tool design checklist

Here's a checklist for good tools. Design around tasks, not around your API. Three clear tools beat twenty thin wrappers. Return only the fields the model needs, because every token you return costs money and attention. Make error messages useful, like loan not found, use the format L dash four digits. Limit big results, so one call can't return ten thousand rows. Keep reading and writing in separate tools, so you can protect the dangerous ones. And always put today's date in the prompt. Without it, the model guesses the year.

- Design for tasks, not API endpoints: fewer, clearer tools
- Return only what the model needs, not whole database rows
- Write helpful error messages: what failed and how to fix it
- Paginate or limit big results
- Keep read tools and write tools separate
- Put today's date in the prompt; the model has no clock

### Worked example: fixing a weak tool

Let's fix a weak tool step by step. Before, it was called lookup. After, get payments, so Claude knows exactly what it does. The vague query parameter becomes loan id, with the expected format, so Claude can't pass a borrower's name. A mystery number n becomes limit, with a sensible range and a default. The description now says what the tool returns, and in what order, and, crucially, what it can't do. Small wording changes like these often fix more bugs than any amount of code.

| Before | After |
| --- | --- |
| name: lookup | name: get_payments |
| param: query (string) | param: loan_id, pattern L-#### |
| param: n (int) | param: limit (1–50, default 10) |
| "Looks things up." | "Lists recent payments for one loan, |
| returns: everything |  newest first. Can't search by name." |

### Error messages the model can act on

When a tool fails, the error message is read by the model, so write it for the model. Error tells Claude nothing. Loan L ninety nine not found, IDs look like L one zero zero two, tells it exactly how to fix the call. Invalid input becomes limit must be between one and fifty, and you sent five hundred. A raw server error becomes a plain sentence that says whether retrying makes sense. And an empty result should say what it means, not dump a stack trace. With good messages, Claude corrects itself instead of giving up.

| Unhelpful | Helpful |
| --- | --- |
| "Error" | "L-99 not found; use L-####" |
| "Invalid input" | "limit must be 1–50 (got 500)" |
| "500 Server Error" | "Payments timed out; retry" |
| (stack trace) | "No payments since Jan 1" |

### Keep tool results small

Tool results go straight into the context, so keep them small. This version returns only three fields per payment, instead of every column in the table. It caps the limit at fifty, no matter what the model asks for. And it tells the model when results were cut off, so it knows to ask for more if it needs them. Smaller results mean lower cost, faster answers, and fewer chances for the model to get distracted.

```python
FIELDS = ("date", "amount", "status")

def get_payments(loan_id: str, limit: int = 10) -> dict:
    rows = db.payments(loan_id, order="date desc", limit=min(limit, 50))
    return {
        "loan_id": loan_id,
        "payments": [{k: r[k] for k in FIELDS} for r in rows],
        "truncated": len(rows) == min(limit, 50),
    }
```

### Split or merge tools?

How many tools should you have? Let real usage tell you. If two tools are almost always called together, merge them into one tool that does the whole task. If one tool has a mode flag and secretly does five different things, split it, so each tool has one clear job. If the model keeps choosing the wrong tool, the names and descriptions are probably too similar. Make the difference obvious. And when an agent has a very large number of tools, choosing gets harder. Group them by task, or hand some work to sub-agents, which you'll learn in the Agents course.

| Signal | Do this |
| --- | --- |
| Two tools always called together | merge into one task tool |
| One tool with a 'mode' flag doing 5 things | split it up |
| Model keeps picking the wrong tool | rename and sharpen descriptions |
| 20+ tools in one agent | group them or use sub-agents |

### Quick check

**A tool returns "Error" when a loan isn't found. What's the best improvement?**

- A. Remove the error
- B. Return a message saying what failed and the valid ID format
- C. Raise max_tokens
- D. Use tool_choice any

<details><summary>Answer</summary>

**B.** The model reads the error; a specific, fixable message lets it correct the call.

</details>
