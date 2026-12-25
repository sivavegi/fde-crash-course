# Build

Part of [Course 3: Tools and MCP](../README.md).

The build: a loan operations MCP server for your Loan Ops Copilot.

### What you'll build

Here's the build for this course. Your Loan Ops Copilot will be the host. It connects through an MCP client, to your own loan ops server, written with the Python SDK, which reads and writes the loan data.

**Loan Ops
Copilot** (Angular + FastAPI host) → **MCP client** (inside the host) → **loan-ops
server** (Python SDK v2) → **Loan data** (loans, payments, policy)

### The server's capabilities

The server will have three read tools: get loan, get payments, and get loans by status. One write tool, record payment, with a dry run preview and an idempotency key. The collections policy as a resource, and a delinquency summary prompt.

| Type | Name |
| --- | --- |
| Tool (read) | get_loan, get_payments |
| Tool (read) | get_loans_by_status |
| Tool (write) | record_payment: dry_run + key |
| Resource | policy://collections |
| Prompt | delinquency_summary |

### Done when...

You're done when these are true. Every tool works in the MCP Inspector. Claude Code can answer questions like which loans are past due, using your server. Record payment always previews first, and never posts twice. Bad loan ids return clear error messages. And every write is logged. That's the end of the Tools and MCP course. Great work, and see you in the RAG course!

- All tools work in MCP Inspector
- Claude Code can answer "Which loans are past due?"
- record_payment previews first and never double-posts
- Bad IDs return clear ToolError messages
- Every write is logged with who, what and when


---

This build adds to the capstone. See [capstone/loan-ops-copilot](../../capstone/loan-ops-copilot/README.md).
