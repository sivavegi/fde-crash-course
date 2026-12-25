"""Lesson 1 · Tool-use loop: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Defining a tool
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# What Claude sends back
# ----------------------------------------------------------------------

response = client.messages.create(model=MODEL, max_tokens=1024,
                                  tools=tools, messages=messages)
response.stop_reason

for block in response.content:
    if block.type == "tool_use":
        print(block.id, block.name, block.input)

# Output:
#   tool_use
#   toolu_01A09q... get_loan {'loan_id': 'L-1002'}

# ----------------------------------------------------------------------
# Sending the result back
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Worked example: the full message history
# ----------------------------------------------------------------------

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
