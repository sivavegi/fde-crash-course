"""Lesson 1 · Customer discovery: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A one-page discovery summary
# ----------------------------------------------------------------------

Problem:   25 min per exception, 400/week, 3-day backlog
Today:     analyst checks 4 systems, writes notes, posts fix
Impact:    ~170 analyst hours/week; late fixes cause complaints
Data:      servicing DB (read replica), policy PDFs (SharePoint)
Success:   handling time -50%, zero unapproved postings
Risks:     PII in notes; model risk review needed
Approvers: Ops VP (sponsor), InfoSec, Model Risk, Compliance

# ----------------------------------------------------------------------
# Worked example: a discovery exchange
# ----------------------------------------------------------------------

You:      "Walk me through the last exception you handled."
Analyst:  "Payment came in $250 short. I opened servicing, then the
           payment screen, then the notes, then the escrow letter..."
You:      "How long did that take?"
Analyst:  "About 30 minutes. Escrow ones are the worst."
You:      "What happens if you get it wrong?"
Analyst:  "The borrower gets a late notice they didn't deserve."
You:      "So, four systems, 30 minutes, and a customer-impact risk. Right?"
