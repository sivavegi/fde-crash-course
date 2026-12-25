# Lesson 2 · The agent loop

Part of [Course 5: Agents](../README.md).


### The loop

An agent is the tool use loop from the tools course, running for longer, on a bigger goal. The model thinks about what it needs next, calls a tool, reads the result, and checks whether it's finished. The loop repeats until the job is done, or until a limit stops it. Those limits are what keep an agent safe.

**Think** (what do I need next?) → **Act** (call a tool) → **Observe** (read the result) → **Check** (done? over budget?)

Loop: repeat until done or a limit is hit

### Stop conditions

A production agent needs several ways to stop. The normal stop is when the model says it's done. A maximum number of turns prevents endless loops. A token or dollar budget caps the cost of one task. A time limit protects the user's patience. And if the agent repeats the same call with the same input, it's stuck, so stop and escalate to a person.

| Stop when... | Why |
| --- | --- |
| stop_reason == "end_turn" | the model says it's done |
| turns >= MAX_TURNS | prevents endless loops |
| cost or tokens > budget | caps spending per task |
| time > deadline | users won't wait forever |
| same call repeated | the agent is stuck |

### A loop with budgets

Here's the loop with its guards in place. It's capped at fifteen turns, and fifty cents per task. After every call, add up the cost from the usage numbers. If the model finished, return the answer. If the budget is gone, or the agent repeats calls it already made, stop and hand the case to a person, with the full history. Notice that escalating is a normal outcome, not a crash. A good agent knows when to ask for help.

```python
def run_agent(messages, max_turns=15, max_cost=0.50):
    cost, seen = 0.0, set()
    for turn in range(max_turns):
        r = call_claude(messages)
        cost += price(r.usage)
        if r.stop_reason != "tool_use":
            return final_answer(r)
        calls = {call_key(b) for b in tool_uses(r)}
        if cost > max_cost or calls <= seen:
            return escalate(messages)      # over budget or repeating
        seen |= calls
        messages += run_tools(r)
    return escalate(messages)              # too many turns
```

### Define "done" up front

Agents also need a clear finish line. Write it in the system prompt, for example: you're done when you've identified the cause and proposed one fix, with evidence. Ask for the final result in a structured format, and validate it in code. Give the agent an explicit way to escalate, so it doesn't invent an answer when it's stuck. And log every step, so you can replay exactly what happened.

- Write the finish line in the system prompt
- Ask for a structured final result, then validate it
- Give the agent an explicit "escalate" option
- Log every step so you can replay a run

### Worked example: one agent run

Let's follow one agent run, turn by turn. Turn one: it loads the exception, and sees the payment was two hundred fifty dollars short. Turn two: it checks the payment history. The borrower paid twelve hundred, but fourteen fifty was due. Turn three: the servicing notes show escrow went up in November. Turn four: it searches the policy on escrow change notices. Turn five: it stops, with a cause, evidence, and a proposed fix. Five turns, each one chosen by the agent, based on what it learned in the last.

| Turn | What happened |
| --- | --- |
| 1 | get_exception(EX-204) → $250 short on L-1003 |
| 2 | get_payments(L-1003) → paid $1,200, due $1,450 |
| 3 | get_notes(L-1003) → escrow raised Nov 15 |
| 4 | search_policies("escrow change notice") |
| 5 | end_turn: cause + evidence + proposed fix |

### Why long runs get expensive

Here's why long agent runs get expensive. Say the first turn sends two thousand tokens, and each turn adds fifteen hundred more, because the history keeps growing. Over ten turns, that's not twenty thousand tokens. It adds up much faster. Eighty seven thousand five hundred input tokens, for one case. That's why we set budgets, trim tool results, and use prompt caching for the parts that don't change.

```python
first_turn = 2_000          # system prompt + tools + question
growth     = 1_500          # each turn adds a tool call + result
turns      = 10

total = sum(first_turn + growth * t for t in range(turns))
print(f"{total:,} input tokens over {turns} turns")
```

Output:

```
87,500 input tokens over 10 turns
```

### A good escalation

When an agent escalates, make the hand-off useful. Start with a one line summary of the case. List what it checked, with the evidence it found. Say why it stopped: it ran out of budget, it wasn't confident, or a policy requires a person. Ask a specific question, like should we request the two hundred fifty dollar difference, or waive it? And link to the full trace. A good escalation saves the analyst most of the work, even when the agent couldn't finish.

- One-line summary of the case
- What the agent checked, with evidence
- Why it stopped: budget, uncertainty, or policy
- A specific question for the human
- Link to the full trace

### Common mistakes

A few common mistakes with the loop. Relying on a turn limit alone. Add cost, time and repeat limits too. Treating escalation as a failure. It's a normal, healthy outcome. Accepting a free text final answer. Require a structured result, and validate it. And not logging. Without a trace, you can't debug or audit an agent.

| Mistake | Fix |
| --- | --- |
| Only a turn limit | add cost, time and repeat limits |
| Escalation = error | treat it as a normal outcome |
| Free-text final answer | structured result, validated |
| No logs | trace every turn |

### Quick check

**Why do input tokens grow on every turn of an agent loop?**

- A. The model gets slower
- B. The whole history is resent each turn
- C. Tools get bigger
- D. Caching is disabled

<details><summary>Answer</summary>

**B.** Each call resends the system prompt, tools and full history.

</details>
