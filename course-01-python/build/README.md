# Build

Part of [Course 1: Python](../README.md).

The build: your first FastAPI loan service, which becomes the backend of Loan Ops Copilot.

### The data model

Here's the service, and it uses almost everything from this course. We create a FastAPI app. A Pydantic model describes and validates every loan: the id must match a pattern, and the balance can't be negative. For now, loans live in a dictionary in memory. Later in the course, this becomes a real Postgres database.

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Loan(BaseModel):
    loan_id: str = Field(pattern=r"^L-\d{4}$")
    borrower: str
    balance: float = Field(ge=0)
    status: str = "current"

LOANS: dict[str, Loan] = {}      # in-memory store for now
```

### The endpoints

Now the endpoints. Type hints on each function tell FastAPI what comes in and what goes out. The incoming loan is validated before your code even runs. The endpoints are async functions. And a missing loan raises an HTTP exception, which FastAPI turns into a 404 response.

```python
@app.post("/loans", status_code=201)
async def create_loan(loan: Loan) -> Loan:
    LOANS[loan.loan_id] = loan
    return loan

@app.get("/loans/{loan_id}")
async def get_loan(loan_id: str) -> Loan:
    if loan_id not in LOANS:
        raise HTTPException(status_code=404, detail=f"Loan {loan_id} not found")
    return LOANS[loan_id]
```

### What happens when you call it

Here's how the service behaves. Posting a valid loan returns 201, created. Getting that loan returns 200, with the loan. Asking for a loan that doesn't exist returns 404, with a clear message. And posting bad data returns 422, listing both problems: the id format, and the negative balance. You didn't write any validation code. Pydantic did it.

| Request | Response |
| --- | --- |
| POST /loans  {valid loan} | 201 Created + the loan |
| GET /loans/L-1002 | 200 OK + the loan |
| GET /loans/L-9999 | 404 "Loan L-9999 not found" |
| POST /loans  {id: "X1", balance: -5} | 422 with 2 validation errors |

### Done when...

You're done when these are true. The service runs with uvicorn. FastAPI's interactive docs work at /docs, so you can try every endpoint in the browser. Valid loans are saved, and invalid ones get a 422. Missing loans return a clear 404. And a small httpx script tests every endpoint. That's the end of the Python course. Great work, and see you in LLMs and the Claude API!

- Runs with: uvicorn main:app --reload
- Interactive docs work at /docs
- Valid loans save; invalid ones get a 422
- Missing loans return a clear 404
- A small httpx script tests every endpoint


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
