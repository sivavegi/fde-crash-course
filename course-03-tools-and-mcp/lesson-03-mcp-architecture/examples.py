"""Lesson 3 · MCP architecture: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Messages and transports
# ----------------------------------------------------------------------

// JSON-RPC 2.0 request from client to server
{"jsonrpc": "2.0", "id": 1, "method": "tools/call",
 "params": {"name": "get_loan", "arguments": {"loan_id": "L-1002"}}}

# Transports
stdio            -> server runs as a local child process
Streamable HTTP  -> server runs as a web service (e.g. Azure)
