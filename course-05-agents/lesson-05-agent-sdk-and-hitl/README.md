# Lesson 5 · Agent SDK and HITL

Part of [Course 5: Agents](../README.md).


### The Claude Agent SDK

Writing the loop yourself is great for learning. In production, the Claude Agent SDK gives you the same agent loop that powers Claude Code. You define tools with a decorator, and bundle them into an in-process MCP server. The options set the system prompt, the tools, and the limits: maximum turns and a maximum budget in dollars. Allowed tools are pre-approved, so read-only lookups run freely. Every other tool goes through your approval function. Then you call query, and stream back the agent's messages.

```python
from claude_agent_sdk import query, ClaudeAgentOptions, tool, create_sdk_mcp_server

@tool("get_loan", "Look up one loan by ID (L-####)", {"loan_id": str})
async def get_loan(args):
    return {"content": [{"type": "text", "text": json.dumps(LOANS[args["loan_id"]])}]}

loans = create_sdk_mcp_server("loans", tools=[get_loan, record_payment])
options = ClaudeAgentOptions(
    system_prompt=SYSTEM,
    mcp_servers={"loans": loans},
    allowed_tools=["mcp__loans__get_loan"],     # pre-approved reads
    max_turns=15, max_budget_usd=0.50,
    can_use_tool=approve,                        # everything else asks
)
async for message in query(prompt="Review exception EX-204", options=options):
    print(message)
```

### Human-in-the-loop approval

Here's the approval function. Before any write, like recording a payment, it sends the exact request to a human reviewer, through your UI or a work queue. If they approve, the tool runs. If they reject it, the agent receives the reason, and can adjust its plan. This is how you keep people in control of anything that changes real records.

```python
from claude_agent_sdk import PermissionResultAllow, PermissionResultDeny

async def approve(tool_name, tool_input, context):
    if tool_name == "mcp__loans__record_payment":
        decision = await ask_reviewer(tool_name, tool_input)   # UI or queue
        if not decision.approved:
            return PermissionResultDeny(message=decision.reason)
    return PermissionResultAllow()
```

### Failure modes to plan for

Every agent fails sometimes, so plan for the common failures. Loops and repeated calls are stopped by turn, cost and repeat limits. Invented tool inputs are caught by strict schemas and server-side validation. Agents sometimes claim they're done too early, so require a structured result, and check it. Text in an email or a note can try to hijack the agent. Least privilege and approvals limit the damage. And scope creep is controlled with narrow tools and clear instructions.

| Failure | Defense |
| --- | --- |
| Loops and repeats | turn, cost and repeat limits |
| Invented tool inputs | strict schemas + server validation |
| Claims done too early | structured result + checks |
| Prompt injection in data | least privilege, approvals |
| Scope creep | narrow tools and clear instructions |

### Production checklist

Here's a production checklist. Pre-approve read-only tools, and require a person for writes. Set budgets for turns, dollars and time. Trace every step, so runs can be replayed. Provide a clear escalation path to a human queue. And test the agent on real past cases before launch. That's the next course: evals.

- Read-only tools pre-approved; writes need a person
- Budgets: turns, dollars, time
- Every step traced and replayable
- Escalation path to a human queue
- Evals on real past cases before launch

### Hooks: hard rules in code

Hooks let you enforce hard rules in code, at specific points in the agent loop. This pre tool use hook runs before every record payment call. If the amount is over ten thousand dollars, it denies the call, with a reason the agent can see. Unlike instructions in a prompt, the model can't talk its way around a hook. Use hooks for limits, redaction, and logging that must always happen.

```python
from claude_agent_sdk import HookMatcher

async def payment_limit(input_data, tool_use_id, context):
    if input_data["tool_input"].get("amount", 0) > 10_000:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Over $10,000 needs manual processing"}}
    return {}

options = ClaudeAgentOptions(hooks={"PreToolUse": [
    HookMatcher(matcher="mcp__loans__record_payment", hooks=[payment_limit])]})
```

### Permission modes (selected)

The SDK also has permission modes. Default asks before running any tool that isn't pre-approved. Plan mode lets the agent work out a plan, without taking actions, which is great for reviewing its approach first. Accept edits automatically accepts file edits, which suits coding agents. And bypass permissions skips the checks entirely. Never use it with real customer data.

| Mode | Behavior |
| --- | --- |
| default | asks before tools that aren't pre-approved |
| plan | plans without taking actions |
| acceptEdits | auto-accepts file edits |
| bypassPermissions | skips checks: never in production |

### Designing the reviewer screen

Human in the loop only works if the reviewer's screen is well designed. Show the proposal in one sentence. Show the evidence, with links to the loan records and the policy. Show exactly what will change, before and after, so nothing is a surprise. Require a reason for every approval or rejection. Those reasons become valuable training and eval data. And escalate automatically if nobody reviews it in time.

- The proposal in one sentence
- Evidence with links to records and policy
- Exactly what will change: before → after
- Approve / reject, with a required reason
- Auto-escalate if not reviewed in time

### Testing agents

Agents need testing like any other software, with a few twists. Replay real past cases, using recorded tool responses, so runs are repeatable. Use fake tools in tests, so nothing real is ever written. Grade the outcome, and the path: which tools it used, how many turns, and what it cost. And inject failures on purpose: timeouts, bad data, and prompt injection attempts. You'll go much deeper in the evals course.

- Replay real past cases with recorded tool data
- Use fake tools: no real writes in tests
- Grade the outcome and the path (tools, cost)
- Inject failures: timeouts, bad data, injected text

### Quick check

**Which enforces a rule the model cannot talk its way around?**

- A. A line in the system prompt
- B. A PreToolUse hook in code
- C. A longer description
- D. A higher effort level

<details><summary>Answer</summary>

**B.** Hooks run in your code before the tool executes.

</details>
