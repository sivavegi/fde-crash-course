"""Day 8 · Build: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# The data model
# ----------------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Loan(BaseModel):
    loan_id: str = Field(pattern=r"^L-\d{4}$")
    borrower: str
    balance: float = Field(ge=0)
    status: str = "current"

LOANS: dict[str, Loan] = {}      # in-memory store for now

# ----------------------------------------------------------------------
# The endpoints
# ----------------------------------------------------------------------

@app.post("/loans", status_code=201)
async def create_loan(loan: Loan) -> Loan:
    LOANS[loan.loan_id] = loan
    return loan

@app.get("/loans/{loan_id}")
async def get_loan(loan_id: str) -> Loan:
    if loan_id not in LOANS:
        raise HTTPException(status_code=404, detail=f"Loan {loan_id} not found")
    return LOANS[loan_id]
