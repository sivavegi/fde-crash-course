# Exercises · Lesson 2 · Conditions and Loops

Run each one and compare with the expected output.

**Exercise 1 – Risk tier (`if`/`elif`/`else`)**
```python
amount = 3200000
credit_score = 680
```
Print the tier, checking the rules in this order:
- `"Decline"` if `credit_score` is below 600
- `"Committee"` if `amount` is over 5,000,000, or the amount is over 2,000,000 **and** `credit_score` is below 700
- `"Manager"` if `amount` is over 1,000,000
- `"Auto-approve"` otherwise

Expected: `Tier: Committee`

**Exercise 2 – Portfolio report (`for`, `continue`, running totals)**
```python
loan_ids = ["LN-001", "LN-002", "LN-003", "LN-004", "LN-005"]
amounts = [250000, -1, 1200000, 80000, 3400000]
```
Loop over both lists together. Skip amounts ≤ 0 with a skip line. At the end, print the total and how many loans are over 1,000,000.
```
Row 1: LN-001 $250,000
Row 2: LN-002 skipped (invalid amount)
Row 3: LN-003 $1,200,000
Row 4: LN-004 $80,000
Row 5: LN-005 $3,400,000
Total: $4,930,000 | Large loans: 2
```

**Exercise 3 – Payoff with interest (`while`)**
A balance of `Decimal("10000")` earns 1% interest each month, then a `Decimal("1500")` payment is made. Count the months until the balance reaches zero or below, printing the balance each month (to cents). Stop after 120 months as a safety limit.

**Exercise 4 – Predict, then run**
```python
for i in range(2, 10, 3):
    print(i)

x = 5
print("big" if x > 3 else "small")

for n in [1, 2, 3]:
    if n == 2:
        continue
    print(n)

print(list(zip(["a", "b", "c"], [1, 2])))
```
