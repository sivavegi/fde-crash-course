# Lesson 4 · Sub-agents and skills

Part of [Course 5: Agents](../README.md).


### Sub-agents

A sub-agent is a separate agent, with its own context, that the lead agent delegates to. The lead agent owns the case. It asks one sub-agent to dig through two years of payment history, and another to search the policies. Each one does a lot of reading, but returns only a short summary. So the lead agent's context stays clean.

**Lead agent** (owns the case) → **Payments
sub-agent** (digs through history) → **Policy
sub-agent** (searches policies) → **Lead agent** (combines short summaries)

### When to use sub-agents

Sub-agents aren't always the answer. They're great for independent research tasks that can run in parallel. They shine when there's lots of reading but a short answer. And they let you give each part different tools or permissions. But for tightly connected steps, or quick lookups, one agent is simpler and cheaper.

| Good fit | Poor fit |
| --- | --- |
| Independent research tasks | Tightly coupled steps |
| Lots of reading, short answer | Tasks needing shared state |
| Different tools or permissions | Simple, quick lookups |

### Skills

Skills are another way to give an agent expertise. A skill is a folder of instructions, and optional scripts and reference files, with a file called skill.md. At the top of skill.md, a short name and description tell the agent what the skill is for. Only that short description sits in the context at first. The full instructions load only when the agent decides the skill is relevant. So you can give an agent dozens of skills, without filling its context.

```python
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
```

### Tools, sub-agents and skills

So how do these fit together? A tool is a single action, like looking up a loan. A skill is know how: a repeatable procedure the agent can follow. And a sub-agent is a separate worker, for a separate investigation.

| Use | When |
| --- | --- |
| Tool | a single action: get_loan, record_payment |
| Skill | a repeatable procedure or know-how |
| Sub-agent | a separate investigation, own context |

### Defining a sub-agent (Agent SDK)

In the Agent SDK, you define sub-agents in the options. Each one has a name, and a description that tells the lead agent when to use it. Its own prompt sets its job, including a limit on how much it returns. And its own tool list. This analyst can read payments, and nothing else. The lead agent delegates to it, and gets back only the short summary.

```python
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
```

### Writing a good skill

Here's what separates a strong skill from a weak one. The description must say exactly when to use it, because that's all the agent sees at first. Replace vague advice like be thorough with numbered steps and clear checks. Put deterministic work, like comparing payment amounts, in a script, so it's exact every time. And keep long reference material in separate files, loaded only when needed.

| Weak | Strong |
| --- | --- |
| description: "Exceptions" | "Investigate payment exceptions" |
| "Be thorough." | numbered steps with clear checks |
| Model does the math | scripts/payment_diff.py does it |
| Everything in one file | references loaded only when needed |

### Orchestrating several sub-agents

When you use several sub-agents, a few rules help. Give each one a narrow task that doesn't depend on the others. Say exactly what to return, and how long it should be. Run independent sub-agents in parallel, to save time. Have the lead agent check and combine their results, rather than trusting them blindly. And watch the total cost, because every sub-agent has its own context and its own tokens.

- Give each a narrow, independent task
- Tell each exactly what to return, and how long
- Run independent ones in parallel
- The lead agent checks and combines the results
- Watch total cost: tokens add up across agents

### Common mistakes

Common mistakes here. Using a sub-agent for a tiny lookup. Just call the tool. Not limiting what a sub-agent returns, so it floods the lead agent's context. Writing vague skill descriptions, so the agent never uses the skill, or uses it at the wrong time. And giving sub-agents write access. Keep writes in one place, behind approvals.

| Mistake | Fix |
| --- | --- |
| Sub-agents for tiny lookups | just call the tool |
| No output limit | "at most 5 bullets" |
| Vague skill descriptions | say exactly when to use it |
| Sub-agents with write access | keep writes in the lead + approvals |

### A lead agent's delegation prompt

Here's how a lead agent's instructions can describe delegation. It owns the case from start to finish. It knows which sub-agent does what, and exactly what each one returns. It runs them in parallel when both are needed, and checks their findings against the loan record. And it finishes with a fixed structure, including its confidence, escalating instead of guessing when confidence is low.

```python
LEAD = """You own one payment exception from start to finish.
Delegate heavy reading:
- payments-analyst: payment history -> at most 5 bullets
- policy-researcher: relevant policy sections -> quotes + section numbers
Run them in parallel when both are needed.
Check their findings against the loan record before concluding.
Finish with: cause, evidence, one proposed fix, confidence (high/med/low).
If confidence is low, escalate instead of guessing."""
```

### Quick check

**What does the lead agent see of a skill before using it?**

- A. The whole folder
- B. Only its name and description
- C. Nothing at all
- D. Only the scripts

<details><summary>Answer</summary>

**B.** Full instructions load only when the skill is relevant.

</details>
