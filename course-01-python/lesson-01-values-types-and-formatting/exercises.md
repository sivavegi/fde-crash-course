# Exercises · Lesson 1 · Values, Types and Formatting

Run each one and compare with the expected output.

**Exercise 1 – Loan summary**
Store a borrower name `"Acme Corp"`, an amount of `1250000` and an annual rate of `7.25` (percent). Calculate one year of simple interest and print exactly:
```
Acme Corp: $1,250,000 at 7.25% -> yearly interest $90,625.00
```

**Exercise 2 – Exact money with Decimal**
Redo Exercise 1 using `Decimal` for the amount and the rate, and round the interest to cents with `quantize`. Print the same line.

**Exercise 3 – Messy input**
A CSV export gave you these strings:
```python
raw_amount = " $2,400,000 "
raw_rate = "6.875%"
raw_loan_id = "ln-2025-0107"
```
Convert them so you can print:
```
Loan LN-2025-0107: $2,400,000.00 at 6.875% -> monthly interest $13,750.00
```
(Monthly interest = amount × rate ÷ 12. Use `Decimal`.)

**Exercise 4 – Predict, then run**
Write down what each line prints **before** running it:
```python
print(7 / 2)
print(7 // 2)
print(int(7.9))
print(round(2.5))
print("3" * 3)
print(bool("0"))
print(10 ** 3 == 1_000)
print(f"{0.0725:.2%}")
```
