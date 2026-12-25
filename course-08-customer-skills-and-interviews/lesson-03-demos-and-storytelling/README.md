# Lesson 3 · Demos and storytelling

Part of [Course 8: Customer Skills and Interviews](../README.md).


### A demo that lands

A great demo tells a story. Start with the customer's problem, in their own numbers. Show briefly how the work is done today, so the contrast is obvious. Then run the live demo, on a real case, from start to finish. Share the results so far. And end by asking for a clear decision, like approval to move to production.

**Problem** (their pain, their numbers) → **Before** (how it works today) → **Live demo** (real case, end to end) → **Results** (metrics from the pilot) → **Next step** (a clear decision)

### Know your audience

Tailor the demo to who's in the room. Executives care about business impact, risk, cost and timeline. The operations team wants to know if it makes their day easier. Engineers want the architecture, and how it behaves when things fail. And risk and compliance want to see the controls, the audit trail, and the eval results.

| Audience | They care about |
| --- | --- |
| Executives | business impact, risk, cost, timeline |
| Operations team | does it make my day easier? |
| Engineers | architecture, APIs, how it fails |
| Risk & compliance | controls, audit trail, evals |

### Demo hygiene

Some demo hygiene. Rehearse at least twice, and time it. Use realistic data that's approved for demos. Never show real customer information. Have a recorded backup, in case the live system or the network fails. Deliberately show a case where the AI escalates or says it doesn't know. It builds trust. And be honest about limitations. Overpromising is the fastest way to lose a customer.

- Rehearse twice; time it
- Use realistic, approved data, never real PII
- Have a recorded backup if live fails
- Show a failure case and how it's handled
- Be honest about limitations

### Explaining AI to non-experts

You'll often explain AI to people who aren't technical. Analogies help. For example, it's like a very fast new analyst who always checks the policy, and asks a senior person before changing anything. Show the sources behind each answer, so people can verify it. Talk about measured error rates, not perfection. And explain the controls: approvals, limits and logs. That's what makes leaders comfortable saying yes.

- Use analogies: "a fast new analyst who checks the policy"
- Show the sources behind each answer
- Talk about error rates, not perfection
- Explain the controls: approvals, limits, logs

### Worked example: a 10-minute demo script

Here's a ten minute demo script with timings. One minute on the problem, in the customer's own numbers. One minute showing today's workflow, ideally a short clip. Three minutes live, on one real case, end to end. Two minutes on safety: approvals, escalation, and the audit log. Then results, a clear ask, and questions. Writing timings down keeps you from running out of time before the most important part.

```python
0:00  The problem: 400 exceptions/week, 25 min each, 3-day backlog
1:00  Today: the analyst's 4-system workflow (30-second clip)
2:00  Live: exception EX-204, end to end in Loan Ops Copilot
5:00  Safety: the approval screen, an escalation, the audit log
7:00  Results: 11 min per case in the pilot, 0 unapproved writes
8:30  Ask: approve production rollout for the payments team
9:00  Questions
```

### Tough questions, good answers

Prepare for the tough questions, because they always come. Is it always right? No, and say so. Show the measured error rate, and the human approval step. Where does our data go? Show the data flow map. What if the model changes? Show that evals run in CI and catch regressions. What does it cost? Compare cost per case with analyst time. And can it be tricked? Show your injection tests, and how least privilege limits the damage.

| They ask | You show |
| --- | --- |
| "Is it always right?" | measured error rate + human approval |
| "Where does our data go?" | the data-flow map |
| "What if the model changes?" | evals in CI catch regressions |
| "What does it cost?" | cost per case vs. analyst time |
| "Can it be tricked?" | injection tests + least privilege |

### Telling the story with numbers

Numbers make the story, if you present them well. Show before and after for a single case: twenty five minutes down to eleven. Then scale it up: hours per week, and how many days the backlog shrank. Include quality, not just speed: errors, rework, and complaints. And be honest about sample size and caveats. Executives trust presenters who are upfront about limitations.

- Before → after, per case: 25 min → 11 min
- Scale it: hours per week, backlog days
- Quality too: errors, rework, complaints
- Be honest about sample size and caveats

### Common mistakes

Common demo mistakes. Starting with the architecture. Start with their problem. Using a toy example. Use a real, representative case. Hiding failures. Show an escalation on purpose. And ending without an ask. Every demo should end with a specific decision you're requesting.

| Mistake | Better |
| --- | --- |
| Starting with architecture | start with their problem |
| A toy example | a real, representative case |
| Hiding failures | show an escalation on purpose |
| No ask at the end | request a specific decision |

### Quick check

**An executive asks, "Is it always right?" Best answer?**

- A. "Yes, always."
- B. "No; here's the measured error rate and the approval step."
- C. "AI can't be measured."
- D. Change the subject

<details><summary>Answer</summary>

**B.** Honesty plus evidence and controls builds trust.

</details>
