# Exercises · Lesson 3 · Collections

Run each one and compare with the expected output.

Use this data for every exercise:
```python
loans = [
    {"id": "LN-001", "borrower": "Acme Corp",   "amount": 250000,  "status": "Active",     "score": 720},
    {"id": "LN-002", "borrower": "Blue Harbor", "amount": 1200000, "status": "Delinquent", "score": 640},
    {"id": "LN-003", "borrower": "Cedar Point", "amount": -1,      "status": "Active",     "score": 700},
    {"id": "LN-004", "borrower": "Acme Corp",   "amount": 3400000, "status": "Default",    "score": 580},
    {"id": "LN-005", "borrower": "Delta Foods", "amount": 80000,   "status": "Active",     "score": 690},
]
```

**Exercise 1 – Report with skips** (`for`, `enumerate`, `continue`)
```
1. LN-001 Acme Corp $250,000 (Active)
2. LN-002 Blue Harbor $1,200,000 (Delinquent)
3. LN-003 skipped: invalid amount
4. LN-004 Acme Corp $3,400,000 (Default)
5. LN-005 Delta Foods $80,000 (Active)
Total: $4,930,000
```

**Exercise 2 – Risk tiers** (`if`/`elif`, `and`/`or`, `in`)
Add a `"tier"` key to each valid loan, then print `id: tier`. Rules, in order:
- `"Collections"` if the status is `"Delinquent"` or `"Default"`
- `"Committee"` if the amount is over 1,000,000 **and** the score is below 700
- `"Manager"` if the amount is over 200,000
- `"Auto"` otherwise
```
LN-001: Manager
LN-002: Collections
LN-004: Collections
LN-005: Auto
```

**Exercise 3 – Count by status**
```
{'Active': 3, 'Delinquent': 1, 'Default': 1}
```

**Exercise 4 – Exposure per borrower** (dict accumulation, `sorted(..., key=..., reverse=True)`)
```
Acme Corp: $3,650,000
Blue Harbor: $1,200,000
Delta Foods: $80,000
```
