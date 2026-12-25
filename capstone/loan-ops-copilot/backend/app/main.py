"""Loan Ops Copilot backend: the FastAPI loan service from the Python course build.

Later courses add Claude (Course 2), the MCP server (Course 3), policy Q&A (Course 4),
the exception review agent (Course 5), evals (Course 6) and deployment (Course 7).
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Loan Ops Copilot")


class Loan(BaseModel):
    loan_id: str = Field(pattern=r"^L-\d{4}$")
    borrower: str
    balance: float = Field(ge=0)
    status: str = "current"


LOANS: dict[str, Loan] = {}      # in-memory store for now; becomes Postgres later


@app.post("/loans", status_code=201)
async def create_loan(loan: Loan) -> Loan:
    LOANS[loan.loan_id] = loan
    return loan


@app.get("/loans/{loan_id}")
async def get_loan(loan_id: str) -> Loan:
    if loan_id not in LOANS:
        raise HTTPException(status_code=404, detail=f"Loan {loan_id} not found")
    return LOANS[loan_id]
