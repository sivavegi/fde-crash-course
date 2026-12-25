"""Lesson 2 · Scoping a pilot: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Worked example: sizing the win
# ----------------------------------------------------------------------

cases_per_week = 400
minutes_today  = 25
reduction      = 0.50          # pilot goal: cut handling time in half

saved_hours = cases_per_week * minutes_today * reduction / 60
print(f"~{saved_hours:.0f} analyst hours saved per week")

# Output:
#   ~83 analyst hours saved per week
