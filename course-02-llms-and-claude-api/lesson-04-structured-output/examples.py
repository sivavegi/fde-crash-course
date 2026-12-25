"""Lesson 4 · Structured output: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# parse() with Pydantic
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Designing the schema
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Extract with Claude, decide with code
# ----------------------------------------------------------------------

for c in loan.covenants:
    if c.actual is None:
        status = "MISSING"
    elif c.comparison == "minimum":
        status = "BREACH" if c.actual < c.required else "OK"
    else:
        status = "BREACH" if c.actual > c.required else "OK"
    print(c.name, status)

# ----------------------------------------------------------------------
# Without Pydantic: a raw JSON schema
# ----------------------------------------------------------------------

response = client.messages.create(
    model=MODEL, max_tokens=2000, messages=msgs,
    output_config={"format": {"type": "json_schema", "schema": {
        "type": "object",
        "properties": {"loan_id": {"type": "string"}, "amount": {"type": "number"}},
        "required": ["loan_id", "amount"],
        "additionalProperties": False}}},
)

# ----------------------------------------------------------------------
# Handling failures
# ----------------------------------------------------------------------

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
