"""Lesson 5 · Auth and safe writes: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A safer write tool
# ----------------------------------------------------------------------

@mcp.tool(annotations=ToolAnnotations(
    destructive_hint=False, idempotent_hint=True))
def record_payment(loan_id: str, amount: float, paid_on: str,
                   idempotency_key: str, dry_run: bool = True) -> dict:
    """Record a payment. Call with dry_run=True first."""
    loan = load_loan(loan_id)          # ToolError if missing
    if amount <= 0 or amount > loan["balance"]:
        raise ToolError("Amount must be > 0 and <= balance")
    if dry_run:
        return {"preview": f"Post ${amount:,.2f} to {loan_id}"}
    return post_once(idempotency_key, loan_id, amount, paid_on)

# ----------------------------------------------------------------------
# What an audit record looks like
# ----------------------------------------------------------------------

{
  "time": "2026-12-24T15:04:05Z",
  "user": "analyst.jdoe",
  "tool": "record_payment",
  "input": {"loan_id": "L-1002", "amount": 1200.0, "dry_run": false},
  "idempotency_key": "ex-204-pay-1",
  "approved_by": "supervisor.alee",
  "result": "posted",
  "trace_id": "4bf92f3577b34da6"
}
