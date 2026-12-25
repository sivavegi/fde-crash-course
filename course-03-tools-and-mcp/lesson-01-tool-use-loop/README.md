# Lesson 1 · Tool-use loop

Part of [Course 3: Tools and MCP](../README.md).


### How tool use works

Here's the big idea. Claude never runs your code itself. Your app sends the question, along with a list of tools Claude is allowed to use. If Claude needs data, it doesn't guess. It replies with a request: please call get loan, with this loan id. Your code runs the function, and sends the result back. Claude reads the result, and either answers, or asks for another tool. You keep looping as long as the stop reason is tool use. That's the whole pattern.

**Your app** (sends question + tool list) → **Claude** (replies: call get_loan) → **Your code** (runs get_loan()) → **Claude** (reads the result, answers)

Loop: repeat while stop_reason == "tool_use"

### Defining a tool

A tool definition has three parts. A name, which is how Claude refers to it. A description, which tells Claude what the tool does and when to use it. And an input schema, written in JSON Schema, which describes the arguments. Claude reads all three to decide whether to call the tool, and with what input. So the description is really a prompt.

```python
tools = [{
    "name": "get_loan",
    "description": "Look up one loan by its exact ID (format L-####). "
                   "Returns borrower, balance, rate and status.",
    "input_schema": {
        "type": "object",
        "properties": {"loan_id": {"type": "string", "description": "e.g. L-1001"}},
        "required": ["loan_id"],
    },
}]
```

### What Claude sends back

When Claude wants a tool, the response has a stop reason of tool use. The content contains a tool use block, with three fields. An id, which you'll need to match up the result. The name of the tool. And the input, which arrives as a ready-made Python dictionary.

```python
response = client.messages.create(model=MODEL, max_tokens=1024,
                                  tools=tools, messages=messages)
response.stop_reason

for block in response.content:
    if block.type == "tool_use":
        print(block.id, block.name, block.input)
```

Output:

```
tool_use
toolu_01A09q... get_loan {'loan_id': 'L-1002'}
```

### Sending the result back

First, append Claude's turn to the history, exactly as it came back. Then run each requested tool. A dictionary of tool names to functions makes the dispatch clean. Each result goes back as a tool result block, with the same tool use id. If a tool fails, don't crash. Send the error back with is error set to true, so Claude can explain or try again. And note that the results go back in a user message. There's no special tool role.

```python
messages.append({"role": "assistant", "content": response.content})

results = []
for block in response.content:
    if block.type == "tool_use":
        try:
            output = TOOL_MAP[block.name](**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id,
                            "content": json.dumps(output)})
        except Exception as e:
            results.append({"type": "tool_result", "tool_use_id": block.id,
                            "content": str(e), "is_error": True})

messages.append({"role": "user", "content": results})
```

### Patterns to remember

A few patterns to remember. When calls don't depend on each other, Claude can ask for several at once. Send all the results back together, in one message. When one call depends on another, like finding loan ids before checking payments, Claude calls them one after the other. Always cap the loop with a maximum number of turns, so a confused model can't loop forever. And remember that every turn resends the history and the tool definitions, so long loops get expensive.

- Parallel calls: several tool_use blocks, one user message with all results
- Sequential calls: Claude needs one result before the next call
- Cap the loop: for turn in range(MAX_TURNS)
- Every turn resends history + tool definitions: tokens grow

### Worked example: the full message history

Let's look at the complete message history for one question, because seeing it laid out makes the loop click. First, the user's question: is L one zero zero two past due? Second, Claude's turn. Instead of text, it contains a tool use block, with an id, the tool name, and the input. Third, a user message that carries the tool result. Notice the tool use id matches the id Claude gave us. When we send this whole list back, Claude has the data it asked for. The stop reason is now end turn, and it answers in plain English. Every agent you'll ever build is just this pattern, repeated.

```python
messages = [
  {"role": "user", "content": "Is L-1002 past due?"},
  {"role": "assistant", "content": [
      {"type": "tool_use", "id": "toolu_01", "name": "get_loan",
       "input": {"loan_id": "L-1002"}}]},
  {"role": "user", "content": [
      {"type": "tool_result", "tool_use_id": "toolu_01",
       "content": "{\"status\": \"30_days_past_due\", \"balance\": 80000.0}"}]},
]
# Next call -> stop_reason "end_turn":
# "Yes. L-1002 is 30 days past due, with a balance of $80,000."
```

### Common mistakes

Here are the mistakes people make most often with the tool loop. Forgetting to append Claude's turn before the results. The API rejects the request, because each tool result must answer a tool use from the previous message. Sending each result in its own message. When Claude asks for several tools at once, all of the results go back together, in a single user message. Letting a tool exception crash the program. Catch it, and send it back as an error, so Claude can recover. Looping forever. Always cap the number of turns. And assuming the first content block is text. Responses can start with thinking or tool use blocks, so always filter by type.

| Mistake | Fix |
| --- | --- |
| Not appending Claude's turn | append response.content first |
| One message per tool result | all results in one user message |
| Letting a tool exception crash | return it with is_error: True |
| while True with no cap | for turn in range(MAX_TURNS) |
| Assuming content[0] is text | filter blocks by type |

### Tool use in a bank: read first

A few practical notes for using tools in a bank. Start with read-only tools. A wrong answer from a lookup is easy to catch. A wrong write is not. Return only the fields the task needs, and mask sensitive values like account numbers before they ever reach the model. Log every tool call: who asked the question, which tool ran with what input, and what came back. Auditors will ask for this. And once you understand the loop, you don't always have to write it by hand. The Python SDK also includes a tool runner that runs the loop for you. Writing it yourself first means you'll know exactly what it's doing.

- Start with read-only tools: get_loan, get_payments
- Return only fields the task needs; mask account numbers
- Log every tool call: who asked, what ran, what came back
- The Python SDK also offers a tool runner that runs the loop for you

### Parallel vs sequential, side by side

Here's how to predict which pattern you'll get. Ask for the status and last payment of one known loan, and the two lookups don't depend on each other. So Claude asks for both tools in the same response. Ask for the last payment of every past due loan, and Claude first has to find which loans those are, before it can ask for payments. Parallel requests come back as several tool use blocks in one response. Sequential ones arrive one response at a time. That's two API calls versus three. Your code handles both the same way, but parallel calls are faster and cheaper, which matters when you're paying per call.

| Parallel | Sequential |
| --- | --- |
| one loan, already known | loans not known yet |
| get_loan + get_payments | list IDs, then payments |
| 1 response, 2 tool_use | 2 responses in a row |
| 2 API calls | 3 API calls |

### Quick check

**Claude asks for get_loan and get_payments in one response. How do you send the results back?**

- A. Two separate user messages
- B. One user message with both tool_result blocks
- C. In the system prompt
- D. As assistant text

<details><summary>Answer</summary>

**B.** All results for that turn go back together, each matched by tool_use_id.

</details>
