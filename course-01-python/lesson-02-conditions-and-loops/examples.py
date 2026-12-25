"""Lesson 2 · Conditions and Loops: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# if / elif / else
# ----------------------------------------------------------------------

amount = 2_500_000

if amount > 5_000_000:
    tier = "Tier 1"
elif amount > 1_000_000:
    tier = "Tier 2"
else:
    tier = "Tier 3"

print(tier)

# Output:
#   Tier 2

# ----------------------------------------------------------------------
# Logic: and, or, not, in, is
# ----------------------------------------------------------------------

5 > 3 and 2 > 4                          # False
5 > 3 or 2 > 4                           # True
not True                                 # False
"Default" in ("Default", "Late")         # True
"LN-" in "LN-0042"                       # True
None is None                             # True

# ----------------------------------------------------------------------
# One-line if, and match
# ----------------------------------------------------------------------

tier = "Large" if amount > 1_000_000 else "Standard"

match status:
    case "Active":
        action = "none"
    case "Late" | "Default":
        action = "call borrower"
    case _:
        action = "review"

# ----------------------------------------------------------------------
# for loops and range
# ----------------------------------------------------------------------

list(range(5))                           # [0, 1, 2, 3, 4]
list(range(1, 6))                        # [1, 2, 3, 4, 5]
list(range(0, 10, 3))                    # [0, 3, 6, 9]

# ----------------------------------------------------------------------
# Looping and totaling
# ----------------------------------------------------------------------

payments = [1200, 950, 0, 2100]
total = 0

for p in payments:
    if p == 0:
        continue
    total += p

print(total)

# Output:
#   4250

# ----------------------------------------------------------------------
# while loops
# ----------------------------------------------------------------------

balance = 1000
months = 0

while balance > 0:
    balance -= 300
    months += 1

print(months, balance)

# Output:
#   4 -200

# ----------------------------------------------------------------------
# for ... else
# ----------------------------------------------------------------------

loan_ids = ["LN-001", "LN-002", "LN-003"]

for loan_id in loan_ids:
    if loan_id == "LN-999":
        print("Found it")
        break
else:
    print("Not found")

# Output:
#   Not found

# ----------------------------------------------------------------------
# enumerate and zip
# ----------------------------------------------------------------------

loans = ["LN-001", "LN-002"]
amounts = [250000, 80000]

for row, loan_id in enumerate(loans, start=1):
    print(row, loan_id)

for loan_id, amount in zip(loans, amounts):
    print(loan_id, amount)

# Output:
#   1 LN-001
#   2 LN-002
#   LN-001 250000
#   LN-002 80000
