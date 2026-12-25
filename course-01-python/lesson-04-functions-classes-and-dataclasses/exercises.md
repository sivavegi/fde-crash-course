# Exercises · Lesson 4 · Functions, Classes and Dataclasses

Run each one and compare with the expected output.

**Exercise 1 – A function with a default**
Write `interest(amount, rate, months=12)` returning `amount * rate * months / 12`.
```python
print(interest(120000, 0.06))             # 7200.0
print(interest(120000, 0.06, months=3))   # 1800.0
```

**Exercise 2 – Returning two values**
Write `split_payment(payment, interest_due)`; interest is paid first, the rest goes to principal.
```python
i, p = split_payment(1500, 400)   # Interest: 400, Principal: 1100
i, p = split_payment(300, 400)    # Interest: 300, Principal: 0
```

**Exercise 3 – A class**
`LoanAccount` with `__init__(self, loan_id, balance)`, `pay(self, amount)` (print `Payment exceeds balance` and change nothing if too large) and `__repr__`.
```python
acct = LoanAccount("LN-001", 10000)
acct.pay(1500)
acct.pay(20000)
print(acct)
```
```
Payment exceeds balance
LoanAccount(LN-001, balance=8500)
```

**Exercise 4 – Dataclass + function + list**
1. A `Loan` dataclass: `loan_id`, `borrower`, `amount`, `status="Active"`.
2. Convert this to a list of `Loan` objects (use `.get("status", "Active")`):
```python
data = [
    {"id": "LN-001", "borrower": "Acme Corp",   "amount": 250000},
    {"id": "LN-002", "borrower": "Blue Harbor", "amount": 1200000, "status": "Delinquent"},
    {"id": "LN-003", "borrower": "Delta Foods", "amount": 80000},
]
```
3. `large_loans(loans, threshold=1_000_000)` returns the loans over the threshold.
```
Loan(loan_id='LN-002', borrower='Blue Harbor', amount=1200000, status='Delinquent')
2
```
(The second line is `len(large_loans(loans, threshold=100_000))`.)
