"""Lesson 3 · Collections: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# Lists
# ----------------------------------------------------------------------

amounts = [250000, 1200000, 80000]       # 
amounts[0]                               # 250000
amounts[-1]                              # 80000
len(amounts)                             # 3
amounts[1:]                              # [1200000, 80000]

# ----------------------------------------------------------------------
# Adding and removing
# ----------------------------------------------------------------------

loans = ["LN-001"]
loans.append("LN-002")            # add one
loans.extend(["LN-003", "LN-004"]) # add several
loans.insert(0, "LN-000")          # add at a position
loans.remove("LN-002")             # remove by value
last = loans.pop()                 # remove the last item
print(loans, last)

# Output:
#   ['LN-000', 'LN-001', 'LN-003'] LN-004

# ----------------------------------------------------------------------
# Sorting and copying
# ----------------------------------------------------------------------

a = [300, 100, 200]
ordered = sorted(a)      # new list; a is unchanged
a.sort(reverse=True)     # sorts a in place, returns None

b = a                    # same list, two names
c = a.copy()             # a real copy
b.append(50)
print(a, c, ordered)

# Output:
#   [300, 200, 100, 50] [300, 200, 100] [100, 200, 300]

# ----------------------------------------------------------------------
# Tuples and unpacking
# ----------------------------------------------------------------------

loan = ("LN-001", 250000)                # 
loan_id, amount = loan                   # 
loan_id                                  # 'LN-001'
first, *rest = [1, 2, 3, 4]              # 
rest                                     # [2, 3, 4]
single = ("LN-001",)                     # 

# ----------------------------------------------------------------------
# Dictionaries
# ----------------------------------------------------------------------

loan = {"id": "LN-001", "amount": 250000} # 
loan["amount"]                           # 250000
loan.get("rate")                         # None
loan.get("rate", 0.065)                  # 0.065
"amount" in loan                         # True
250000 in loan                           # False

# ----------------------------------------------------------------------
# Looping and counting
# ----------------------------------------------------------------------

statuses = ["Active", "Late", "Active"]
counts = {}
for s in statuses:
    counts[s] = counts.get(s, 0) + 1
print(counts)

for status, n in counts.items():
    print(status, n)

# Output:
#   {'Active': 2, 'Late': 1}
#   Active 2
#   Late 1

# ----------------------------------------------------------------------
# Sets
# ----------------------------------------------------------------------

a = {"LN-1", "LN-2", "LN-3"}             # 
b = {"LN-2", "LN-3", "LN-4"}             # 
sorted(a & b)                            # ['LN-2', 'LN-3']
sorted(a | b)                            # ['LN-1', 'LN-2', 'LN-3', 'LN-4']
sorted(a - b)                            # ['LN-1']
sorted(set(["A", "B", "A"]))             # ['A', 'B']

# ----------------------------------------------------------------------
# Nested data and JSON
# ----------------------------------------------------------------------

import json
loans = [{"id": "LN-001", "amount": 250000, "tags": ["secured"]}]

print(loans[0]["tags"][0])
text = json.dumps(loans)
print(type(text))

# Output:
#   secured
#   <class 'str'>
