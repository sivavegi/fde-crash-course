"""Lesson 5 · Agent SDK and HITL: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# The Claude Agent SDK
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Human-in-the-loop approval
# ----------------------------------------------------------------------

from claude_agent_sdk import PermissionResultAllow, PermissionResultDeny

async def approve(tool_name, tool_input, context):
    if tool_name == "mcp__loans__record_payment":
        decision = await ask_reviewer(tool_name, tool_input)   # UI or queue
        if not decision.approved:
            return PermissionResultDeny(message=decision.reason)
    return PermissionResultAllow()

# ----------------------------------------------------------------------
# Hooks: hard rules in code
# ----------------------------------------------------------------------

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
