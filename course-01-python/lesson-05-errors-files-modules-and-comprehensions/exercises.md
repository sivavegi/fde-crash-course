# Exercises · Lesson 5 · Errors, Files, Modules and Comprehensions

Run each one and compare with the expected output.

Uses the data from the Collections exercises:
```python
loans = [
    {"id": "LN-001", "borrower": "Acme Corp",   "amount": 250000,  "status": "Active",     "score": 720},
    {"id": "LN-002", "borrower": "Blue Harbor", "amount": 1200000, "status": "Delinquent", "score": 640},
    {"id": "LN-003", "borrower": "Cedar Point", "amount": -1,      "status": "Active",     "score": 700},
    {"id": "LN-004", "borrower": "Acme Corp",   "amount": 3400000, "status": "Default",    "score": 580},
    {"id": "LN-005", "borrower": "Delta Foods", "amount": 80000,   "status": "Active",     "score": 690},
]
```

**Exercise 1 – Comprehensions** (one line each)
1. IDs of loans with amount > 0
2. Total of the valid amounts (`sum`)
3. Whether any loan is `"Default"` (`any`)
4. A dict `id -> amount`
5. The loan with the highest score (`max` with `key=`)
```
['LN-001', 'LN-002', 'LN-004', 'LN-005']
4930000
True
{'LN-001': 250000, 'LN-002': 1200000, 'LN-003': -1, 'LN-004': 3400000, 'LN-005': 80000}
LN-001
```

**Exercise 2 – A safe parser**
`parse_amount(raw)` strips spaces, `$` and `,`, converts to `int`, and returns `None` instead of crashing.
```
' $1,250,000 ' -> 1250000
'80000' -> 80000
'abc' -> None
'' -> None
'12.5' -> None
```

**Exercise 3 – Messy CSV in, clean JSON out**
Create `loans.csv` (a copy is in the repo's `data/loans.csv`), read it with `csv.DictReader`, parse each amount, keep the valid rows, record the **line numbers** of bad rows (header = line 1), write `clean_loans.json` with `indent=2`, and print:
```
Loaded 3 valid loans; bad rows on lines: [4, 6]
```
Check that the amounts in the JSON are numbers, not strings.

**Exercise 4 – Your own module + a venv**
Move `parse_amount` into `loan_utils.py` with an `if __name__ == "__main__":` test block, import it from `main.py`, then create and activate a venv and `pip install requests`.
