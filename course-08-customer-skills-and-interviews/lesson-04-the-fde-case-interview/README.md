# Lesson 4 · The FDE case interview

Part of [Course 8: Customer Skills and Interviews](../README.md).


### What the case interview tests

In an FDE case interview, you're given an open, ambiguous customer problem, and you work through it out loud. The interviewer is checking whether you ask the right questions, whether you can design a sensible and safe solution, whether you explain trade-offs clearly, and, above all, whether a customer would trust you.

- An open, ambiguous customer problem
- Can you ask the right questions?
- Can you design a sensible, safe solution?
- Can you explain trade-offs and risks clearly?
- Would a customer trust you?

### A simple framework

Here's a simple framework. First, clarify the goal, the users, and how success is measured. Then ask discovery questions about the workflow, the data and the constraints. Design the simplest solution that could work, and explain why you didn't choose something more complex. Show how you'd reduce risk: evals, human approvals, security. And finish with a rollout plan, from pilot to production.

**Clarify** (goal, users, metric) → **Discover** (workflow, data, constraints) → **Design** (simplest solution first) → **De-risk** (evals, controls, security) → **Roll out** (pilot → production)

### Worked example

Let's apply it to an example. A regional bank wants AI to help with loan payment exceptions. Clarify: is the goal speed or accuracy, which exceptions, and how many? Discover: which systems are involved, what data you can access, and who approves fixes. Design: an agent that reads the loan, the payments and the policy, then proposes a cause and a fix. De-risk: read-only tools, human approval for writes, a golden test set, tracing, and a model risk review. Roll out: a six week pilot on one exception type, then measure, and expand.

```python
Prompt: "A regional bank wants AI to help with loan payment exceptions."

Clarify:  Faster handling? Fewer errors? Which exceptions? Volume?
Discover: Systems involved, data access, who approves fixes, PII rules
Design:   Agent reads loan + payments + policy; proposes cause and fix
De-risk:  Read-only tools; human approves writes; 50-case golden set;
          traces; model risk review
Roll out: 6-week pilot on mismatches only -> measure -> expand
```

### Interview tips

A few tips for the interview. Think out loud. A clear structure matters more than a fast answer. State your assumptions, and check them with the interviewer. Start simple. Only bring in agents when the problem really needs them. Always cover how you'd evaluate the system, and keep it safe. And end with a short summary of your recommendation.

- Think out loud; structure beats speed
- State assumptions, then check them
- Start simple; add an agent only if needed
- Always mention evaluation and safety
- Summarize your recommendation at the end

### Clarifying questions for the example

In the case interview, start with clarifying questions. Here are good ones for the loan exception example. Which exceptions? All of them, or one type first? Is the goal speed, accuracy, or clearing the backlog? Which systems hold the data, and can we get read access? Who approves fixes today? And are there constraints, like a required cloud, data residency, or approved vendors? Even if the interviewer says assume whatever you like, asking shows the right instincts.

- "Which exceptions? All, or a specific type first?"
- "Is the goal speed, accuracy, or the backlog?"
- "Which systems hold the data? Can we read them?"
- "Who approves fixes today?"
- "Any constraints: cloud, data residency, vendors?"

### Sketching the architecture

Then sketch the architecture, out loud or on a whiteboard. Exceptions arrive in a queue. An agent built on Claude investigates each one with read-only tools. It reads servicing data, payments, and policies. A reviewer approves or rejects each proposal. And only then does the write happen, with a full audit trail. Keep it simple, and explain why each piece is there.

**Queue** (exceptions) → **Agent** (Claude + read-only tools) → **Data** (servicing, payments, policies) → **Reviewer UI** (approve / reject) → **Write + audit** (only after approval)

### Trade-offs worth mentioning

Interviewers want to hear you reason about trade-offs. A workflow is predictable, while an agent handles variety. A bigger model may be more accurate, but costs more and responds more slowly. You might route easy cases to a smaller model. Applying fixes automatically is faster, while approvals give control. In a bank, start with approvals. And building fits the customer exactly, while buying may deliver value sooner. Naming trade-offs like these shows senior judgment.

| Choice | Trade-off |
| --- | --- |
| Workflow vs agent | predictable vs flexible |
| Bigger vs smaller model | quality vs cost and speed |
| Auto-apply vs approval | speed vs control |
| Build vs buy | fit vs time to value |

### Common mistakes

Common case interview mistakes. Jumping straight into a design without clarifying. Over-engineering, with five agents where one workflow would do. Forgetting evaluation and safety. And thinking silently. The interviewer can only grade what they hear.

| Mistake | Better |
| --- | --- |
| Jumping straight to a design | clarify first |
| Over-engineering | simplest thing that works |
| No mention of evals or safety | always cover both |
| Silent thinking | think out loud |

### Quick check

**In a case interview, what should you do first?**

- A. Draw the full architecture
- B. Ask clarifying questions
- C. Name a model
- D. Estimate costs

<details><summary>Answer</summary>

**B.** Clarify goals, users and constraints before designing.

</details>
