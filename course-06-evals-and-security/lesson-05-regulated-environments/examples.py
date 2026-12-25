"""Lesson 5 · Regulated environments: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Tokenizing names, then restoring them
# ----------------------------------------------------------------------

def tokenize(text, names):
    mapping = {f"[PERSON_{i}]": n for i, n in enumerate(names, 1)}
    for token, name in mapping.items():
        text = text.replace(name, token)
    return text, mapping

note = "Maria Lopez called about Maria Lopez's escrow."
safe, mapping = tokenize(note, ["Maria Lopez"])
print(safe)
for token, name in mapping.items():
    safe = safe.replace(token, name)
print("Restored:", safe)

# Output:
#   [PERSON_1] called about [PERSON_1]'s escrow.
#   Restored: Maria Lopez called about Maria Lopez's escrow.
