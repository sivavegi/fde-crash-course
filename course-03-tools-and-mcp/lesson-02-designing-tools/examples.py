"""Lesson 2 · Designing tools: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# strict mode and enums
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Keep tool results small
# ----------------------------------------------------------------------

FIELDS = ("date", "amount", "status")

def get_payments(loan_id: str, limit: int = 10) -> dict:
    rows = db.payments(loan_id, order="date desc", limit=min(limit, 50))
    return {
        "loan_id": loan_id,
        "payments": [{k: r[k] for k in FIELDS} for r in rows],
        "truncated": len(rows) == min(limit, 50),
    }
