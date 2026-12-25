"""Lesson 4 · The FDE case interview: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Worked example
# ----------------------------------------------------------------------

Prompt: "A regional bank wants AI to help with loan payment exceptions."

Clarify:  Faster handling? Fewer errors? Which exceptions? Volume?
Discover: Systems involved, data access, who approves fixes, PII rules
Design:   Agent reads loan + payments + policy; proposes cause and fix
De-risk:  Read-only tools; human approves writes; 50-case golden set;
          traces; model risk review
Roll out: 6-week pilot on mismatches only -> measure -> expand
