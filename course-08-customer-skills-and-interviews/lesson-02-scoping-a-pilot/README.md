# Lesson 2 · Scoping a pilot

Part of [Course 8: Customer Skills and Interviews](../README.md).


### A good pilot is...

A pilot proves value quickly, with limited risk. Pick one workflow, one team, and one clear metric. Choose something that's still valuable even if it only partly works, like drafting proposals that analysts review. Keep it short, around four to eight weeks. Measure today's baseline first, so you can prove the improvement. And keep it safe, with people approving every action.

- One workflow, one team, one clear metric
- Valuable even if it only half works
- Short: about 4 to 8 weeks
- Measured against a baseline from today
- Safe: humans approve every action

### The pilot charter

Write it down as a pilot charter, and get it signed. The goal, in one sentence, with a number. What's in scope, and, just as important, what's out of scope. How success will be measured. The timeline, with regular check-ins. And the exit criteria: at the end, everyone agrees to go to production, extend, or stop.

| Section | Example |
| --- | --- |
| Goal | cut exception handling time 50% |
| In scope | payment mismatch exceptions only |
| Out of scope | auto-posting, other exception types |
| Success metric | minutes per case, error rate, adoption |
| Timeline | 6 weeks, weekly check-ins |
| Exit criteria | go / extend / stop decision at week 6 |

### Common scoping traps

Watch out for common traps. Automate everything sounds exciting, but assisting one step first is far more likely to succeed. Without a baseline, you can't prove anything, so measure today first. Data access always takes longer than expected, so start on it in week one. Security review at the end can kill a pilot, so involve the security team from day one. And vague success criteria lead to endless pilots. Agree on a number.

| Trap | Better |
| --- | --- |
| "Automate everything" | assist one step first |
| No baseline | measure today before starting |
| Data access later | secure access in week 1 |
| Security review at the end | involve InfoSec from day one |
| Vague success | a number everyone agreed on |

### Managing the pilot

Once it starts, manage it actively. Send a short weekly update: progress, metrics, risks, and what you need from them. Show working software early, even if it's rough. Feedback in week two beats surprises in week six. Protect the scope. A good phrase is, that's a great idea for phase two. And raise bad news early, together with a plan to fix it.

- Weekly update: progress, metrics, risks, asks
- Show working software early, even rough
- Say no to scope creep: "Great idea for phase 2"
- Raise bad news early, with a plan

### Worked example: sizing the win

Executives think in outcomes, so translate the pilot goal into one. Four hundred cases a week, at twenty five minutes each. If the pilot cuts handling time in half, that's about eighty three analyst hours saved every week. That's roughly two full-time people freed up for higher value work, which is a much more compelling story than faster exception handling.

```python
cases_per_week = 400
minutes_today  = 25
reduction      = 0.50          # pilot goal: cut handling time in half

saved_hours = cases_per_week * minutes_today * reduction / 60
print(f"~{saved_hours:.0f} analyst hours saved per week")
```

Output:

```
~83 analyst hours saved per week
```

### A six-week plan

Here's a typical six week pilot plan. Week one: secure data access, measure the baseline, and build the first test set. Week two: a working prototype on real cases, even if it's rough. Weeks three and four: iterate with the analysts every week. Week five: run evals, and complete the security and compliance reviews. Week six: present the results, and make the go, extend, or stop decision together.

| Week | Focus |
| --- | --- |
| 1 | data access, baseline measurement, test set |
| 2 | working prototype on real cases |
| 3–4 | iterate with analysts weekly |
| 5 | evals, security and compliance review |
| 6 | results readout: go / extend / stop |

### A simple risk register

Every pilot should have a short risk register. Data access might be delayed, so start requests in week one, and use synthetic data while you wait. Analysts might not adopt it, so design it with them, every week. The model might make mistakes on edge cases, so use evals, and keep people approving fixes. And security review might block launch, so involve the security team from the kickoff meeting.

| Risk | Mitigation |
| --- | --- |
| Data access delayed | request in week 1; use synthetic data |
| Analysts don't adopt it | co-design weekly |
| Model errors on edge cases | evals + human approval |
| Security review blocks launch | InfoSec from kickoff |

### Measuring the baseline

Without a baseline, you can't prove anything. Before any AI is involved, time thirty to fifty real cases. Record handling time, errors, and how often work has to be redone. Use exactly the same measures during the pilot. And agree on the measurement method with the sponsor up front, so nobody argues about the numbers at the end.

- Time 30–50 real cases today, before any AI
- Record handling time, errors and rework
- Use the same measures during the pilot
- Agree on the method with the sponsor up front

### Quick check

**Why measure a baseline before the pilot starts?**

- A. It's required by law
- B. To prove the improvement with real numbers
- C. To slow things down
- D. To test the model

<details><summary>Answer</summary>

**B.** Results only mean something compared with how things worked before.

</details>
