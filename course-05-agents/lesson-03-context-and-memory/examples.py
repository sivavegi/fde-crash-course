"""Lesson 3 · Context and memory: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Structured notes as memory
# ----------------------------------------------------------------------

# exceptions/L-1003/notes.md   (written by the agent)
## Goal
Explain the $250 shortfall on the Dec 1 payment.

## Found so far
- Scheduled payment: $1,450 (escrow increased Nov 15)
- Received: $1,200 (borrower used the old amount)

## Next
- Confirm escrow notice was mailed
- Propose: request the $250 difference

# ----------------------------------------------------------------------
# Just-in-time retrieval
# ----------------------------------------------------------------------

# Instead of loading everything up front...
#   context = all_loans_with_full_history()      # huge

# ...give the agent light references and a way to fetch details
tools = [list_exceptions,     # returns IDs + one-line summaries
         get_loan,            # details for ONE loan, when needed
         get_payments]        # with a limit, newest first

# ----------------------------------------------------------------------
# Clearing old tool results
# ----------------------------------------------------------------------

def clear_old_results(messages, keep_last=3):
    results = [m for m in messages if is_tool_result_message(m)]
    for m in results[:-keep_last]:
        for block in m["content"]:
            block["content"] = "[cleared: see notes.md for the summary]"
    return messages
