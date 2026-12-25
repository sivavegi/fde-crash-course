# Day 32 · Context and memory

Part of [Course 5: Agents](../README.md).


### Context is a budget

Context engineering means deciding what goes into the model's context on every turn. In an agent, every turn resends the whole history. So the context keeps growing, which costs more, and makes it easier for important details to get lost. The biggest source of bloat is usually tool results, like a full payment history that was only needed once. The goal is to give the model the smallest set of tokens that still has everything it needs.

- Every turn resends the whole history
- Long contexts cost more and dilute attention
- Tool results are the biggest source of bloat
- Context engineering: the smallest set of high-value tokens

### Techniques

Here are the main techniques. Just in time retrieval keeps lightweight references, like loan ids, and fetches details only when needed. Trimming tool results means returning summaries instead of raw database rows. Compaction replaces old turns with a summary, when the context gets long. Note taking lets the agent write its progress to a file, and read it back later. And sub-agents do messy exploration in their own context, and return only a short summary. That's day thirty three.

| Technique | What it does |
| --- | --- |
| Just-in-time retrieval | keep IDs; fetch details with tools |
| Trim tool results | return summaries, not raw rows |
| Compaction | summarize old turns, keep going |
| Note-taking | agent writes progress to a file |
| Sub-agents | explore separately, return a summary |

### Structured notes as memory

Here's what a note file looks like. The agent writes down the goal, what it has found so far, and what it plans to do next. If the context gets compacted, or the task resumes tomorrow, the agent reads the notes, and picks up where it left off. It works like a good case file, and it's easy for a person to review.

```python
# exceptions/L-1003/notes.md   (written by the agent)
## Goal
Explain the $250 shortfall on the Dec 1 payment.

## Found so far
- Scheduled payment: $1,450 (escrow increased Nov 15)
- Received: $1,200 (borrower used the old amount)

## Next
- Confirm escrow notice was mailed
- Propose: request the $250 difference
```

### Memory rules for a bank

In a bank, memory needs rules. Decide exactly what an agent may store, and for how long. Keep account numbers and personal data out of agent notes. Scope memory to one case or one user, so information can't leak between customers. And treat notes as untrusted when they're read back, because anything written once can be tampered with.

- Decide what may be stored, and for how long
- Never keep account numbers or personal data in agent notes
- Scope memory per case or per user, never global
- Treat stored notes as untrusted when read back

### Worked example: compaction

Here's compaction in practice. After many turns, the history is full of raw tool output. Two years of payment rows become one sentence: paid on time until December first, then two hundred fifty dollars short. Three policy sections become the one rule that matters. Forty thousand tokens become about eight hundred. The agent keeps going, with everything it needs, at a fraction of the cost.

| Before | After |
| --- | --- |
| 24 turns of raw tool output | a 6-line case summary |
| 2 years of payment rows | "Paid on time until Dec 1; $250 short" |
| 3 full policy sections | "Policy 6.3: escrow notice 30 days ahead" |
| ~40,000 tokens | ~800 tokens |

### Just-in-time retrieval

Just in time retrieval is the opposite of stuffing everything into the prompt. Don't load every loan with its full history up front. Give the agent a list of ids with one line summaries. Then let it fetch details for one loan, only when it needs them. People work the same way. You don't memorize every file. You know where to find things.

```python
# Instead of loading everything up front...
#   context = all_loans_with_full_history()      # huge

# ...give the agent light references and a way to fetch details
tools = [list_exceptions,     # returns IDs + one-line summaries
         get_loan,            # details for ONE loan, when needed
         get_payments]        # with a limit, newest first
```

### Clearing old tool results

Another simple technique is clearing old tool results. Once the agent has used a result, and written what it learned to its notes, the raw data rarely needs to stay in the context. This function keeps the last three results, and replaces older ones with a short placeholder. The tool use ids stay in place, so the conversation still makes sense, but the bulk is gone.

```python
def clear_old_results(messages, keep_last=3):
    results = [m for m in messages if is_tool_result_message(m)]
    for m in results[:-keep_last]:
        for block in m["content"]:
            block["content"] = "[cleared: see notes.md for the summary]"
    return messages
```

### Common mistakes

Common context mistakes. Loading everything just in case. Fetch on demand instead. Never trimming the history, so cost and confusion grow every turn. Sharing memory across customers, which risks leaking information. Scope it per case or per user. And writing account numbers into notes. Store references, and fetch sensitive details only when needed.

| Mistake | Better |
| --- | --- |
| Load everything "just in case" | fetch on demand |
| Never trim history | compact or clear old results |
| Memory shared across customers | scope per case or user |
| Notes with account numbers | store references, not PII |

### Long-term memory options

Agents sometimes need memory that lasts beyond one task. A notes file per case lets an investigation resume where it left off. A small facts table in a database can hold stable information, like a branch's specific procedures. Search over past resolved cases lets the agent learn from how similar exceptions were handled before. And every kind of memory needs expiry and review, because wrong or outdated memories quietly lead an agent astray.

| Option | Good for |
| --- | --- |
| Notes file per case | resuming one investigation |
| Facts table in a database | stable preferences, e.g. a branch's rules |
| Search over past cases | "how did we resolve similar ones?" |
| Expiry and review | removing stale or wrong memories |

### Quick check

**What does compaction do?**

- A. Deletes the system prompt
- B. Summarizes old turns so the agent can continue
- C. Compresses images
- D. Shortens tool names

<details><summary>Answer</summary>

**B.** It replaces long history with a summary, keeping what matters.

</details>
