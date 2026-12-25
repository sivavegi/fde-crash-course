# Lesson 1 · Values, Types and Formatting

Part of [Course 1: Python](../README.md).


### Running Python

A Python program is just a file that runs from top to bottom. There's no main method, no semicolons, and no compile step. You run it with python, followed by the file name. The print function writes values to the console, and when you pass several values, it puts a space between them. You can change that separator with the sep argument.

```python
# loans.py
print("Hello, Loan Ops")
print("Loans:", 42)
print("a", "b", sep="-")
```

Output:

```
Hello, Loan Ops
Loans: 42
a-b
```

### Variables: just assign

In Python, you create a variable simply by assigning to it. There's no var, no let, and no type keyword. Names use snake case, with underscores between words. True and False start with a capital letter, and None is Python's version of null. Python works out the type from the value you assign.

```python
borrower = "Acme Corp"
loan_amount = 1250000
rate = 6.5
is_active = True
collateral = None
```

> ('No type keyword · snake_case names · True / False / None', '#38bdf8', 1)

### Checking a type

To see what type a value has, use the type function. Text is a str, short for string. Whole numbers are int. Decimals are float, like a double in C#. And true or false values are bool. Notice the output format: the word class, then the type name in quotes, inside angle brackets.

| Code | Result |
| --- | --- |
| `type("Acme Corp")` | `<class 'str'>` |
| `type(1250000)` | `<class 'int'>` |
| `type(6.5)` | `<class 'float'>` |
| `type(True)` | `<class 'bool'>` |

### Arithmetic

Now for math. A single slash is true division, and it always returns a float. So ten divided by two is five point oh. A double slash is floor division. It drops the remainder, so seven floor divided by two is three. The percent sign gives you the remainder, which here is one. And a double star means power. Two to the tenth is one thousand twenty four.

| Code | Result |
| --- | --- |
| `10 / 2` | `5.0` |
| `7 // 2` | `3` |
| `7 % 2` | `1` |
| `2 ** 10` | `1024` |

> ('A single slash always returns a float', '#fbbf24', 1)

### Rounding and money

Python's round function uses banker's rounding. An exact half goes to the nearest even number, so round of two point five is two, and round of three point five is four. Floats are approximate, so zero point one plus zero point two isn't exactly zero point three. That's why, for money, you use Decimal, from the decimal module. Create it from a string, and the math comes out exact.

| Code | Result |
| --- | --- |
| `round(2.5)` | `2` |
| `round(3.5)` | `4` |
| `0.1 + 0.2` | `0.30000000000000004` |
| `Decimal("0.1") + Decimal("0.2")` | `Decimal('0.3')` |

> ('For money: Decimal, created from a string', '#38bdf8', 3)

### Strings and f-strings

Strings can use single or double quotes. To put values inside a string, use an f-string. Put the letter f before the quote, and the values in curly braces. It works just like dollar-sign strings in C#. After a colon, you can add a format code. A comma adds thousands separators. Comma, point two f gives you commas and two decimal places, which is perfect for dollar amounts. And point two percent turns a fraction into a percentage.

| Code | Result |
| --- | --- |
| `name = "Acme"` | `` |
| `amount = 1250000` | `` |
| `f"{name} owes {amount}"` | `'Acme owes 1250000'` |
| `f"{amount:,}"` | `'1,250,000'` |
| `f"{amount:,.2f}"` | `'1,250,000.00'` |
| `f"{0.0725:.2%}"` | `'7.25%'` |

### Indexing and slicing

You can pull characters out of a string by position. Positions start at zero, so index zero is the letter L. Negative numbers count from the end. Minus four, colon, gives you the last four characters. A slice from three to seven includes position three, but stops before seven. And len gives you the length.

| Code | Result |
| --- | --- |
| `code = "LN-2026-0107"` | `` |
| `code[0]` | `'L'` |
| `code[-4:]` | `'0107'` |
| `code[3:7]` | `'2026'` |
| `len(code)` | `12` |

> ('Positions start at 0 · the slice end is excluded', '#38bdf8', 2)

### String methods

Strings come with useful methods. Strip removes spaces from both ends. Upper converts to capital letters. Replace swaps one piece of text for another. Split breaks a string into a list, and join does the opposite. Each one returns a new string, because strings can't be changed in place.

| Code | Result |
| --- | --- |
| `"  Acme  ".strip()` | `'Acme'` |
| `"acme".upper()` | `'ACME'` |
| `"LN-1".replace("-", "")` | `'LN1'` |
| `"a-b-c".split("-")` | `['a', 'b', 'c']` |
| `"-".join(["a", "b"])` | `'a-b'` |

### Converting values

Python never converts types automatically. To turn text into a number, wrap it in int. To join a number onto a string, convert it with str first. Converting a float to int cuts off the decimal part. It doesn't round. And every value has a truth value. An empty string is false, but any non-empty string is true, even the string zero.

| Code | Result |
| --- | --- |
| `int("42") + 1` | `43` |
| `"Total: " + str(5)` | `'Total: 5'` |
| `int(7.9)` | `7` |
| `bool("")` | `False` |
| `bool("0")` | `True` |

> ('Python never converts types for you', '#fbbf24', 2)

### Recap

Let's recap. You create variables by assigning, and type tells you what you've got. Single slash gives a float, double slash floors, and percent is the remainder. Use Decimal for money. F-strings with format codes handle commas, decimals and percentages. Slices start at zero and stop before the end. And Python only converts types when you ask it to. In lesson two, we'll look at conditions and loops.

- Assign to create a variable; type() shows its type
- / gives a float, // floors, % is the remainder
- Use Decimal from a string for money
- f-strings with format codes: {x:,.2f} and {r:.2%}
- Slices start at 0 and exclude the end
- Convert explicitly with int(), str(), float()
