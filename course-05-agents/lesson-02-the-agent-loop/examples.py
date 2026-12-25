"""Lesson 2 · The agent loop: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A loop with budgets
# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------
# Why long runs get expensive
# ----------------------------------------------------------------------

first_turn = 2_000          # system prompt + tools + question
growth     = 1_500          # each turn adds a tool call + result
turns      = 10

total = sum(first_turn + growth * t for t in range(turns))
print(f"{total:,} input tokens over {turns} turns")

# Output:
#   87,500 input tokens over 10 turns
