# Day 18 · MCP architecture

Part of [Course 3: Tools and MCP](../README.md).


### The problem MCP solves

Imagine three AI apps that all need loan data, payments and the policy manual. Without a standard, every app builds every integration itself. Three apps and ten systems means thirty custom integrations to build and maintain. The Model Context Protocol, or MCP, fixes this. You write each integration once, as an MCP server. Then any app that speaks MCP can use it. It's a lot like how the language server protocol lets one language server work in every code editor.

- Every app re-implements every integration
- 3 apps × 10 systems = 30 custom integrations
- MCP: write each integration once, as a server
- Any MCP-compatible app can use it

### Hosts, clients and servers

MCP has three roles. The host is the AI application the user works in, like Claude Code, or your own Loan Ops Copilot. Inside the host, a client manages the connection to one server. The server exposes capabilities, and it's the part you'll build. Behind the server sit the real systems: the loan database, the policy files, and so on.

**Host** (Claude Desktop, Claude Code, your app) → **Client** (one connection per server) → **Server** (loan-ops: tools, resources, prompts) → **Systems** (loan database, policy files)

### What a server offers

A server can offer three kinds of things. Tools are functions the model decides to call, exactly like the tools from day sixteen. Resources are data the app attaches as context, like the collections policy. And prompts are reusable templates that the user picks, like summarize delinquency for a loan.

| Feature | Who decides to use it |
| --- | --- |
| Tools | The model: get_loan, record_payment |
| Resources | The app: policy manual as context |
| Prompts | The user: "Summarize delinquency" |

### Messages and transports

Under the hood, clients and servers exchange JSON RPC messages. Tools list asks a server what tools it has, and tools call runs one. There are two transports. With standard I/O, the server runs as a local process on your machine. It's the simplest way to start. With Streamable HTTP, the server runs as a web service, which is what you'd deploy for a team. The current spec is stateless. Each request carries its own details, so any server instance behind a load balancer can handle it.

```python
// JSON-RPC 2.0 request from client to server
{"jsonrpc": "2.0", "id": 1, "method": "tools/call",
 "params": {"name": "get_loan", "arguments": {"loan_id": "L-1002"}}}

# Transports
stdio            -> server runs as a local child process
Streamable HTTP  -> server runs as a web service (e.g. Azure)
```

### Key points

Let's lock in the key points. MCP standardizes how tools are discovered and called. It doesn't replace the tool-use loop. The host still runs that loop with Claude, exactly like on day sixteen. The spec requires hosts to get the user's consent before invoking tools. And descriptions from a server you don't trust should be treated as untrusted input.

- MCP standardizes discovery (tools/list) and calls (tools/call)
- The host still runs the tool-use loop with Claude
- Hosts must get user consent before invoking tools
- Treat tool descriptions from unknown servers as untrusted

### How a host uses an MCP server

Let's follow what a host actually does with an MCP server. When it starts, it connects to each configured server. It calls tools list, to learn what each server offers. It passes those tool definitions to Claude, exactly like the tools list from day sixteen. When Claude asks for a tool, the host sends a tools call request to the right server. And the server's result goes back to Claude as a tool result. So MCP slots neatly into the loop you already know.

**Start** (host connects to servers) → **tools/list** (learn available tools) → **Claude** (gets tool definitions) → **tools/call** (host runs Claude's request) → **Result** (goes back to Claude)

### Local vs remote servers

MCP servers come in two flavors. A local server runs on the user's own machine, as a child process of the host. It uses credentials from that machine's environment. It serves one user at a time. That makes local servers great for developer tools. Remote servers run as shared services, use OAuth tokens, and apply each user's permissions. That's the right fit for company systems like loan servicing.

| Local (stdio) | Remote (HTTP) |
| --- | --- |
| runs on the user's machine | runs as a shared service |
| uses local credentials | uses OAuth access tokens |
| one user | many users, per-user permissions |
| great for dev tools | great for company systems |

### Trust and the MCP ecosystem

There's a large ecosystem of public MCP servers, for things like code hosting, databases and chat tools. Quality and safety vary a lot. Remember that a server sees whatever data the host sends it. A malicious server could even put instructions inside its tool descriptions, hoping the model follows them. That's why the spec says to treat descriptions from untrusted servers as untrusted. In a bank, expect an allow list of approved, internally reviewed servers, just like approved software packages.

- Thousands of public servers exist; quality varies
- A server can see the data you send it
- Tool descriptions can contain injected instructions
- In a bank: approved, internally reviewed servers only

### Resources and prompts in practice

Tools get most of the attention, but resources and prompts are useful too. A resource like policy://collections can be attached as context whenever the conversation is about collections. Resource templates take parameters, so loan colon slash slash, then a loan id, /summary, can serve a summary for any loan. A prompt packages a proven workflow, like drafting a delinquency letter, so every analyst gets the same quality. Each host decides how to present them, for example as menu items or mentions, so check how your target host displays them.

- Resource: policy://collections, attached when relevant
- Resource templates: loan://{loan_id}/summary
- Prompt: "Draft a delinquency letter for {loan_id}"
- Hosts decide how to show them: menus, mentions, auto-attach

### Quick check

**Which MCP request does a host send to learn what a server can do?**

- A. tools/call
- B. tools/list
- C. resources/delete
- D. initialize_model

<details><summary>Answer</summary>

**B.** tools/list returns the server's tool definitions, which the host passes to Claude.

</details>
