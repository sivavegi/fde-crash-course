# Lesson 1 · Workflows vs agents

Part of [Course 5: Agents](../README.md).


### Two kinds of AI systems

There are two ways to build with language models. In a workflow, your code decides the steps, and the model fills in each one. Workflows are predictable and easy to test. Agents are flexible, and can handle situations you didn't plan for. Workflows are cheaper and faster. Agents use more tokens and more time. So use a workflow when you know the steps in advance, and an agent when the steps really vary from case to case.

| Workflow | Agent |
| --- | --- |
| Your code decides the steps | The model decides the steps |
| Predictable, testable | Flexible, handles surprises |
| Cheaper and faster | More tokens, more time |
| Best when steps are known | Best when steps vary |

### Common workflow patterns

Anthropic's guide to building effective agents describes five common patterns. Prompt chaining runs fixed steps in order, like extract the terms, check them, then draft a letter. Routing classifies the input and sends it to the right handler. Parallelization runs independent checks at the same time. Orchestrator workers has one model plan the work and hand out sub-tasks. And evaluator optimizer has one model draft, and another review, until it passes.

| Pattern | Loan example |
| --- | --- |
| Prompt chaining | extract → check → draft letter |
| Routing | classify email → right handler |
| Parallelization | check 5 covenants at once |
| Orchestrator-workers | plan, then hand out sub-tasks |
| Evaluator-optimizer | draft memo → review → revise |

### Start simple

The best advice is to start simple. Many problems are solved by one good prompt, with the right documents in it. If that's not enough, try a fixed workflow. Reach for an agent only when the steps really can't be predicted in advance. Every extra step adds cost, delay, and another chance for something to go wrong.

- First try one good prompt with the right context
- Then a fixed workflow
- Use an agent only when steps can't be predicted
- Every extra step adds cost, latency and risk

### When an agent fits: loan exceptions

Here's a case where an agent really fits. A payment exception comes in: the amount doesn't match what's expected on a loan. Every exception is different. The agent might need the loan record, the payment history, the servicing notes, or the policy, in a different order each time. It works out the likely cause, and proposes a fix. And a person approves or rejects it before anything changes.

**Exception** (payment mismatch on L-1003) → **Investigate** (loans, payments, notes, policy) → **Decide** (explain cause, propose fix) → **Human** (approves or rejects)

### Worked example: a prompt chain

Here's a prompt chain for covenant monitoring. Step one: Claude extracts the loan terms from a memo. Step two isn't a model call at all. Plain Python checks the covenant rules, because rules and math belong in code. Step three: only if there are issues, Claude drafts a letter. And step four: a review call checks the draft against clear criteria. Every step is predictable, testable, and logged.

```python
terms   = call(EXTRACT, memo)                   # step 1: pull loan terms
issues  = check_covenants(terms)               # step 2: plain Python rules
if issues:
    letter = call(DRAFT_LETTER, terms, issues)  # step 3: draft only if needed
    review = call(REVIEW, letter, CRITERIA)     # step 4: check the draft
else:
    letter = None
```

### Worked example: routing

Routing is the second most useful pattern. A small, fast model classifies each incoming email into a category. A dictionary maps each category to the right handler. Sensitive categories, like hardship requests, always go to a person. And anything unexpected falls back to a human queue. It's cheap, fast, and easy to test with a labeled set of emails.

```python
ROUTES = {
    "payment_issue":   handle_payment,
    "hardship":        handle_hardship,      # always goes to a person
    "document_request": handle_documents,
    "other":           send_to_queue,
}
label = classify(email, model="claude-haiku-5-5")   # small, fast model
ROUTES.get(label, send_to_queue)(email)
```

### Common mistakes

Here are the mistakes teams make when they first build agents. Using an agent for a process that's actually fixed. A workflow would be cheaper and more reliable. Giving it a vague goal. Define exactly what done looks like. Handing it dozens of tools on day one. Start with three to five. Skipping evaluation. Test on real past cases before anyone relies on it. And letting it change records on its own. Keep a person in the loop for writes.

| Mistake | Better |
| --- | --- |
| Agent for a fixed process | use a workflow |
| Vague goal: "handle exceptions" | clear finish line and output |
| Dozens of tools on day one | start with 3–5 tools |
| No evaluation | test on real past cases |
| Autonomous writes | human approval for changes |

### Cost and speed, roughly

Here's how the options compare on cost and speed. A single prompt is one call, and answers in seconds. A workflow is a few calls, with cost you can predict. An agent may make many calls, and the cost varies from case to case, which is why budgets matter. And multi-agent systems use the most tokens of all. Anthropic has reported that its multi-agent research system used many times more tokens than a normal chat. Save them for big tasks where the value justifies it.

| Approach | Typical shape |
| --- | --- |
| Single prompt | 1 call, seconds |
| Workflow | a few calls, predictable cost |
| Agent | many calls; cost varies per case |
| Multi-agent | the most tokens; use for big tasks |

### Quick check

**Which pattern fits "classify each email, then send it to the right team"?**

- A. Evaluator-optimizer
- B. Routing
- C. Orchestrator-workers
- D. An autonomous agent

<details><summary>Answer</summary>

**B.** Classify, then dispatch to a handler: that's routing.

</details>
