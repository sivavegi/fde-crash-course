# Lesson 1 · Customer discovery

Part of [Course 8: Customer Skills and Interviews](../README.md).


### The goal of discovery

Discovery is about understanding the problem before you propose anything. Start with the business problem, not the technology. The customer asked for a chatbot, but what are they really trying to fix? Learn exactly how the work gets done today, step by step, and ideally watch someone do it. Find out what success means, in numbers. And uncover the constraints early: where the data lives, the security rules, and who has to approve.

- Understand the business problem before any solution
- Learn how the work is done today, step by step
- Find what success means, in numbers
- Uncover constraints: data, security, people

### Questions to ask

Here are questions that work well. Ask what happens today when the problem shows up. Ask about volume and time. How many cases, and how long each one takes. Ask what a mistake costs. In a bank, the answer is often about regulators or customers, not just money. Ask where the data lives. Ask what would make this a win in three months. And ask who else needs to approve it. That question saves weeks later.

| Topic | Question |
| --- | --- |
| Pain | "What happens today when an exception arrives?" |
| Volume | "How many a week? How long does each take?" |
| Cost of errors | "What does a mistake cost you?" |
| Data | "Where does this information live?" |
| Success | "In 3 months, what would make this a win?" |
| Decision | "Who else needs to approve this?" |

### How to listen

Good discovery is mostly listening. Ask open questions, and then stay quiet long enough for real answers. Ask for a concrete example. Show me the last exception you handled is worth ten general answers. Repeat back what you heard, in their words, to check you understood. Separate facts from opinions and wishes. And talk to the people who actually do the work, not just their managers.

- Ask open questions, then stay quiet
- Ask for a real example: "Show me the last one"
- Repeat back what you heard, in their words
- Separate facts from opinions and wishes
- Talk to the people who do the work, not just managers

### A one-page discovery summary

After discovery, write a one page summary, and send it back to the customer to confirm. State the problem with numbers, like twenty five minutes per exception, four hundred a week. Describe how the work is done today, and what it costs. List the data, the success criteria, the risks, and every person who must approve. If the customer corrects it, great. You just avoided building the wrong thing.

```python
Problem:   25 min per exception, 400/week, 3-day backlog
Today:     analyst checks 4 systems, writes notes, posts fix
Impact:    ~170 analyst hours/week; late fixes cause complaints
Data:      servicing DB (read replica), policy PDFs (SharePoint)
Success:   handling time -50%, zero unapproved postings
Risks:     PII in notes; model risk review needed
Approvers: Ops VP (sponsor), InfoSec, Model Risk, Compliance
```

### Worked example: a discovery exchange

Here's what a good discovery exchange sounds like. You ask for a specific, recent example, not a general description. The analyst walks through four systems, step by step, which is gold for designing tools. You ask how long it took, and what happens when it goes wrong. Then you repeat it back: four systems, thirty minutes, and a customer impact risk. That summary shows you listened, and lets them correct you.

```python
You:      "Walk me through the last exception you handled."
Analyst:  "Payment came in $250 short. I opened servicing, then the
           payment screen, then the notes, then the escrow letter..."
You:      "How long did that take?"
Analyst:  "About 30 minutes. Escrow ones are the worst."
You:      "What happens if you get it wrong?"
Analyst:  "The borrower gets a late notice they didn't deserve."
You:      "So, four systems, 30 minutes, and a customer-impact risk. Right?"
```

### Who you'll meet

In a bank, you'll meet many stakeholders, and each one cares about something different. The executive sponsor wants a business outcome, on a timeline, with acceptable risk. The analysts want less busywork, and tools that fit how they actually work. IT and engineering care about integration, and who maintains it after you leave. Information security wants to see every data flow and every access path. And risk and compliance want controls and an audit trail. Learn what each group needs, and speak to it directly.

| Stakeholder | What they care about |
| --- | --- |
| Executive sponsor | business outcome, timeline, risk |
| Analysts (end users) | less busywork, tools that fit |
| IT / engineering | integration, maintenance, on-call |
| InfoSec | data flows, access, vendors |
| Risk & compliance | controls, audit, regulations |

### Shadowing checklist

If you can, shadow people doing the work. It beats any meeting. Watch three to five real cases, from start to finish. Time each step, and note every system they touch. Mark the copy-paste and lookup steps. Those are your best candidates for automation. Mark the judgment calls. Those usually stay with a person. And, with approval, collect sample inputs. They become your first eval cases.

- Watch 3–5 real cases from start to finish
- Time each step; note every system touched
- Mark copy-paste and lookup steps: automation candidates
- Mark judgment calls: keep a person there
- Collect sample inputs (with approval) for your test set

### Common mistakes

Common discovery mistakes. Pitching a solution in the first minute. Only talking to managers, who often describe the process as it should work, not as it does. Accepting rough guesses. Measure real cases. And not writing it down. A confirmed one page summary prevents most misunderstandings.

| Mistake | Better |
| --- | --- |
| Pitching a solution in minute one | ask questions first |
| Only meeting managers | meet the people doing the work |
| Accepting "it's about 10 minutes" | measure real cases |
| No written summary | send a one-pager to confirm |

### Quick check

**Which question gives the most useful discovery information?**

- A. "Do you like AI?"
- B. "Walk me through the last case you handled."
- C. "Is your process efficient?"
- D. "What's your budget?"

<details><summary>Answer</summary>

**B.** A specific recent example reveals real steps, systems and pain.

</details>
