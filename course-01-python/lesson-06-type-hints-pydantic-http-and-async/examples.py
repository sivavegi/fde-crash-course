"""Lesson 6 · Type Hints, Pydantic, HTTP and async: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Type hints
# ----------------------------------------------------------------------

def monthly_interest(amount: float, rate: float, months: int = 12) -> float:
    return amount * rate / months

ids: list[str] = ["LN-001", "LN-002"]
amount_by_id: dict[str, int] = {"LN-001": 250000}
score: int | None = None

def log(msg: str) -> None: ...

# ----------------------------------------------------------------------
# Pydantic: validated models
# ----------------------------------------------------------------------

from pydantic import BaseModel, ValidationError

class Loan(BaseModel):
    loan_id: str
    amount: int
    status: str = "Active"

print(Loan(loan_id="LN-001", amount="250000").amount + 1)
try:
    Loan(loan_id="LN-002", amount="abc")
except ValidationError as e:
    print(e.errors()[0]["msg"])

# Output:
#   250001
#   Input should be a valid integer, unable to parse string as an integer

# ----------------------------------------------------------------------
# Field rules, and data in and out
# ----------------------------------------------------------------------

from pydantic import Field

class Loan(BaseModel):
    loan_id: str = Field(pattern=r"^LN-\d{3}$")
    amount: int = Field(gt=0)
    rate: float = Field(ge=0, le=0.30)

loan = Loan.model_validate({"loan_id": "LN-001", "amount": 5000, "rate": 0.07})
loan.model_dump()           # back to a dict
loan.model_dump_json()      # to JSON text
Loan.model_json_schema()    # JSON Schema

# ----------------------------------------------------------------------
# HTTP calls with httpx
# ----------------------------------------------------------------------

import httpx

try:
    r = httpx.get("https://api.example.com/loans/LN-001", timeout=10)
    r.raise_for_status()
    loan = r.json()
except httpx.HTTPStatusError as e:
    print("Server said:", e.response.status_code)
except httpx.RequestError:
    print("Network problem")

# ----------------------------------------------------------------------
# async and await
# ----------------------------------------------------------------------

import asyncio

async def get_status(loan_id: str) -> str:
    await asyncio.sleep(0.1)          # stand-in for a network call
    return f"{loan_id}: current"

print(get_status("LN-001"))           # forgot to await
print(asyncio.run(get_status("LN-001")))

# Output:
#   <coroutine object get_status at 0x...>
#   LN-001: current

# ----------------------------------------------------------------------
# Running calls together
# ----------------------------------------------------------------------

async def main():
    ids = ["LN-001", "LN-002", "LN-003"]
    results = await asyncio.gather(*(get_status(i) for i in ids))
    print(results)

asyncio.run(main())

# Output:
#   ['LN-001: current', 'LN-002: current', 'LN-003: current']
