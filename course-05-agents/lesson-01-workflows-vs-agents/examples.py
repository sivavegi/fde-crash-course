"""Lesson 1 · Workflows vs agents: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Worked example: a prompt chain
# ----------------------------------------------------------------------

terms   = call(EXTRACT, memo)                   # step 1: pull loan terms
issues  = check_covenants(terms)               # step 2: plain Python rules
if issues:
    letter = call(DRAFT_LETTER, terms, issues)  # step 3: draft only if needed
    review = call(REVIEW, letter, CRITERIA)     # step 4: check the draft
else:
    letter = None

# ----------------------------------------------------------------------
# Worked example: routing
# ----------------------------------------------------------------------

ROUTES = {
    "payment_issue":   handle_payment,
    "hardship":        handle_hardship,      # always goes to a person
    "document_request": handle_documents,
    "other":           send_to_queue,
}
label = classify(email, model="claude-haiku-5-5")   # small, fast model
ROUTES.get(label, send_to_queue)(email)
