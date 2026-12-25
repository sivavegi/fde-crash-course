# Lesson 4 · Structured output

Part of [Course 2: LLMs and the Claude API](../README.md).


### Why structured output

Many apps need data, not prose. The tempting approach is to just ask for JSON. But reply in JSON breaks in production. You get extra text around it, code fences, missing fields, or fields with slightly different names. Numbers sometimes arrive as strings. Structured outputs solve this by constraining Claude's reply to your schema.

- "Reply in JSON" breaks in production
- Extra text, code fences, missing or renamed fields
- Numbers arrive as strings
- Structured outputs constrain the reply to your schema

### parse() with Pydantic

In Python, the recommended way is messages.parse, with a Pydantic model. You describe the fields you want as a model class. Pass it as the output format. The SDK builds the schema, validates the reply, and hands you a typed object in parsed output. No string parsing, no guessing at field names.

```python
from pydantic import BaseModel

class LoanExtraction(BaseModel):
    loan_id: str
    amount: float
    maturity_date: str

response = client.messages.parse(
    model="claude-haiku-5-5", max_tokens=4000,
    messages=[{"role": "user", "content": f"<memo>{memo}</memo>"}],
    output_format=LoanExtraction,
)
loan = response.parsed_output        # a typed LoanExtraction
```

### Designing the schema

Good schemas follow a few rules. Use nested models for lists of objects, like covenants. Never use a bare dict field, because it has no properties, so Claude can only return empty braces. Use Literal for fixed categories, like minimum or maximum. Allow None for data that might be missing, so the model can say not stated instead of inventing a value. And add field descriptions to remove ambiguity, like whether a rate is a percent or a fraction.

```python
from typing import Literal
from pydantic import Field

class Covenant(BaseModel):
    name: str
    comparison: Literal["minimum", "maximum"]
    required: float
    actual: float | None             # None = not stated

class LoanExtraction(BaseModel):
    loan_id: str
    rate_percent: float = Field(description="Interest rate as a percent, e.g. 7.25")
    covenants: list[Covenant]        # nested model, never a bare dict
```

### Extract with Claude, decide with code

Here's a key principle: extract with Claude, decide with code. Claude pulls the numbers out of the memo. Python then decides whether each covenant is in breach, using simple comparisons. Rules and math are exactly where code is reliable and models aren't. And missing values get their own status, instead of a guess.

```python
for c in loan.covenants:
    if c.actual is None:
        status = "MISSING"
    elif c.comparison == "minimum":
        status = "BREACH" if c.actual < c.required else "OK"
    else:
        status = "BREACH" if c.actual > c.required else "OK"
    print(c.name, status)
```

### Gotchas

A few gotchas. If the stop reason is max tokens, the JSON may be incomplete. If it's a refusal, the output may not match your schema. The API doesn't enforce numeric ranges or string lengths. The Python SDK checks them, so a validation error is still possible. And you can't combine citations with structured output in the same request.

| Watch for | Why |
| --- | --- |
| stop_reason: max_tokens | JSON may be incomplete |
| stop_reason: refusal | output may not match schema |
| min/max/length rules | not enforced by the API |
| Citations + structured output | can't combine: 400 error |

### Quick check

**Why allow `actual: float | None` in the schema?**

- A. It's faster
- B. So the model can say "not stated" instead of inventing a value
- C. None is required by Pydantic
- D. To save tokens

<details><summary>Answer</summary>

**B.** Optional fields prevent made-up values when data is missing.

</details>

### Without Pydantic: a raw JSON schema

If you're not using Pydantic, you can send a raw JSON schema instead. It goes in output config, with the format type set to JSON schema. The schema lists the properties, which ones are required, and disallows extra fields. Pydantic is usually easier in Python, because it builds this schema for you, and validates the result. And model json schema produces exactly this format, which is also what tool definitions use.

```python
response = client.messages.create(
    model=MODEL, max_tokens=2000, messages=msgs,
    output_config={"format": {"type": "json_schema", "schema": {
        "type": "object",
        "properties": {"loan_id": {"type": "string"}, "amount": {"type": "number"}},
        "required": ["loan_id", "amount"],
        "additionalProperties": False}}},
)
```

### Handling failures

Even with structured output, plan for failures. Check the stop reason, and treat anything other than end turn as incomplete. Catch validation errors, which can still happen for things like numeric ranges. Log what went wrong, and send the document to a human queue instead of saving bad data. In a bank, a clean failure is always better than a silent wrong value.

```python
from pydantic import ValidationError

try:
    response = client.messages.parse(model=MODEL, max_tokens=4000,
                                     messages=msgs, output_format=LoanExtraction)
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"Incomplete: {response.stop_reason}")
    loan = response.parsed_output
except ValidationError as e:
    log.warning("Extraction failed validation: %s", e.errors())
    loan = None                      # route to a human queue
```

### Common mistakes

Common structured output mistakes. Parsing JSON out of free text with string tricks. Use structured output instead. Bare dict fields, which come back empty. Use nested models. Making fields required when the data is often missing, which forces the model to invent values. And letting the model do math. Extract the numbers, then compute in Python.

| Mistake | Fix |
| --- | --- |
| Parsing JSON out of free text | use parse() / structured output |
| Bare dict fields | nested models |
| Required fields for optional data | X | None |
| Letting the model do the math | compute in Python |
