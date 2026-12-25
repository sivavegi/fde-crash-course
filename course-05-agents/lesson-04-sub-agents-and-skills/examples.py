"""Lesson 4 · Sub-agents and skills: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Skills
# ----------------------------------------------------------------------

skills/exception-review/
  SKILL.md
  checklist.md
  scripts/payment_diff.py

# SKILL.md
---
name: exception-review
description: Investigate a loan payment exception and propose a fix.
---
1. Load the loan and the last 6 payments.
2. Compare scheduled vs received; run scripts/payment_diff.py.
3. Follow checklist.md before proposing any fix.

# ----------------------------------------------------------------------
# Defining a sub-agent (Agent SDK)
# ----------------------------------------------------------------------

from claude_agent_sdk import AgentDefinition

options = ClaudeAgentOptions(
    agents={
        "payments-analyst": AgentDefinition(
            description="Summarizes a loan's payment history.",
            prompt="Analyze payments. Return at most 5 bullets.",
            tools=["mcp__loans__get_payments"],
        ),
    },
    ...
)

# ----------------------------------------------------------------------
# A lead agent's delegation prompt
# ----------------------------------------------------------------------

LEAD = """You own one payment exception from start to finish.
Delegate heavy reading:
- payments-analyst: payment history -> at most 5 bullets
- policy-researcher: relevant policy sections -> quotes + section numbers
Run them in parallel when both are needed.
Check their findings against the loan record before concluding.
Finish with: cause, evidence, one proposed fix, confidence (high/med/low).
If confidence is low, escalate instead of guessing."""
