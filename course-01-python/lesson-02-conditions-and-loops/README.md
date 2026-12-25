# Lesson 2 · Conditions and Loops

Part of [Course 1: Python](../README.md).


### if / elif / else

Here's an if statement. Notice there are no parentheses and no curly braces. Each condition ends with a colon, and the block underneath is indented by four spaces. In Python, indentation isn't just style. It's how the language knows which lines belong to the block. It's elif, not else if, and the first condition that's true wins. Two and a half million is more than one million, so this prints tier two. By the way, underscores in numbers are just for readability.

```python
amount = 2_500_000

if amount > 5_000_000:
    tier = "Tier 1"
elif amount > 1_000_000:
    tier = "Tier 2"
else:
    tier = "Tier 3"

print(tier)
```

Output:

```
Tier 2
```

### Logic: and, or, not, in, is

Python uses plain words for logic. And needs both sides to be true, or needs just one, and not flips the value. The in keyword checks membership, like Contains in C#. It works on collections, and it also checks for text inside a string. To test for None, the standard way is the word is.

| Code | Result |
| --- | --- |
| `5 > 3 and 2 > 4` | `False` |
| `5 > 3 or 2 > 4` | `True` |
| `not True` | `False` |
| `"Default" in ("Default", "Late")` | `True` |
| `"LN-" in "LN-0042"` | `True` |
| `None is None` | `True` |

### One-line if, and match

Python's version of the ternary operator reads almost like English. The value if true comes first, then the condition, then the value if false. For several fixed options, there's match, which is Python's switch statement. A vertical bar lets one case cover two values, and the underscore is the default case. There's no fall through, so you never need break.

```python
tier = "Large" if amount > 1_000_000 else "Standard"

match status:
    case "Active":
        action = "none"
    case "Late" | "Default":
        action = "call borrower"
    case _:
        action = "review"
```

### for loops and range

In Python, a for loop is always a for each. It walks through the items of something. To loop over numbers, use range. Range of five gives zero up to four. The stop value is never included, so to get one to five, you write range one comma six. A third number sets the step. Zero to ten in steps of three gives zero, three, six and nine.

| Code | Result |
| --- | --- |
| `list(range(5))` | `[0, 1, 2, 3, 4]` |
| `list(range(1, 6))` | `[1, 2, 3, 4, 5]` |
| `list(range(0, 10, 3))` | `[0, 3, 6, 9]` |

> ('range(start, stop, step): stop is never included', '#fbbf24', 1)

### Looping and totaling

Here's the classic pattern: start a total at zero, then add to it inside the loop. There's no plus plus in Python, so you write plus equals. The continue keyword skips straight to the next item, so the zero payment is ignored. Its partner, break, leaves the loop completely. Twelve hundred, plus nine fifty, plus twenty one hundred, gives forty two fifty.

```python
payments = [1200, 950, 0, 2100]
total = 0

for p in payments:
    if p == 0:
        continue
    total += p

print(total)
```

Output:

```
4250
```

### while loops

A while loop repeats as long as its condition is true. Here we pay three hundred a month until the balance is gone. After three months, it's one hundred, which is still above zero, so the loop runs once more. It finishes after four months, with the balance at minus two hundred. If a loop ever runs forever, press control C to stop it.

```python
balance = 1000
months = 0

while balance > 0:
    balance -= 300
    months += 1

print(months, balance)
```

Output:

```
4 -200
```

### for ... else

Here's something C# doesn't have: an else on a loop. The else block runs only if the loop finished without hitting break. Notice that it lines up with the for, not with the if. We never find loan nine nine nine, so break never happens, and the else prints not found.

```python
loan_ids = ["LN-001", "LN-002", "LN-003"]

for loan_id in loan_ids:
    if loan_id == "LN-999":
        print("Found it")
        break
else:
    print("Not found")
```

Output:

```
Not found
```

### enumerate and zip

When you need a position as well as the item, use enumerate. It gives you pairs of number and item. Adding start equals one makes the count begin at one. To walk through two lists side by side, use zip. It pairs the first items together, then the second items, and so on.

```python
loans = ["LN-001", "LN-002"]
amounts = [250000, 80000]

for row, loan_id in enumerate(loans, start=1):
    print(row, loan_id)

for loan_id, amount in zip(loans, amounts):
    print(loan_id, amount)
```

Output:

```
1 LN-001
2 LN-002
LN-001 250000
LN-002 80000
```

### Recap

Quick recap. If, elif and else use colons and indentation. Logic uses words, in checks membership, and you test None with is. There's a one-line if, and match for multiple options. For loops walk through items, and range never includes its stop value. Break, continue and the loop else control the flow. And enumerate and zip make loops cleaner. Next time, we'll look at collections: lists, dictionaries and sets.

- if / elif / else with colons and indentation
- and, or, not; in checks membership; is None
- x if condition else y, and match for switch
- for walks items; range stop is excluded
- break, continue, and for ... else
- enumerate for positions, zip for pairs
