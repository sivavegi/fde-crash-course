"""Lesson 4 · Building an MCP server: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A minimal server (MCP Python SDK v2)
# ----------------------------------------------------------------------

# pip install "mcp>=2"
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("loan-ops")

@mcp.tool()
def get_loan(loan_id: str) -> dict:
    """Look up one loan by its exact ID (format L-####)."""
    if loan_id not in LOANS:
        raise ToolError(f"Loan {loan_id} not found")
    return LOANS[loan_id]

if __name__ == "__main__":
    mcp.run(transport="stdio")

# ----------------------------------------------------------------------
# Resources and prompts
# ----------------------------------------------------------------------

@mcp.resource("policy://collections")
def collections_policy() -> str:
    """The bank's collections policy."""
    return Path("policy.txt").read_text()

@mcp.prompt()
def delinquency_summary(loan_id: str) -> str:
    """Summarize delinquency for one loan."""
    return f"Summarize the delinquency status of loan {loan_id} for a credit officer."

# ----------------------------------------------------------------------
# Testing and connecting
# ----------------------------------------------------------------------

# Explore the server in a browser UI
npx @modelcontextprotocol/inspector python loan_server.py

# Add it to Claude Code
claude mcp add loan-ops -- python loan_server.py

# Run as a web service instead of a local process
mcp.run(transport="streamable-http")

# ----------------------------------------------------------------------
# Return typed results
# ----------------------------------------------------------------------

from pydantic import BaseModel

class Loan(BaseModel):
    loan_id: str
    balance: float
    status: str

@mcp.tool()
def get_loan(loan_id: str) -> Loan:
    """Look up one loan by its exact ID (format L-####)."""
    row = load_loan(loan_id)
    return Loan(**row)

# Clients receive structured_content plus an output schema

# ----------------------------------------------------------------------
# A tidy project layout
# ----------------------------------------------------------------------

loan_ops_mcp/
  server.py          # MCPServer, decorators only
  loans.py           # business logic, plain functions
  db.py              # database access (read-only role)
  tests/
    test_loans.py    # pytest on plain functions
  pyproject.toml
  .env.example       # LOAN_DB_URL=..., never real secrets

# ----------------------------------------------------------------------
# Serving over HTTP for a team
# ----------------------------------------------------------------------

# server.py
if __name__ == "__main__":
    mcp.run(transport="streamable-http")   # listens on HTTP

# Put it behind your standard stack:
#  - HTTPS load balancer
#  - OAuth: validate tokens on every request
#  - stateless: run 2+ instances for availability
#  - health checks, logs and metrics like any API
