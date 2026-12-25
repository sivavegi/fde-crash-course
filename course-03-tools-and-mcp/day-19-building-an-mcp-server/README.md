# Day 19 · Building an MCP server

Part of [Course 3: Tools and MCP](../README.md).


### A minimal server (MCP Python SDK v2)

Here's a complete MCP server, using version two of the official Python SDK. You create an MCP server object, and give it a name. The tool decorator turns a normal function into a tool. The SDK builds the input schema from your type hints, and uses the docstring as the description. So write both carefully. To report a problem, raise a tool error. The client receives it as an error result, not a crash. Finally, run it with the standard I/O transport.

```python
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
```

### Resources and prompts

Resources and prompts use decorators too. A resource has a URI, here policy://collections, and returns the content. The host can attach it as context whenever it's useful. A prompt returns a ready-made message. The user picks it from a menu, and fills in the loan id.

```python
@mcp.resource("policy://collections")
def collections_policy() -> str:
    """The bank's collections policy."""
    return Path("policy.txt").read_text()

@mcp.prompt()
def delinquency_summary(loan_id: str) -> str:
    """Summarize delinquency for one loan."""
    return f"Summarize the delinquency status of loan {loan_id} for a credit officer."
```

### Testing and connecting

To test a server, use the MCP Inspector. It lists your tools, resources and prompts, and lets you call them by hand. To use it from a real host, register it. In Claude Code, that's one command, claude mcp add. Now Claude can call your loan tools, without you writing any tool-use loop yourself. And when you're ready to share it with a team, switch the transport to Streamable HTTP, and deploy it like any web service.

```python
# Explore the server in a browser UI
npx @modelcontextprotocol/inspector python loan_server.py

# Add it to Claude Code
claude mcp add loan-ops -- python loan_server.py

# Run as a web service instead of a local process
mcp.run(transport="streamable-http")
```

### Server-building tips

A few tips. Your type hints and docstrings become the tool definition, so they matter as much as the code. Raise tool errors with messages the model can act on. Start with standard I/O, and move to HTTP when you need to share. And always test with the inspector before connecting a real host.

- Type hints + docstrings become the tool schema
- Raise ToolError with a clear, fixable message
- Start with stdio; move to Streamable HTTP to share
- Test with MCP Inspector before connecting a host

### Return typed results

You can return a Pydantic model from a tool. The SDK publishes an output schema for the tool, and sends the result as structured content. That means clients and models get predictable fields, not free text they have to parse. It also documents your tool's contract, just like a response type on a REST endpoint.

```python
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
```

### Logging and debugging

Debugging an MCP server has one big trap. With the standard I/O transport, stdout carries the protocol messages. A stray print statement corrupts them, and the host disconnects. So log to stderr, using Python's logging module. Keep your business logic in plain functions, and unit test them directly. Use the inspector to see exactly what's being sent. And log the tool name, the input and the timing, but never secrets or full personal data.

| Do | Don't |
| --- | --- |
| log to stderr with logging | print() to stdout on stdio servers |
| unit-test plain functions | only test through a host |
| use MCP Inspector | guess what the host sent |
| log tool name, input, timing | log secrets or full PII |

### A tidy project layout

Here's a tidy way to lay out the project. Server.py holds only the MCP server and the decorators. The real logic lives in plain modules, like loans.py and db.py, which use a read-only database role. Tests run against those plain functions with pytest, no MCP needed. And an example environment file documents the settings, without ever containing real secrets.

```python
loan_ops_mcp/
  server.py          # MCPServer, decorators only
  loans.py           # business logic, plain functions
  db.py              # database access (read-only role)
  tests/
    test_loans.py    # pytest on plain functions
  pyproject.toml
  .env.example       # LOAN_DB_URL=..., never real secrets
```

### Serving over HTTP for a team

When the server is ready for a team, switch to the Streamable HTTP transport. Now it's a web service, and you run it like any other API. Put it behind an HTTPS load balancer. Validate an OAuth token on every request, which is day twenty's topic. Because the current spec is stateless, you can run two or more instances for availability, with health checks, logs and metrics. In the deployment course, you'll put exactly this on AWS.

```python
# server.py
if __name__ == "__main__":
    mcp.run(transport="streamable-http")   # listens on HTTP

# Put it behind your standard stack:
#  - HTTPS load balancer
#  - OAuth: validate tokens on every request
#  - stateless: run 2+ instances for availability
#  - health checks, logs and metrics like any API
```

### Quick check

**Your stdio MCP server keeps disconnecting after you added debug output. Likely cause?**

- A. The model is too small
- B. print() statements writing to stdout
- C. Too many tools
- D. Missing docstrings

<details><summary>Answer</summary>

**B.** On stdio, stdout carries protocol messages. Log to stderr instead.

</details>


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
